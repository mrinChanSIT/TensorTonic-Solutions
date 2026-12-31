import numpy as np

def kfold_split(N: int, k: int, shuffle: bool = True, seed: int = 0) -> list:
    """
    Returns a list of dictionaries with train_idx and val_idx.
    """
    # Write code here
    indices = np.arange(N)

    if shuffle:
        rng = np.random.default_rng(seed)
        indices = rng.permutation(indices)

    folds = np.array_split(indices, k)

    result = []
    start = 0

    for val_idx in folds:
        end = start + len(val_idx)

        train_idx = np.concatenate(
            (indices[:start], indices[end:])
        )

        result.append({
            "train_idx": train_idx,
            "val_idx": val_idx
        })

        start = end

    return result