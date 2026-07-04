def hit_rate_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float:
    retrieved_at_k = retrieved_ids[:k]
    relevant_set = set(relevant_ids)

    return 1.0 if any(doc_id in relevant_set for doc_id in retrieved_at_k) else 0.0