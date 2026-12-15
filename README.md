# Engineering Intelligence Hub

Ask a question about my university lecture PDFs and get an answer built only from my notes, with the file name and page number.

![Screenshot](screenshots/app.png)

## What it does
You type a question. The app finds the most relevant slides, sends only those to Google Gemini, and shows the answer with its sources (file name and page). If the notes do not contain the answer, it is told to say so instead of guessing.

## How it works
1. **Store:** `pypdf` reads each PDF, repeated slide headers are removed, and the text is cut into chunks (800 characters, 150 overlap). Chunks are saved in ChromaDB.
2. **Retrieve:** hybrid search. Semantic search (ChromaDB, all-MiniLM-L6-v2) and keyword search (BM25) are combined with Reciprocal Rank Fusion. The top 20 chunks are kept.
3. **Answer:** Gemini gets those chunks and a strict prompt: use only the notes, say what is missing, cite `[file, page]`.

Stack: Python, pypdf, ChromaDB, rank-bm25, Google Gemini API, Streamlit.

## Run it yourself
1. Clone the repo, create a venv, `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your Gemini API key
3. Put your own PDFs in the `docs/` folder (my lecture PDFs are not included)
4. `python store.py`
5. `streamlit run app.py`

## Results
I wrote 46 test questions. Each one lists the pages that really explain the answer. The test checks **retrieval only**: is a correct page in the top 5 results?

| Method | Right page in top 5 | Average rank score (MRR) |
|---|---|---|
| Semantic only | 39 / 46 (85%) | 0.78 |
| Hybrid (BM25 + semantic) | 46 / 46 (100%) | 0.78 |

How to read this honestly:
- Hybrid found all 8 pages that semantic search missed or ranked low, including an exact variable name (`desiredegn`) that semantic search could not find at all.
- The average rank score did not change. 10 questions improved and 6 got worse. 3 of those fell from rank 1 to rank 3, because keyword matches sometimes push the best chunk down.
- Hybrid settings (pool 30, k 60) were fixed before I ran the test. I did not tune them to the questions.
- This is **not** answer accuracy. It only shows the right page was retrieved.
- Many questions were written by an AI after reading my slides, so they are probably easier than real student questions. I added some of my own.

**Refusal spot check (4 questions, read by hand):** 3 clean passes (Nyquist, multiplayer in Unity, and a question with a wrong idea that the app corrected) and 1 weak pass. For "how do I take the transpose of a matrix" the app did not use outside knowledge, but it answered with an unrelated slide instead of a clean "not in the notes". This is a small check, not a measurement.

## Problems I ran into (and fixed)
- **Repeated slide headers** made different slides look identical to the search. I now remove lines that appear on more than half of the pages.
- **A leftover `chunk.py`** shadowed Python's built-in `chunk` module, so `store.py` kept using old cleaning code. I renamed it to `chunking.py`.
- **The slide defining "damping ratio" ranked 6th.** I now retrieve more chunks (20).
- **The prompt was too strict** (full answer or refusal). I changed it to allow partial answers.
- **`strip()` removed code indentation.** I switched to `rstrip()`.

## Limitations
- Math formulas from PDFs come out as odd symbols.
- Code that appears only as a screenshot is invisible to the text reader (OCR would fix this).
- Broad questions like "summarise the whole course" are weak.
- Hybrid search can push the best chunk from rank 1 down to rank 3 (see Results).
- The prompt phrase "the notes do not give a complete list" sometimes appears in answers where it does not fit.
- The test set is small (46 questions) and measures retrieval only.

Refusal spot check (4 questions, read by hand): with hybrid search, 3 clean passes and 1 weak pass (transpose: unrelated slide cited). With reranking, all 4 passed (3 clean refusals or corrections, and one correct answer that corrected a wrong idea). One phrase from the prompt, "the notes do not give a complete list", still appears in places where it does not fit. This is a small check, not a measurement.