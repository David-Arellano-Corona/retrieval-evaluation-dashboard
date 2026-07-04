def average_precision_at_k(retrieved_ids: list[str], relevant_ids: list[str], k: int) -> float:
    relevant_set = set(relevant_ids)

    if not relevant_set:
        return 0.0

    hits = 0
    precision_sum = 0.0

    for index, doc_id in enumerate(retrieved_ids[:k], start=1):
        if doc_id in relevant_set:
            hits += 1
            precision_sum += hits / index

    denominator = min(len(relevant_set), k)

    if denominator == 0:
        return 0.0

    return precision_sum / denominator