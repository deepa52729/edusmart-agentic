import pymupdf
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
pdf = ROOT / "raw_data" / "english_book.pdf"     # change if you used another name

doc = pymupdf.open(pdf)
print("Total pages:", len(doc))

for n in (5, 6, 30):                              # PDF pages 6, 7 and 31
    text = doc[n].get_text()
    print(f"\n===== PDF page {n+1} | characters: {len(text)} | bad chars: {text.count(chr(0xFFFD))} =====")
    print(text[:600])