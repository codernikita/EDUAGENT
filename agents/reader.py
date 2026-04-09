import fitz  # PyMuPDF

def extract_text(pdf_path: str) -> list[str]:
    """Extract text and split into chunks (one per page or logical section)."""
    doc = fitz.open(pdf_path)
    chunks = []
    for page in doc:
        text = page.get_text().strip()
        if text:
            chunks.append(text)
    return chunks