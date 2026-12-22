import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """
    # Write code here
    pass
    X = np.asarray(x)
    s = np.std(X, ddof = 1)
    if  np.mean(X) == mu0:
        return 0
    elif s == 0:
        return np.inf

    t = (np.mean(X) - mu0)/(s/math.sqrt(len(X)))

    return t