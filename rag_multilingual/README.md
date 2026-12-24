# rag_multilingual

Tamil and English text chunks of the Samacheer Kalvi **Class 5 Mathematics, Term 1** textbook, plus the scripts that build them and a small retrieval test. This is the content layer for the RAG & Multilingual role.

## Folder layout

```
rag_multilingual/
  clean_data/
    chunks.jsonl          Tamil chunks (93)      <- main handover file
    chunks_en.jsonl       English chunks (107)   <- main handover file
    pages.jsonl           Tamil clean text, one row per page
    pages_en.jsonl        English clean text, one row per page
    test_questions.json   25 test questions with the expected page
  src/
    build_corpus.py       Tamil PDF -> OCR -> clean -> chunks
    build_english.py      English PDF -> clean -> chunks (no OCR needed)
    index_and_query.py    Embeds both books and searches them
    evaluate.py           Scores retrieval on test_questions.json
    check_english.py      One-time check of the English PDF text layer
```

The textbook PDFs are not in the repo. Download them from the Samacheer Kalvi website and place them in a local `raw_data/` folder.

## Chunk fields

Every line in `chunks.jsonl` and `chunks_en.jsonl` is one JSON object:

| Field | Meaning |
|---|---|
| `chunk_id` | Number of the chunk within its file (restarts at 1 in each book) |
| `lang` | `en` in `chunks_en.jsonl`. The Tamil file has no `lang` field; `index_and_query.py` adds `ta` when it loads the file |
| `unit` | Unit number, 1 to 6 |
| `unit_name` | English unit name taken from the PDF footer, for example `Geometry` |
| `section` | Section number such as `1.1.1`, or `unit-intro` before the first section |
| `pdf_page` | Page number in the PDF file |
| `printed_page` | Page number printed on the page (`pdf_page - 4`) |
| `text` | The chunk text, about 700 characters |

`unit` and `section` are the topic IDs for other roles. The two books use the same section numbers, so a Tamil chunk and an English chunk with the same `section` cover the same topic.

## Linking the two languages

`linked(chunk)` in `index_and_query.py` returns the chunks of the same `section` in the other language. Chunks do not line up one to one between the books (93 Tamil, 107 English), so always link by `section`, never by `chunk_id`.

## Run the retrieval test

Needs Python 3 and a few packages:

```
pip install sentence-transformers numpy
cd src
python evaluate.py
```

- It uses the multilingual model `BAAI/bge-m3` (about 2 GB, downloaded on the first run).
- The first run embeds all 200 chunks and takes about 4 minutes on CPU. It saves `clean_data/emb_all.npy`, so later runs start quickly.
- Delete `emb_all.npy` whenever a chunks file changes. It is ignored by Git.
- `evaluate.py` prints one line per question and a Top-1 and Top-3 score.

Use the search directly:

```python
from index_and_query import search, linked

hits = search("How many edges does a cuboid have?", k=3)            # both languages
hits = search("கனசதுரத்திற்கு எத்தனை முகங்கள் உள்ளன?", k=3, lang="ta")
for score, chunk in hits:
    print(score, chunk["unit"], chunk["section"], chunk["printed_page"])
    other_language = linked(chunk)
```

## Rebuild the chunks

You only need this when the cleaning or chunking rules change, or for a new book.

- **English:** put the PDF at `raw_data/english_book.pdf`, then run `python build_english.py` from `src`. No OCR needed.
- **Tamil:** needs `pip install pymupdf pytesseract pillow` and Tesseract with the Tamil language data (`tam.traineddata`). Run `python build_corpus.py <path-to-pdf> 6 102` from `src` (pages 6 to 102 hold the lessons). It writes `pages_6.jsonl` and `chunks_6.jsonl`, which you then rename to `pages.jsonl` and `chunks.jsonl`. OCR for the whole book takes 10 to 15 minutes.

## Current results

On 25 test questions (13 Tamil, 12 English), the correct page appears in the top 3 results for **24 of 25**. Top-1 is 18 of 25.

## Known limitations

- **Missing headings in Tamil text.** Tesseract misses white text inside coloured title boxes, so some shape and topic names (for example the sphere heading) are not in the Tamil chunks. The one failed test question comes from this.
- **Remaining OCR mistakes.** The `FIXES` list in `build_corpus.py` covers only the errors found so far. Spot-check chunks before relying on exact wording.
- **Section tags are page-level.** If a page holds two headings, the chunk gets the first one.
- **Hard-coded values.** The page offset (printed page = PDF page - 4) and the start page (6) are set for this book. Change them for other books.
- **Small test set.** 25 questions is enough to catch big problems, not to give a precise accuracy figure. Add more questions, especially from units 3 to 6.

## Next steps

1. AI & Agent Core takes `unit` and `section` as topic IDs.
2. Move the search into pgvector once the Backend & Data schema is ready. The chunk fields map to table columns.
3. Add more books and grades with the same scripts.