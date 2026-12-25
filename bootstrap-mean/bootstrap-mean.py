import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    pass

    
    X = np.array(x)
    rng = np.random.default_rng(seed)

    bootstrap_sample = rng.choice(X, size = (n_bootstrap, len(x)), replace = True)

    bootstrap_sample_means = [0]*len(bootstrap_sample) 
    butstrp_mean, lower, upper = 0,0,0
    
    alpha = (1 - ci)/2
    
    for i, bss in enumerate(bootstrap_sample):
        butstrp_mean += np.mean(bss)
        bootstrap_sample_means[i] = np.mean(bss)

    bootstrap_sample_means.sort()

    def calcualate_quantile(sorted_data, q):
        index = q * (len(sorted_data) - 1)

        k = int(index)
        f = index - k

        next_k = min(k+1, len(sorted_data) - 1)

        return sorted_data[k] + f * (sorted_data[next_k] - sorted_data[k])

    lower = calcualate_quantile(bootstrap_sample_means, alpha)
    upper = calcualate_quantile(bootstrap_sample_means, (1 - alpha))

    
    
    return({"bootstrap_mean" : butstrp_mean/n_bootstrap, "lower":lower, "upper":upper})
 
        
    
        
        