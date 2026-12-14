import chromadb

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("notes")

question = "Why should I cache GetComponent in Awake?"

results = collection.query(query_texts=[question], n_results=3)

for text, meta in zip(results["documents"][0], results["metadatas"][0]):
    print("---- page", meta["page"], "----")
    print(text[:300])
