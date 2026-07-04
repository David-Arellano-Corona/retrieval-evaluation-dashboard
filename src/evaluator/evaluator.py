import pandas as pd

from src.dataset.evaluation_dataset import Query
from src.metrics.recall import recall_at_k
from src.metrics.precision import precision_at_k
from src.metrics.hit_rate import hit_rate_at_k
from src.metrics.mrr import mrr_at_k
from src.metrics.ndcg import ndcg_at_k
from src.metrics.map_score import average_precision_at_k
from src.retrieval.base_retriever import BaseRetriever


class RetrievalEvaluator:
    def __init__(self, retriever: BaseRetriever, queries: list[Query]):
        self.retriever = retriever
        self.queries = queries

    def evaluate(self, top_k_values: list[int]) -> pd.DataFrame:
        experiment_results = []

        for top_k in top_k_values:
            query_scores = []

            for query in self.queries:
                retrieved_docs = self.retriever.retrieve(query.text, top_k)
                retrieved_ids = [doc["document_id"] for doc in retrieved_docs]

                scores = {
                    "recall": recall_at_k(retrieved_ids, query.relevant_document_ids, top_k),
                    "precision": precision_at_k(retrieved_ids, query.relevant_document_ids, top_k),
                    "hit_rate": hit_rate_at_k(retrieved_ids, query.relevant_document_ids, top_k),
                    "mrr": mrr_at_k(retrieved_ids, query.relevant_document_ids, top_k),
                    "ndcg": ndcg_at_k(retrieved_ids, query.relevant_document_ids, top_k),
                    "map": average_precision_at_k(retrieved_ids, query.relevant_document_ids, top_k),
                }

                query_scores.append(scores)

            experiment_results.append({
                "top_k": top_k,
                "recall@k": self._average(query_scores, "recall"),
                "precision@k": self._average(query_scores, "precision"),
                "hit_rate@k": self._average(query_scores, "hit_rate"),
                "mrr@k": self._average(query_scores, "mrr"),
                "ndcg@k": self._average(query_scores, "ndcg"),
                "map@k": self._average(query_scores, "map"),
            })

        return pd.DataFrame(experiment_results)

    @staticmethod
    def _average(scores: list[dict], metric_name: str) -> float:
        return sum(score[metric_name] for score in scores) / len(scores)