import os

from google import genai
from dotenv import load_dotenv
from hybrid import hybrid_search, chunk_info

load_dotenv(override=True)
gemini = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask(question):
    chunk_ids = hybrid_search(question, n=20)

    sources = []
    context = ""
    for chunk_id in chunk_ids:
        info = chunk_info(chunk_id)
        sources.append(info)
        context += f"[{info['source']}, page {info['page']}]\n{info['text']}\n\n"

    prompt = f"""Answer the question using ONLY the notes below.
If the notes only partly answer it, give what they support and say what is missing.
When you say what is missing, do not name topics that are not in the notes. Only say that the notes do not give a complete list.
Say "I could not find this in the notes." only if nothing in the notes is relevant.
At the end, list your sources. Copy the file name and page number exactly
as written in the square brackets above each note. Never change them.
NOTES:
{context}

QUESTION: {question}"""

    response = gemini.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )
    return response.text, sources


if __name__ == "__main__":
    while True:
        q = input("\nAsk a question (or type quit): ")
        if q.lower() == "quit":
            break
        answer, sources = ask(q)
        print(answer)
