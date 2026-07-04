def precision_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float:
    retrieved_at_k = retrieved_ids[:k]
    relevant_set = set(relevant_ids)

    if k == 0:
        return 0.0

    hits = len(set(retrieved_at_k) & relevant_set)

    return hits / k