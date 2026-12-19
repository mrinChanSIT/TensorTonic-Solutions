import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    # Write code here
    
    N = len(X)
    x = np.asarray(X)
    u = np.mean(x, axis = 0)
    x_c = x - u

    # std_x = np.std(x)
    # print(std_x)
    std_xc = np.std(x_c, axis = 0, ddof = 1)
    print(std_xc)
    sample_covar = np.dot(x_c.T,x_c)/(N - 1)

    PCM = sample_covar/(std_xc[:,None]*std_xc[None, :] )

    return PCM

    