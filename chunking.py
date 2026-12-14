import os
from collections import Counter
from pypdf import PdfReader


def clean_text(text):
    lines = [line.rstrip() for line in text.split("\n")]
    lines = [line for line in lines if line]  # remove empty lines
    return "\n".join(lines)


def remove_repeated_lines(pages):
    if len(pages) < 3:  # too few pages to judge
        return pages

    counts = Counter()
    for p in pages:
        for line in set(p["text"].split("\n")):  # set = count once per page
            counts[line.strip()] += 1

    limit = len(pages) * 0.3
    repeated = {line for line, n in counts.items() if n > limit and len(line) > 5}

    for p in pages:
        kept = [l for l in p["text"].split("\n") if l.strip() not in repeated]
        p["text"] = "\n".join(kept)
    return pages


def load_pdf(path):
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = clean_text(page.extract_text() or "")
        pages.append({"page": number, "text": text})
    return remove_repeated_lines(pages)


def chunk_text(text, size=800, overlap=150):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        if end >= len(text):
            break
        start = end - overlap
    return chunks


def build_chunks(folder="docs"):
    all_chunks = []
    for filename in os.listdir(folder):
        if not filename.lower().endswith(".pdf"):
            continue
        pages = load_pdf(os.path.join(folder, filename))
        for p in pages:
            for piece in chunk_text(p["text"]):
                all_chunks.append(
                    {"source": filename, "page": p["page"], "text": piece}
                )
    return all_chunks
