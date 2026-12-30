import numpy as np

def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    pass
    X = np.asarray(X, dtype=float)

    original_shape = X.shape

    if X.ndim == 1:
        X = X[:, None]

    mask = np.isnan(X)
    
    valid_cols = ~np.all(mask, axis=0)
    print(valid_cols)

    fill_values = np.zeros(X.shape[1])

    if strategy == "mean":
        fill_values[valid_cols] = np.nanmean(
            X[:, valid_cols], axis=0
        )

    elif strategy == "median":
        fill_values[valid_cols] = np.nanmedian(
            X[:, valid_cols], axis=0
        )

    return np.where(mask, fill_values, X).reshape(original_shape) 