import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
    pass
    X = np.asarray(matrix)
    norm_ord = None
    if norm_type == "l1":
        norm_ord = 1
    elif norm_type == "l2":
        norm_ord = 2
    elif norm_type == "max":
        norm_ord = np.inf
    
    norm = np.linalg.norm(X.ravel() if axis is None else X, ord = norm_ord, axis = axis)

    norm = np.where(norm == 0,1, norm)
    
    if axis == 1:
        return X/ norm[:, None]
    else:
        return X/ norm
        
