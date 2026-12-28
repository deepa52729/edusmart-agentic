"""
Load Tamil + English chunks (with embeddings) into PostgreSQL/pgvector.
Run from src:  python load_to_pgvector.py
Install first: pip install "psycopg[binary]" pgvector
Safe to re-run: it empties the table first.
"""
import json
from getpass import getpass
from pathlib import Path
import numpy as np
import psycopg
from pgvector.psycopg import register_vector

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "clean_data"
CACHE = DATA / "emb_all.npy"

DB = dict(host="localhost", port=5432, dbname="edusmart", user="postgres")

def load(path, lang):
    rows = [json.loads(l) for l in open(path, encoding="utf-8")]
    for r in rows: r["lang"] = lang
    return rows

chunks = load(DATA / "chunks.jsonl", "ta") + load(DATA / "chunks_en.jsonl", "en")   # same order as index_and_query.py

if CACHE.exists() and len(np.load(CACHE)) == len(chunks):
    emb = np.load(CACHE)
    print("Using cached embeddings")
else:
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer("BAAI/bge-m3")
    emb = model.encode([c["text"] for c in chunks], normalize_embeddings=True, show_progress_bar=True)
    np.save(CACHE, emb)

password = getpass("PostgreSQL password (not saved anywhere): ")

with psycopg.connect(**DB, password=password, autocommit=True) as conn:
    register_vector(conn)
    conn.execute("TRUNCATE chunks RESTART IDENTITY")
    with conn.cursor() as cur:
        cur.executemany(
            """INSERT INTO chunks (lang, chunk_id, unit, unit_name, section, printed_page, pdf_page, text, embedding)
               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            [(c["lang"], c["chunk_id"], c.get("unit"), c.get("unit_name"), c.get("section"),
              c.get("printed_page"), c.get("pdf_page"), c["text"], emb[i])
             for i, c in enumerate(chunks)],
        )
    print("Rows inserted:", conn.execute("SELECT count(*) FROM chunks").fetchone()[0])
