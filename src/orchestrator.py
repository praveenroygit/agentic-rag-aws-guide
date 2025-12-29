from src.planner_agent import PlannerAgent
from src.retrieval_agent import RetrievalAgent
from src.synthesizer_agent import SynthesizerAgent


class AgenticRAGOrchestrator:
    """
    Coordinates Planner, Retriever, and Synthesizer agents.
    """

    def __init__(self):
        self.planner = PlannerAgent()
        self.retriever = RetrievalAgent()
        self.synthesizer = SynthesizerAgent()

    def run(self, query: str) -> str:
        # 1. Planner decides strategy
        plan = self.planner.analyze_query(query)

        print("\n[Planner Decision]")
        print(plan)

        retrieved_passages = []

        # 2. Retrieve based on planner decision
        if plan["sections"]:
            for section in plan["sections"]:
                results = self.retriever.retrieve(
                    query=query,
                    section=section,
                    top_k=3
                )
                retrieved_passages.extend(results)
        else:
            retrieved_passages = self.retriever.retrieve(
                query=query,
                top_k=5
            )

        print("\n[Retriever Results]")
        for r in retrieved_passages:
            print(
                f"- Section: {r['metadata']['section']}, "
                f"Score: {r['score']}"
            )

        # 3. Synthesize final answer
        answer = self.synthesizer.synthesize(
            query=query,
            retrieved_passages=retrieved_passages
        )

        return answer


if __name__ == "__main__":
    orchestrator = AgenticRAGOrchestrator()

    query = "Compare fully managed RAG options with custom RAG architectures"
    response = orchestrator.run(query)

    print("\n[Final Answer]")
    print(response)
