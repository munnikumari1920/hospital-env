def priority_agent(patients):
    priority = {"emergency": 3, "urgent": 2, "normal": 1}
    
    best_index = 0
    best_score = -1

    for i, p in enumerate(patients):
        score = priority[p["severity"]] - (p["wait_time"] * 0.1)
        if score > best_score:
            best_score = score
            best_index = i

    return best_index