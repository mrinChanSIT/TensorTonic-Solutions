import numpy as np
import math

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    pass
    X = np.asarray(x, dtype = float)

    return np.where(X >= 0, 1/(1 + np.exp(-X)), np.exp(X)/(1 + np.exp(X)))

    