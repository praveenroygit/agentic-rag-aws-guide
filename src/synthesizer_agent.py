from typing import List, Dict


class SynthesizerAgent:
    """
    Agent responsible for synthesizing a grounded, cited answer
    from retrieved passages.
    """

    def synthesize(
        self,
        query: str,
        retrieved_passages: List[Dict]
    ) -> str:
        """
        Create a structured answer strictly from retrieved content.
        """
        if not retrieved_passages:
            return (
                "This information is not available in the provided "
                "AWS RAG guide."
            )

        answer_lines = []
        citations = []

        answer_lines.append(f"Question: {query}\n")
        answer_lines.append("Answer:\n")

        for idx, passage in enumerate(retrieved_passages, start=1):
            section = passage["metadata"].get("section", "Unknown section")
            text = passage["text"]

            answer_lines.append(
                f"{idx}. {text.strip()[:400]}..."
            )

            citations.append(
                f"(Section: {section}, Chunk: {passage['metadata'].get('chunk_id')})"
            )

        answer_lines.append("\nCitations:")
        for c in citations:
            answer_lines.append(c)

        return "\n".join(answer_lines)


if __name__ == "__main__":
    # Simple test
    sample_passages = [
        {
            "text": "Knowledge Bases for Amazon Bedrock is a fully managed RAG option.",
            "metadata": {
                "section": "Fully managed RAG options",
                "chunk_id": "chunk_3"
            }
        }
    ]

    agent = SynthesizerAgent()
    print(
        agent.synthesize(
            "What are fully managed RAG options?",
            sample_passages
        )
    )
