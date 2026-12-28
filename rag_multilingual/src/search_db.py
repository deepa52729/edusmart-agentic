"""
Search the pgvector table instead of memory.  Same inputs/outputs as index_and_query.search().
Password: asked once per run (or set it first in the terminal:  set PGPASSWORD=yourpassword).
"""
import os
from getpass import getpass
from pathlib import Path
import psycopg
from pgvector.psycopg import register_vector
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent.parent
DB = dict(host="localhost", port=5432, dbname="edusmart", user="postgres")

_password = os.environ.get("PGPASSWORD") or getpass("PostgreSQL password: ")
conn = psycopg.connect(**DB, password=_password, autocommit=True)
register_vector(conn)
model = SentenceTransformer("BAAI/bge-m3")

COLS = "lang, chunk_id, unit, unit_name, section, printed_page, pdf_page, text"

def _row(r):
    keys = [k.strip() for k in COLS.split(",")]
    return dict(zip(keys, r))

def search(q, k=3, lang=None, unit=None):
    qv = model.encode([q], normalize_embeddings=True)[0]
    rows = conn.execute(
        f"""SELECT {COLS}, 1 - (embedding <=> %s) AS score
            FROM chunks
            WHERE (%s::text IS NULL OR lang = %s)
              AND (%s::int  IS NULL OR unit = %s)
            ORDER BY embedding <=> %s
            LIMIT %s""",
        (qv, lang, lang, unit, unit, qv, k),
    ).fetchall()
    return [(float(r[-1]), _row(r[:-1])) for r in rows]

def linked(chunk):
    """Same section in the other language."""
    rows = conn.execute(
        f"SELECT {COLS} FROM chunks WHERE section = %s AND lang <> %s ORDER BY chunk_id",
        (chunk["section"], chunk["lang"]),
    ).fetchall()
    return [_row(r) for r in rows]

if __name__ == "__main__":
    for q in ["கனசதுரத்திற்கு எத்தனை முகங்கள் உள்ளன?", "How many edges does a cuboid have?", "What is an angle?"]:
        print("\nQ:", q)
        for s, c in search(q):
            print(f"  {s:.3f} [{c['lang']}] unit {c['unit']} sec {c['section']} p{c['printed_page']}: {c['text'][:70]!r}")
        print("  filtered to English only:", [(c['printed_page']) for _, c in search(q, lang='en')])
