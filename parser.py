import pdfplumber
from docx import Document
from pathlib import Path

def parse_pdf(path):
    pages = []
    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages, start=1):
            text = page.extract_text() or ""
            pages.append({"page": i, "text": text})
    return pages

def parse_docx(path):
    doc = Document(path)
    full_text = "\n".join([p.text for p in doc.paragraphs])
    return [{"page": 1, "text": full_text}]

def parse_txt(path):
    text = Path(path).read_text(encoding="utf-8", errors="ignore")
    return [{"page": 1, "text": text}]

def parse_file(path):
    ext = Path(path).suffix.lower()

    if ext == ".pdf":
        return parse_pdf(path)
    elif ext == ".docx":
        return parse_docx(path)
    elif ext == ".txt":
        return parse_txt(path)
    else:
        return []
