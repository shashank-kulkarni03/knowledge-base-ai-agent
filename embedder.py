# src/embedder.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise RuntimeError("GOOGLE_API_KEY missing in .env")

genai.configure(api_key=API_KEY)

EMBED_MODEL = "models/text-embedding-004"   # ⭐ USE THIS

def embed_text(text: str):
    resp = genai.embed_content(
        model=EMBED_MODEL,
        content=text,
        task_type="retrieval_document"
    )
    emb = resp["embedding"]
    return emb
