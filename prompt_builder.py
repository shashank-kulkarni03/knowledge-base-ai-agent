def build_prompt(question, chunks):
    context = ""

    for i, c in enumerate(chunks, start=1):
        context += f"\n\n### Source {i} — {c['doc_name']} (Page {c['page']}):\n{c['text']}"

    prompt = f"""
You are a factual assistant. Use ONLY the information in the context. 
If the answer is not present, say: "I don't know based on the provided documents."

Context:
{context}

User Question: {question}

Answer with citations like: (Source 1, Page X)
"""
    return prompt
