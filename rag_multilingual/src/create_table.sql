CREATE EXTENSION IF NOT EXISTS vector;

DROP TABLE IF EXISTS chunks;

CREATE TABLE chunks (
    id            SERIAL PRIMARY KEY,
    lang          TEXT    NOT NULL,      -- 'ta' or 'en'
    chunk_id      INTEGER NOT NULL,      -- id inside its own book
    unit          INTEGER,
    unit_name     TEXT,
    section       TEXT,                  -- e.g. 1.1.1
    printed_page  INTEGER,
    pdf_page      INTEGER,
    text          TEXT    NOT NULL,
    embedding     vector(1024) NOT NULL, -- bge-m3 size
    UNIQUE (lang, chunk_id)
);
