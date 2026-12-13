import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    pass
    #1
    # n = len(x)
    # u = sum(x)/n

    # var = 0
    # for xi in x:
    #     var += (xi - u)**2
    # var /= (n-1)

    # std = math.sqrt(var)

    # return {"variance":var, "standard_deviation": std}

    #2 - using Numpy
    x = np.array(x)

    return {"variance":np.var(x, ddof = 1), "standard_deviation": np.std(x, ddof = 1)}