import chromadb
from chunking import build_chunks

all_chunks = build_chunks("docs")

client = chromadb.PersistentClient(path="chroma_db")

try:
    client.delete_collection("notes")
except Exception:
    pass
collection = client.create_collection("notes")

collection.add(
    ids=[f"chunk_{i}" for i in range(len(all_chunks))],
    documents=[c["text"] for c in all_chunks],
    metadatas=[{"source": c["source"], "page": c["page"]} for c in all_chunks],
)

print("Stored chunks:", collection.count())
