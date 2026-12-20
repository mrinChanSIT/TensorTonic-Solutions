import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    # Write code here
    pass
    X = np.asarray(matrix, dtype=float)
    eigenvalues = np.linalg.eigvals(X)

    return np.sort(eigenvalues.real)