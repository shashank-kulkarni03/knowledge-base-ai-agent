import streamlit as st
import os
from pathlib import Path
from dotenv import load_dotenv

from src.parser import parse_file
from src.chunker import chunk_text
from src.vectorstore import VectorStore
from src.embedder import embed_text
from src.retriever import search_top_k
from src.prompt_builder import build_prompt
from src.llm import ask_llm

load_dotenv()

Path("data/uploads").mkdir(parents=True, exist_ok=True)
Path("data/indexes").mkdir(parents=True, exist_ok=True)

st.set_page_config(page_title="Knowledge Base Agent", layout="wide")
st.title("📚 Knowledge Base Agent (Gemini Powered)")
st.caption("Upload → Index → Ask → Get Answers")

# VECTOR DB INIT
vs = VectorStore()

# -------- UPLOAD SECTION ----------
st.header("📂 Upload Documents")

uploaded_files = st.file_uploader(
    "Upload PDF / DOCX / TXT files",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

if uploaded_files:
    for file in uploaded_files:
        save_path = Path("data/uploads") / file.name
        with open(save_path, "wb") as f:
            f.write(file.getbuffer())
    st.success(f"Uploaded {len(uploaded_files)} files!")

# -------- INDEX SECTION ----------
if st.button("📌 Index All Uploaded Documents"):
    files = list(Path("data/uploads").glob("*"))

    if not files:
        st.error("No files found! Upload documents first.")
    else:
        all_text = []
        all_meta = []
        all_ids = []
        all_embeddings = []

        from src.embedder import embed_text

        for file in files:
            st.info(f"Parsing: {file.name}")
            pages = parse_file(str(file))

            for p in pages:
                chunks = chunk_text(p["text"])

                for ch in chunks:
                    chunk_id = f"{file.name}_p{p['page']}_c{ch['chunk_id']}"

                    all_text.append(ch["text"])
                    all_meta.append({
                        "doc_name": file.name,
                        "page": p["page"],
                        "chunk_id": ch["chunk_id"]
                    })
                    all_ids.append(chunk_id)

                    # ⭐ GEMINI EMBEDDING PER CHUNK
                    emb = embed_text(ch["text"])
                    all_embeddings.append(emb)

        st.info("Saving to vector DB...")
        vs.add_documents(all_text, all_meta, all_ids, all_embeddings)
        st.success("Indexing done! You can ask questions now.")

# -------- QUESTION SECTION ----------
st.markdown("---")
st.header("❓ Ask a Question")
question = st.text_input("Type your question")

if st.button("Ask") and question.strip():

    st.info("Searching knowledge base...")

    results = search_top_k(vs, question, k=4)
    prompt = build_prompt(question, results)
    answer = ask_llm(prompt)

    st.subheader("🟦 Answer")
    st.write(answer)

    st.subheader("📌 Sources")
    for idx, r in enumerate(results, start=1):
        st.markdown(f"### Source {idx}: {r['doc_name']} (Page {r['page']})")
        st.code(r["text"][:500] + "...")
