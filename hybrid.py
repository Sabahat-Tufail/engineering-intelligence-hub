import re
import chromadb
from rank_bm25 import BM25Okapi

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection("notes")

data = collection.get()
ids = data["ids"]
texts = data["documents"]
metas = data["metadatas"]
position = {chunk_id: i for i, chunk_id in enumerate(ids)}


def tokenize(text):
    return re.findall(r"[a-z0-9_]+", text.lower())


bm25 = BM25Okapi([tokenize(t) for t in texts])


def semantic_search(question, n=10):
    results = collection.query(query_texts=[question], n_results=n)
    return results["ids"][0]


def keyword_search(question, n=10):
    scores = bm25.get_scores(tokenize(question))
    order = sorted(range(len(ids)), key=lambda i: scores[i], reverse=True)
    return [ids[i] for i in order[:n] if scores[i] > 0]


def hybrid_search(question, n=10, pool=30, k=60):
    fused = {}
    for ranking in (semantic_search(question, pool), keyword_search(question, pool)):
        for rank, chunk_id in enumerate(ranking, start=1):
            fused[chunk_id] = fused.get(chunk_id, 0) + 1 / (k + rank)
    return sorted(fused, key=fused.get, reverse=True)[:n]


def chunk_info(chunk_id):
    i = position[chunk_id]
    return {
        "source": metas[i]["source"],
        "page": metas[i]["page"],
        "text": texts[i],
    }
