import pdfplumber
from docx import Document


def extract_text(f):
    """Return plain text from an uploaded .pdf or .docx file."""
    name = f.name.lower()
    if name.endswith(".pdf"):
        parts = []
        with pdfplumber.open(f) as pdf:
            for page in pdf.pages:
                parts.append(page.extract_text() or "")
        return "\n".join(parts)
    if name.endswith(".docx"):
        doc = Document(f)
        return "\n".join(p.text for p in doc.paragraphs)
    raise ValueError("Only PDF and DOCX files are supported.")
