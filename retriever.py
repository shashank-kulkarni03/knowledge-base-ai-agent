# src/retriever.py
from src.embedder import embed_text

def search_top_k(vs, query, k=4):
    query_emb = embed_text(query)
    results = vs.query(query_emb, n=k)

    output = []
    for i in range(len(results["documents"][0])):
        output.append({
            "text": results["documents"][0][i],
            "doc_name": results["metadatas"][0][i]["doc_name"],
            "page": results["metadatas"][0][i]["page"]
        })

    return output
