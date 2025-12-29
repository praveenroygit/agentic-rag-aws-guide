from typing import Dict, List


class PlannerAgent:
    """
    Agent responsible for analyzing user queries and deciding retrieval strategy.
    """

    def analyze_query(self, query: str) -> Dict:
        """
        Analyze query intent and determine sections to retrieve.
        """
        query_lower = query.lower()

        if "compare" in query_lower or "difference" in query_lower:
            intent = "comparison"
            sections = [
                "Fully managed RAG options",
                "Custom RAG architectures"
            ]

        elif "retriever" in query_lower:
            intent = "definition"
            sections = ["Retrievers"]

        elif "generator" in query_lower:
            intent = "definition"
            sections = ["Generators"]

        elif "fine-tuning" in query_lower:
            intent = "comparison"
            sections = ["RAG vs. fine-tuning"]

        else:
            intent = "general"
            sections = []

        return {
            "intent": intent,
            "sections": sections,
            "multi_pass": len(sections) > 1
        }


if __name__ == "__main__":
    planner = PlannerAgent()

    queries = [
        "Compare fully managed RAG options with custom architectures",
        "What are the retriever options for RAG?",
        "Explain the role of a generator in RAG"
    ]

    for q in queries:
        print(f"\nQuery: {q}")
        print(planner.analyze_query(q))
