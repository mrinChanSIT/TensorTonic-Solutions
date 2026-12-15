import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pass
    u = p
    var = p*(1-p)
    pmf = [0]*len(x)
    for i in range(len(x)):
        if x[i] == 1:
            pmf[i] = p
        else:
            pmf[i] = 1-p

    pmf = np.array(pmf)
    return {"pmf":pmf, "mean":u, "variance": var}
    
            
    