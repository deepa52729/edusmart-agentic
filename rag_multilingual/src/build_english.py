"""
English textbook -> clean pages -> chunks. No OCR needed (text layer is clean).
Run from C:\\rag_pipeline\\src :  python build_english.py
Reads  ..\\raw_data\\english_book.pdf     Writes ..\\clean_data\\pages_en.jsonl and chunks_en.jsonl
"""
import re, json, unicodedata
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "raw_data" / "english_book.pdf"
FIRST, PRINT_OFFSET = 6, 4          # same layout as the Tamil book: PDF page 6 = printed page 2
MAX_CHARS, MIN_CHARS = 700, 120

HEAD = re.compile(r"^\d+\.\d+(\.\d+)?(\s+\S.*)?$")
CUE = re.compile(r"^(Activity|Example|Examples|Exercise|Try|Think|Remember|Let us|Do you know)", re.I)
END = tuple(".?!:;)”\"")

def clean(text):
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", text)      # stray control chars (e.g. BEL) from the PDF
    lines = []
    for ln in text.splitlines():
        ln = re.sub(r"\s+", " ", ln).strip()
        if not ln or ln == "X" or ".indd" in ln: continue
        if re.match(r"^\d{1,2}/\d{1,2}/\d*", ln): continue      # print dates
        if re.fullmatch(r"\d{1,3}", ln): continue                   # lone page number
        lines.append(ln)
    out = []                                                       # re-join sentences broken across lines
    for ln in lines:
        if out and not out[-1].endswith(END) and len(out[-1]) > 15 \
           and not HEAD.match(ln) and not CUE.match(ln) and (ln[0].islower() or ln[0].isdigit()):
            out[-1] += " " + ln
        else:
            out.append(ln)
    return "\n".join(out)

def page_info(raw):
    m = re.search(r"Unit_(\d+)_([A-Za-z]+)", raw)
    unit = (int(m.group(1)), m.group(2)) if m else None
    heads = [l.split()[0] for l in raw.splitlines() if HEAD.match(l.strip()) and l.strip()]
    return unit, heads

def chunk_pages(pages):
    chunks, buf, carry = [], [], []
    sec, unit, start, start_unit = "unit-intro", None, None, None
    def flush(keep_overlap=False):
        nonlocal buf, carry
        carry = buf[-2:] if keep_overlap else []
        text = "\n".join(buf).strip()
        if len(text) >= 30:
            chunks.append(dict(lang="en", unit=start_unit[0] if start_unit else None,
                               unit_name=start_unit[1] if start_unit else None, section=sec,
                               pdf_page=start, printed_page=start - PRINT_OFFSET, text=text))
        buf = []
    for p in pages:
        unit = tuple(p["unit"]) if p["unit"] else unit
        if p["heads"]:
            flush(); sec = p["heads"][0]; carry = []
        for line in p["text"].splitlines():
            size = sum(len(x) for x in buf) + len(line)
            if buf and size > MAX_CHARS and (CUE.match(line) or size > MAX_CHARS * 1.3):
                flush(keep_overlap=True)
            if not buf:
                start, start_unit = p["pdf_page"], unit
                if carry: buf.extend(carry); carry = []
            buf.append(line)
    flush()
    merged = []
    for c in chunks:
        if merged and len(c["text"]) < MIN_CHARS and merged[-1]["section"] == c["section"]:
            merged[-1]["text"] += "\n" + c["text"]
        else:
            merged.append(c)
    for i, c in enumerate(merged, 1): c["chunk_id"] = i
    return merged

if __name__ == "__main__":
    doc = pymupdf.open(PDF)
    pages = []
    for n in range(FIRST, len(doc) + 1):
        raw = doc[n - 1].get_text()
        unit, heads = page_info(raw)
        pages.append(dict(pdf_page=n, printed_page=n - PRINT_OFFSET, unit=unit, heads=heads, text=clean(raw)))
    out = ROOT / "clean_data"
    with open(out / "pages_en.jsonl", "w", encoding="utf-8") as f:
        for p in pages: f.write(json.dumps(p, ensure_ascii=False) + "\n")
    chunks = chunk_pages(pages)
    with open(out / "chunks_en.jsonl", "w", encoding="utf-8") as f:
        for c in chunks: f.write(json.dumps(c, ensure_ascii=False) + "\n")
    L = [len(c["text"]) for c in chunks]
    print(f"{len(pages)} pages -> {len(chunks)} chunks | chars min/avg/max = {min(L)}/{sum(L)//len(L)}/{max(L)}")
    print("units found:", sorted({(c['unit'], c['unit_name']) for c in chunks if c['unit']}))