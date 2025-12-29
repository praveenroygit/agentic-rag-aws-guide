import re
from typing import List, Dict
from src.config import PDF_PATH
from src.pdf_loader import load_pdf_with_metadata


SECTION_PATTERN = re.compile(
    r"(Generative AI options for querying custom documents|"
    r"Fully managed RAG options|"
    r"Custom RAG architectures|"
    r"Retrievers|"
    r"Generators|"
    r"RAG vs\. fine-tuning)",
    re.IGNORECASE
)


def semantic_chunk_documents(pages: List[Dict]) -> List[Dict]:
    """
    Split document into semantic chunks based on section headings.
    """
    chunks = []
    current_section = "Introduction"
    buffer_text = []
    chunk_id = 0

    for page in pages:
        text = page["text"]

        lines = text.split("\n")
        for line in lines:
            match = SECTION_PATTERN.search(line)
            if match:
                if buffer_text:
                    chunks.append({
                        "chunk_id": f"chunk_{chunk_id}",
                        "section": current_section,
                        "text": " ".join(buffer_text).strip()
                    })
                    chunk_id += 1
                    buffer_text = []

                current_section = match.group().strip()

            buffer_text.append(line)

    if buffer_text:
        chunks.append({
            "chunk_id": f"chunk_{chunk_id}",
            "section": current_section,
            "text": " ".join(buffer_text).strip()
        })

    return chunks


if __name__ == "__main__":
    pages = load_pdf_with_metadata(PDF_PATH)
    chunks = semantic_chunk_documents(pages)
    print(f"Created {len(chunks)} semantic chunks")
    print("Sample chunk:")
    print(chunks[0])
