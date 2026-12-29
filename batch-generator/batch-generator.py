import numpy as np

def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    """
    Returns a generator of (X_batch, y_batch) tuples.
    """
    # Write code here
    pass
    N = len(X)
    x = np.array(X)
    Y = np.array(y)

    index = np.array([i for i in range(N)])

    rng = np.random.default_rng(seed)

    sh_index = rng.permutation(index)

    result = []

    # print([sh_index[i : i + batch_size].tolist() for i in range(0, N, batch_size)])
    
    for i in range(0, N, batch_size):
        batch_index = sh_index[i : i+batch_size]

        if drop_last and len(batch_index) < batch_size:
            break

        yield x[batch_index], Y[batch_index]
            
            
        
        
        
        
    

    