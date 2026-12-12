import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    pass

    n = len(A)
    m = len(A[0])
    # print(n,m)
    aT = [[0 for _ in range(n)] for _ in range(m)]

    for i in range(n):
        for j in range(m):
          aT[j][i] = A[i][j]
            
    return(np.array(aT))
            
    
