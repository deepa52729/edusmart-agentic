import json
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer

ROOT = Path(__file__).resolve().parent.parent          # C:\rag_pipeline
DATA = ROOT / "clean_data"
CACHE = DATA / "emb_all.npy"

def load(path, lang):
    rows = [json.loads(l) for l in open(path, encoding="utf-8")]
    for r in rows:
        r["lang"] = lang
        r["uid"] = f"{lang}-{r['chunk_id']}"
    return rows

chunks = load(DATA / "chunks.jsonl", "ta") + load(DATA / "chunks_en.jsonl", "en")
model = SentenceTransformer("BAAI/bge-m3")

emb = np.load(CACHE) if CACHE.exists() else None
if emb is None or len(emb) != len(chunks):             # rebuild if missing or chunk count changed
    emb = model.encode([c["text"] for c in chunks], normalize_embeddings=True, show_progress_bar=True)
    np.save(CACHE, emb)

def search(q, k=3, lang=None, unit=None):
    qv = model.encode([q], normalize_embeddings=True)[0]
    scores = emb @ qv
    order = np.argsort(-scores)
    hits = [i for i in order
            if (lang is None or chunks[i]["lang"] == lang)
            and (unit is None or chunks[i]["unit"] == unit)][:k]
    return [(float(scores[i]), chunks[i]) for i in hits]

def linked(chunk):
    """Same section in the other language (the Tamil <-> English link)."""
    return [c for c in chunks if c["section"] == chunk["section"] and c["lang"] != chunk["lang"]]

if __name__ == "__main__":
    for q in ["கனசதுரத்திற்கு எத்தனை முகங்கள் உள்ளன?", "How many edges does a cuboid have?", "What is an angle?"]:
        print("\nQ:", q)
        for s, c in search(q):
            print(f"  {s:.3f} [{c['lang']}] unit {c['unit']} sec {c['section']} p{c['printed_page']}: {c['text'][:70]!r}")