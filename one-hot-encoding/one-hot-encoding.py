import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    N = len(y)
    K = max(y) + 1 if num_classes == None else num_classes
    one_hot = np.zeros((N, K))
    # 1
    # for i,v in enumerate(y):
    #     one_hot[i][v] = 1.0

    # 2
    one_hot[np.arange(N), y] = 1.0
    return(one_hot)
    