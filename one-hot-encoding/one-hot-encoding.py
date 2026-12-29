import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    pass
    N = len(y)
    K = max(y) + 1 if num_classes == None else num_classes
    one_hot = np.zeros((N, K))

    for i,v in enumerate(y):
        one_hot[i][v] = 1.0
    
    return(one_hot)
    