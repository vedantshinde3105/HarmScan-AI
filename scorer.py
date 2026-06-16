def calculate_score(results):
    score = 10
    for item in results:
        penalty = item["penalty"]
        score = score - penalty
    score = max(0, score)
    return score
    