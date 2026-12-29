import json
from index_and_query import search, ROOT

tests = json.load(open(ROOT / "clean_data" / "test_questions.json", encoding="utf-8"))
stats = {"ta": [0, 0, 0], "en": [0, 0, 0]}          # top1, top3, total
for t in tests:
    res = search(t["q"], k=3)
    pages = [c["printed_page"] for _, c in res]
    langs = [c["lang"] for _, c in res]
    ok1, ok3 = pages[0] in t["pages"], any(p in t["pages"] for p in pages)
    s = stats[t["lang"]]; s[0] += ok1; s[1] += ok3; s[2] += 1
    print("OK  " if ok3 else "MISS", f"| {t['lang']} | expected {t['pages']} | got {list(zip(pages, langs))} | {t['q']}")
for l, (a, b, n) in stats.items():
    print(f"\n{l.upper()}  Top-1: {a}/{n}   Top-3: {b}/{n}")