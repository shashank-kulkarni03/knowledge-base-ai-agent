# src/llm.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise RuntimeError("GOOGLE_API_KEY missing!")

genai.configure(api_key=API_KEY)

LLM_MODEL = "models/gemini-2.5-flash"

def ask_llm(prompt):
    model = genai.GenerativeModel(LLM_MODEL)
    response = model.generate_content(prompt)
    return response.text
