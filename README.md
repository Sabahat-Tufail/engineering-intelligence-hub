# Engineering Intelligence Hub
One sentence: what it does and who it's for.

![Screenshot](screenshots/app.png)

## What it does
2-3 lines: you ask a question about lecture PDFs, it finds the relevant
slides, and Gemini answers using only those, with file name and page.

## How it works
Store -> Retrieve -> Answer, in 3 short lines (pypdf, Chroma, Gemini).

## Run it yourself
1. Clone, create a venv, pip install -r requirements.txt
2. Copy .env.example to .env and add your Gemini key
3. Put PDFs in the docs folder
4. python store.py
5. streamlit run app.py

## Problems I ran into (and fixed)
- Repeated slide headers and navigation lines made different slides look
  identical to the search -> I detect lines that repeat on most pages
  and remove them.
- The slide defining "damping ratio" ranked 6th -> I retrieve more chunks.
- A broad question got a refusal -> I changed the prompt to allow
  partial answers.

## Limitations
- Math formulas from PDFs come out as odd symbols.
- Broad "summarise the whole course" questions are weak.
- Semantic search sometimes misses exact words.

## Next steps
Hybrid search (keyword + semantic) and reranking.
