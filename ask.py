import os
import chromadb
from google import genai
from dotenv import load_dotenv

load_dotenv(override=True)
gemini = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("notes")


def ask(question):
    results = collection.query(query_texts=[question], n_results=20)
    texts = results["documents"][0]
    metas = results["metadatas"][0]
    distances = results["distances"][0]

    sources = []
    context = ""
    for text, meta, dist in zip(texts, metas, distances):
        sources.append(
            {
                "source": meta["source"],
                "page": meta["page"],
                "distance": dist,
                "text": text,
            }
        )
        context += f"[{meta['source']}, page {meta['page']}]\n{text}\n\n"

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
