import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
    # Write code here
    pass
    x = np.asarray(X)
    means = np.mean(x, axis = axis, keepdims = True)
    std = np.std(x, axis = axis, keepdims = True)

    safe_std = np.where(std <= eps, 1, std)

    Z = (x - means)/ safe_std

    return np.where(std <= eps, 0, Z)