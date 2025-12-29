from typing import List, Dict
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from chunker import semantic_chunk_documents
from pdf_loader import load_pdf_with_metadata
from src.config import PDF_PATH, VECTOR_DB_PATH



def build_vector_store(chunks: List[Dict]):
    """
    Create and persist a Chroma vector store using LOCAL HuggingFace embeddings.
    """
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    texts = [chunk["text"] for chunk in chunks]
    metadatas = [
        {
            "chunk_id": chunk["chunk_id"],
            "section": chunk["section"]
        }
        for chunk in chunks
    ]

    vectorstore = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas,
        persist_directory=VECTOR_DB_PATH
    )

    vectorstore.persist()
    return vectorstore


if __name__ == "__main__":
    pages = load_pdf_with_metadata(PDF_PATH)
    chunks = semantic_chunk_documents(pages)
    build_vector_store(chunks)
    print("Vector store created successfully with local embeddings")
