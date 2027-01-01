import numpy as np
from collections import defaultdict

def stratified_split(
    X: list,
    y: list,
    test_size: float = 0.2,
    seed: int = 42
) -> dict:

    X = np.asarray(X)
    y = np.asarray(y)

    rng = np.random.default_rng(seed)
    dataset = defaultdict(list)

    for i, label in enumerate(y):
        dataset[label].append(i)

    train_idx, test_idx = [], []

    for label in sorted(dataset):

        class_indices = rng.permutation(dataset[label])
        nc = len(class_indices)

        if nc > 1 and test_size > 0:
            test_count = min(
                max(1, int(test_size * nc)),
                nc - 1
            )
        else:
            test_count = 0

        test_idx.extend(class_indices[:test_count])
        train_idx.extend(class_indices[test_count:])

    train_idx = np.sort(np.asarray(train_idx, dtype=int))
    test_idx = np.sort(np.asarray(test_idx, dtype=int))

    return {
        "X_train": X[train_idx],
        "X_test": X[test_idx],
        "y_train": y[train_idx],
        "y_test": y[test_idx]
    }