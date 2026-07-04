import math


def dcg_at_k(relevance_scores: list[int]) -> float:
    score = 0.0

    for index, relevance in enumerate(relevance_scores, start=1):
        score += relevance / math.log2(index + 1)

    return score


def ndcg_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float:
    relevant_set = set(relevant_ids)

    relevance_scores = [
        1 if doc_id in relevant_set else 0
        for doc_id in retrieved_ids[:k]
    ]

    ideal_relevance_scores = sorted(relevance_scores, reverse=True)

    dcg = dcg_at_k(relevance_scores)
    idcg = dcg_at_k(ideal_relevance_scores)

    if idcg == 0:
        return 0.0

    return dcg / idcg