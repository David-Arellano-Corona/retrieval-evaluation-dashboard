from src.dataset.evaluation_dataset import load_documents, load_queries
from src.evaluator.evaluator import RetrievalEvaluator
from src.reports.dashboard import RetrievalDashboard
from src.retrieval.in_memory_retriever import InMemoryRetriever


def main() -> None:
    documents = load_documents()
    queries = load_queries()

    retriever = InMemoryRetriever(documents=documents)

    evaluator = RetrievalEvaluator(
        retriever=retriever,
        queries=queries,
    )

    top_k_values = [3, 5, 10]

    results = evaluator.evaluate(top_k_values=top_k_values)

    RetrievalDashboard.show_metrics_table(results)
    RetrievalDashboard.show_diagnostics(results)


if __name__ == "__main__":
    main()