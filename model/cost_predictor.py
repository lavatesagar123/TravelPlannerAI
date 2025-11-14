import numpy as np

def predict_cost(days, num_people, destination_type):
    # Simple heuristic-based predictor (starter)
    base_cost = 2200 if destination_type.lower() == "hill" else 1600
    total = base_cost * days * max(1, num_people)
    # add a small random buffer
    return int(round(total + np.random.randint(500, 4000)))
