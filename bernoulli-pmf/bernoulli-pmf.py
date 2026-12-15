import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pass
    x = np.asarray(x)
    
    u = p
    var = p*(1-p)
    pmf = np.where(x == 1, p, 1-p)
    
    return {"pmf":pmf, "mean":u, "variance": var}
    
            
    