"""
One-script pipeline: Tamil textbook PDF -> clean pages -> section-aware chunks (JSONL).
Run:  python build_corpus.py book.pdf [first_pdf_page last_pdf_page]
Needs: pymupdf pytesseract pillow  + tam.traineddata (tessdata_best recommended)
Outputs: pages.jsonl (clean text per page), chunks.jsonl (RAG-ready)
"""
import sys, re, io, json, unicodedata
import pymupdf, pytesseract
from PIL import Image

PDF = sys.argv[1]
FIRST = int(sys.argv[2]) if len(sys.argv) > 2 else 6      # first real lesson page (PDF numbering, 1-based)
LAST = int(sys.argv[3]) if len(sys.argv) > 3 else None
PRINT_OFFSET = 4                                          # printed page = pdf page - 4 (page 6 shows "2")
MAX_CHARS, MIN_CHARS = 700, 120

# ---------- 1. OCR (crop margins/footer, psm 4, NO psm 6) ----------
def ocr_page(page):
    img = Image.open(io.BytesIO(page.get_pixmap(dpi=300).tobytes("png")))
    W, H = img.size
    img = img.crop((int(W*.12), int(H*.08), int(W*.88), int(H*.90)))   # print marks, colour bars, footer
    return pytesseract.image_to_string(img, lang="tam", config="--psm 4")

# ---------- 2. Cleaning ----------
FIXES = [                       # domain-specific OCR confusions; grow this list from your own review
    (r"\(30\)", "(3D)"), (r"\(20\)", "(2D)"),
    (r"முப்பரிணாம", "முப்பரிமாண"),
    (r"எ[ரடர]ுத்துக்கா[ட்டு]+கள்", "எடுத்துக்காட்டுகள்"),
    (r"எருத்துக்காட்[டகு]+கள்", "எடுத்துக்காட்டுகள்"),
]
def clean(text):
    text = unicodedata.normalize("NFC", text)
    text = re.sub("[\u200c\u200d\ufeff\ufffd]", "", text)      # ZWNJ is what polluted your files
    text = re.sub(r"([\u0BBE-\u0BCD])\1+", r"\1", text)       # doubled vowel signs / virama
    for pat, rep in FIXES: text = re.sub(pat, rep, text)
    out = []
    for line in text.splitlines():
        line = re.sub(r"\s+", " ", line).strip()
        ta = len(re.findall(r"[\u0B80-\u0BFF]", line))
        letters = len(re.findall(r"[\w\u0B80-\u0BFF]", line))
        if not line or letters == 0: continue
        if ta < 3 and not re.search(r"\d", line): continue                 # junk fragments
        if letters and (ta + len(re.findall(r"[0-9A-Za-z]", line))) / max(len(line.replace(" ", "")), 1) < .6: continue
        out.append(line)
    return "\n".join(out)

def headings(page):         # section numbers (1.1.1 ...) are clean in the PDF text layer even though OCR drops them
    return re.findall(r"^(\d+\.\d+(?:\.\d+)?)\s*$|^(\d+\.\d+(?:\.\d+)?)\s+\S", page.get_text(), re.M) and \
           [a or b for a, b in re.findall(r"^(\d+\.\d+(?:\.\d+)?)\s*$|^(\d+\.\d+(?:\.\d+)?)\s+\S", page.get_text(), re.M)]

def footer_unit(page):          # clean English footer in the PDF text layer: "..._Unit_01_Geometry_TM..."
    m = re.search(r"Unit_(\d+)_([A-Za-z]+)", page.get_text())
    return (int(m.group(1)), m.group(2)) if m else (None, None)

# ---------- 3. Structure-aware chunking ----------
HEAD = re.compile(r"^(\d+\.\d+(\.\d+)?)\s+\S")                  # 1.1.1 ...
CUE = re.compile(r"^(செயல்பாடு|எடுத்துக்காட்டு|பயிற்சி|முயல்க|சிந்திக்க|நினைவில் கொள்க)")

def chunk_pages(pages):
    chunks, cid = [], 1
    sec, unit, buf, start, start_unit = "unit-intro", None, [], None, None
    carry = []
    def flush(page_to, keep_overlap=False):
        nonlocal cid, buf, carry
        carry = buf[-2:] if keep_overlap else []
        text = "\n".join(buf).strip()
        if len(text) >= 30:
            chunks.append(dict(chunk_id=cid, unit=start_unit[0] if start_unit else None, unit_name=start_unit[1] if start_unit else None,
                               section=sec, pdf_page=start, printed_page=start - PRINT_OFFSET, text=text))
            cid += 1
        buf = []
    for p in pages:
        unit = p["unit"] or unit
        if p["heads"]:                               # new section starts on this page
            flush(p["pdf_page"]); sec = p["heads"][0]; carry = []
        for line in p["text"].splitlines():
            new_section = False
            size = sum(len(x) for x in buf) + len(line)
            if buf and (new_section or (size > MAX_CHARS and (CUE.match(line) or size > MAX_CHARS*1.3))):
                flush(p["pdf_page"], keep_overlap=True)
            if not buf: start, start_unit = p["pdf_page"], unit
            if not buf and carry: buf.extend(carry); carry = []
            buf.append(line)
    flush(None)
    # merge tiny chunks into previous one of the same section
    merged = []
    for c in chunks:
        if merged and len(c["text"]) < MIN_CHARS and merged[-1]["section"] == c["section"]:
            merged[-1]["text"] += "\n" + c["text"]
        else: merged.append(c)
    for i, c in enumerate(merged, 1): c["chunk_id"] = i
    return merged

if __name__ == "__main__":
    doc = pymupdf.open(PDF)
    last = LAST or len(doc)
    pages = []
    for n in range(FIRST, last + 1):
        pg = doc[n - 1]
        u = footer_unit(pg)
        pages.append(dict(pdf_page=n, printed_page=n - PRINT_OFFSET, unit=u if u[0] else None, heads=headings(pg), text=clean(ocr_page(pg))))
        print(f"page {n}/{last}", flush=True)
    with open(f"pages_{FIRST}.jsonl", "w", encoding="utf-8") as f:
        for p in pages: f.write(json.dumps(p, ensure_ascii=False) + "\n")
    chunks = chunk_pages(pages)
    with open(f"chunks_{FIRST}.jsonl", "w", encoding="utf-8") as f:
        for c in chunks: f.write(json.dumps(c, ensure_ascii=False) + "\n")
    L = [len(c["text"]) for c in chunks]
    print(f"{len(chunks)} chunks | chars min/avg/max = {min(L)}/{sum(L)//len(L)}/{max(L)}")