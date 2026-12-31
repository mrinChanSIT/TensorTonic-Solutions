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
    # fold_size = N//k ; reminder = N % k
    print(folds)
    result = []
    start = 0

    for val_idx in folds:
        # size = fold_size + (1 if i < reminder else 0)
        #  end = start + size
        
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