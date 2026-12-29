from collections import defaultdict
import numpy as np
def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    pass
    encoding = defaultdict(lambda: np.array([0.0, 0.0]))
    
    for k , v in zip(categories, targets):
        encoding[k][0] += v
        encoding[k][1] += 1

    means = {
        k : total / count
        for k, (total, count) in encoding.items()
    }

    return [means[cat] for cat in categories]
