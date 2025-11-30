# 📚 Knowledge Base Agent (Business Operations – Document Q/A)

An intelligent document assistant that allows users to:

✔ Upload PDFs, DOCX, TXT, HTML  
✔ Auto-generate Summaries  
✔ Generate 5-FAQ for each document  
✔ Smart Table of Contents (TOC Detection)  
✔ Section-Aware Question Answering  
✔ Accurate Source Citations  
✔ Expandable Source Viewer  
✔ Full Document + Section Filtering  
✔ Full Chat History  
✔ One-click PDF Download (Summary + FAQ + Chat Report)

This project is designed as a **Knowledge Base Agent** for business operations, enabling teams to quickly extract information from internal documents.

---

## 🚀 Features

### **1. Document Upload**

Supports:

- PDF
- DOCX
- TXT
- HTML

Each document is parsed, cleaned, and converted into text.

---

### **2. Auto Summary**

Generates a combined summary (4–6 bullets per section → unified summary).

---

### **3. Auto FAQ Generator**

Creates 5 high-quality FAQs following strict format:
Q1: …
A1: …

### **4. Smart Table of Contents (TOC)**

Automatically detects headings such as:

- Numeric (1, 1.1, 2.3.1)
- ALL CAPS headings
- “CHAPTER”, “UNIT”, “SECTION”

Allows **section-specific Q/A**, boosting accuracy.

---

### **5. Vector Search**

Each chunk of the document is embedded using:

- **Gemini 1.5 Flash embedding model**

Indexed using **ChromaDB**.

---

### **6. Chat With Document**

Ask questions and get:
✔ Relevant section-aware answers  
✔ Cited sources  
✔ Expanders for each source  
✔ Multi-file support  
✔ Persistent chat history

---

### **7. PDF Export**

One-click export that contains:

- All Summaries
- All FAQs
- Full Chat History

Prepared using FPDF.

---

### **8. Fast Performance**

Caching and session-based parsing ensure:

- No unnecessary reprocessing
- No re-embedding
- No full reload on every question

---

## 🧰 Project Structure

knowledge-base-agent/
│
├── app.py # Main Streamlit Application
├── src/
│ ├── parser.py # PDF/DOCX/TXT/HTML parser
│ ├── chunker.py # Text chunker
│ ├── embedder.py # Gemini embedding
│ ├── vectorstore.py # Chroma vector database
│ ├── retriever.py # kNN search
│ └── llm.py # Gemini LLM wrapper
│
├── data/
│ ├── uploads/ # Uploaded documents
│ └── indexes/ # Vector DB storage
│
├── requirements.txt
├── README.md
└── .env.example

## ⚙️ Installation

### **1. Clone Repo**

```bash
git clone https://github.com/yourusername/knowledge-base-agent.git
cd knowledge-base-agent
2. Create Virtual Environment

python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
3. Install Dependencies

pip install -r requirements.txt
🔑 Environment Variables
Create a .env file:


GOOGLE_API_KEY=your_gemini_api_key_here
▶️ Run the App

streamlit run app.py
Then open:


http://localhost:8501
🚀 Deployment
The project works perfectly on:

Streamlit Cloud

Railway

Render

AWS EC2

Just upload:

app.py

src folder

requirements.txt

.env.example (not .env)

📝 License
MIT License
```
