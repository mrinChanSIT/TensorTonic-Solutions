import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
    """
    # Write code here
    pass
    x = np.asarray(X)
    u = np.mean(x, axis = 0)

    X_c = x - u

    return np.dot(X_c.T, x)/(len(X) - 1)