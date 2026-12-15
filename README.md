# Engineering Intelligence Hub

Ask a question about my university lecture PDFs and get an answer built only from my notes, with the file name and page number.

![Screenshot](screenshots/app.png)

## What it does
You type a question. The app finds the most relevant slides, sends only those to Google Gemini, and shows the answer with its sources (file name and page). If the notes do not contain the answer, it is told to say so instead of guessing.

## How it works
1. **Store:** `pypdf` reads each PDF, repeated slide headers are removed, and the text is cut into chunks (800 characters, 150 overlap). Chunks are saved in ChromaDB.
2. **Retrieve:** hybrid search. Semantic search (ChromaDB, all-MiniLM-L6-v2) and keyword search (BM25) are combined with Reciprocal Rank Fusion. This gives 20 candidate chunks.
3. **Rerank:** a cross-encoder (`ms-marco-MiniLM-L-6-v2`, run with `fastembed`) reads the question together with each of the 20 chunks and sorts them again by relevance.
4. **Answer:** Gemini gets the 20 sorted chunks and a strict prompt: use only the notes, say what is missing, cite `[file, page]`.

Stack: Python, pypdf, ChromaDB, rank-bm25, fastembed, Google Gemini API, Streamlit.

## Run it yourself
1. Clone the repo, create a venv, `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your Gemini API key
3. Put your own PDFs in the `docs/` folder (my lecture PDFs are not included)
4. `python store.py`
5. `streamlit run app.py`

The first run downloads the reranker model (about 90 MB).

## Results
I wrote 46 test questions. Each one lists the pages that really explain the answer. The test checks **retrieval only**: is a correct page in the top 5 results?

| Method | Right page in top 5 | Average rank score (MRR) |
|---|---|---|
| Semantic only | 39 / 46 (85%) | 0.78 |
| Hybrid (BM25 + semantic) | 46 / 46 (100%) | 0.78 |
| Hybrid + rerank (pool 20) | 45 / 46 (98%) | 0.84 |

How to read this honestly:
- **Hybrid** found the pages that semantic search missed or ranked low, including an exact variable name (`desiredegn`) that semantic search could not find at all. The average rank score did not change: 10 questions improved and 6 got worse. 3 of those fell from rank 1 to rank 3, because keyword matches sometimes push the best chunk down.
- **Reranking** raised the average rank score from 0.78 to 0.84. Compared with hybrid, 12 questions moved up and 6 moved down. One question ("overdamped vs critically damped") fell from rank 3 to rank 8 and left the top 5, so the hit rate went from 46/46 to 45/46.
- The hybrid settings (pool 30, k 60), the reranker model and the pool size (20) were fixed before I ran each test. I did not tune them to the questions.
- The test keeps 10 results per question. The app reranks 20 chunks and sends all 20 to Gemini, so the exact app setting is not measured.
- This is **not** answer accuracy. It only shows the right page was retrieved.
- Many questions were written by an AI after reading my slides, so they are probably easier than real student questions. I added some of my own. With only 46 questions, small differences can be noise.

**Refusal spot check (4 questions, read by hand):** with hybrid search, 3 clean passes and 1 weak pass (transpose: an unrelated slide was cited instead of a clean "not in the notes"). With reranking, all 4 passed. This is a small check, not a measurement.

## Problems I ran into (and fixed)
- **Repeated slide headers** made different slides look identical to the search. I now remove lines that appear on more than half of the pages.
- **A leftover `chunk.py`** shadowed Python's built-in `chunk` module, so `store.py` kept using old cleaning code. I renamed it to `chunking.py`.
- **The slide defining "damping ratio" ranked 6th.** I now retrieve more chunks (20).
- **The prompt was too strict** (full answer or refusal). I changed it to allow partial answers.
- **`strip()` removed code indentation.** I switched to `rstrip()`.
- **Semantic search could not find exact terms** like a variable name. I added keyword search (BM25).

## Limitations
- Math formulas from PDFs come out as odd symbols.
- Code that appears only as a screenshot is invisible to the text reader (OCR would fix this).
- Broad