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


from fastembed.rerank.cross_encoder import TextCrossEncoder

_reranker = TextCrossEncoder(model_name="Xenova/ms-marco-MiniLM-L-6-v2")


def rerank_search(question, n=10, pool=20):
    candidate_ids = hybrid_search(question, n=pool)
    texts = [chunk_info(cid)["text"] for cid in candidate_ids]
    scores = list(_reranker.rerank(question, texts))
    ranked = sorted(zip(candidate_ids, scores), key=lambda pair: pair[1], reverse=True)
    return [cid for cid, score in ranked[:n]]
