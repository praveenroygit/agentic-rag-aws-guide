from typing import List, Dict, Optional
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

from src.config import VECTOR_DB_PATH



class RetrievalAgent:
    """
    Agent responsible for retrieving relevant passages from the vector store.
    """

    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vectorstore = Chroma(
            persist_directory=VECTOR_DB_PATH,
            embedding_function=self.embeddings
        )

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        section: Optional[str] = None
    ) -> List[Dict]:
        """
        Retrieve top-k relevant chunks, optionally filtered by section.
        """
        if section:
            results = self.vectorstore.similarity_search_with_score(
                query,
                k=top_k,
                filter={"section": section}
            )
        else:
            results = self.vectorstore.similarity_search_with_score(
                query,
                k=top_k
            )

        retrieved = []
        for doc, score in results:
            retrieved.append({
                "text": doc.page_content,
                "metadata": doc.metadata,
                "score": score
            })

        return retrieved


if __name__ == "__main__":
    agent = RetrievalAgent()
    results = agent.retrieve(
        query="What are the retriever options for RAG on AWS?",
        top_k=3
    )

    print("Retrieved passages:")
    for r in results:
        print(f"- Section: {r['metadata']['section']}, Score: {r['score']}")
