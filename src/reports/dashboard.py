import pandas as pd


class RetrievalDashboard:
    @staticmethod
    def show_metrics_table(results: pd.DataFrame) -> None:
        formatted_results = results.copy()

        metric_columns = [
            "recall@k",
            "precision@k",
            "hit_rate@k",
            "mrr@k",
            "ndcg@k",
            "map@k",
        ]

        for column in metric_columns:
            formatted_results[column] = formatted_results[column].round(4)

        print("\n=== Retrieval Evaluation Dashboard ===\n")
        print(formatted_results.to_markdown(index=False))

    @staticmethod
    def show_diagnostics(results: pd.DataFrame) -> None:
        print("\n=== Automatic Diagnostics ===\n")

        best_result = results.sort_values(by="top_k").iloc[-1]

        recall = best_result["recall@k"]
        precision = best_result["precision@k"]
        mrr = best_result["mrr@k"]
        ndcg = best_result["ndcg@k"]
        map_score = best_result["map@k"]

        if recall < 0.70:
            print("- Recall bajo: el retriever no está recuperando suficientes documentos relevantes.")
            print("  Posible causa: embeddings débiles, mal chunking futuro o candidate retrieval limitado.")

        if precision < 0.40:
            print("- Precision baja: se están recuperando muchos documentos irrelevantes.")
            print("  Posible causa: ruido semántico, top_k demasiado alto o falta de filtros por metadata.")

        if mrr < 0.60:
            print("- MRR bajo: los documentos relevantes aparecen tarde en el ranking.")
            print("  Posible causa: falta de reranking o similitud semántica insuficiente.")

        if ndcg < 0.70:
            print("- NDCG bajo: el orden del ranking no es suficientemente bueno.")
            print("  Posible causa: el primer retrieval trae candidatos útiles, pero mal ordenados.")

        if map_score < 0.60:
            print("- MAP bajo: el sistema no mantiene buena precisión a lo largo del ranking.")
            print("  Posible causa: mezcla de resultados relevantes e irrelevantes.")

        if (
            recall >= 0.70
            and precision >= 0.40
            and mrr >= 0.60
            and ndcg >= 0.70
            and map_score >= 0.60
        ):
            print("- El pipeline tiene un comportamiento inicial saludable para una POC.")
            print("  Siguiente paso futuro: probar filtros, chunking, Qdrant y reranking.")