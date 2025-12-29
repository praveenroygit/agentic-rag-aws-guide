import fitz  # PyMuPDF
from typing import List, Dict
from pathlib import Path
from src.config import PDF_PATH



def load_pdf_with_metadata(pdf_path: Path) -> List[Dict]:
    """
    Load PDF and return structured text with page-level metadata.
    """
    doc = fitz.open(pdf_path)
    documents = []

    for page_number, page in enumerate(doc, start=1):
        text = page.get_text("text").strip()
        if not text:
            continue

        documents.append({
            "page": page_number,
            "text": text
        })

    return documents


if __name__ == "__main__":
    docs = load_pdf_with_metadata(PDF_PATH)
    print(f"Loaded {len(docs)} pages from PDF")



