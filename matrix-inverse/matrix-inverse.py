import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    pass
    A = np.array(A, dtype = float)
    n = A.shape[0]

    #Augmented Matrix
    aug = np.hstack((A, np.eye(n)))

    for i in range(n):

        #Partial Pivot
        pivot = i + np.argmax(np.abs(aug[i:,i]))

        if aug[pivot, i] == 0:
            return None

        #swap rows --> 
        # [[0,1]] : means select rows at indices 0 and 1 :  Numpy fancy indexing.
        aug[[i,pivot]] = aug[[pivot, i]]

        #Normalize
        aug[i] /= aug[i,i]

        #Eliminate other elements in the column
        for j in range(n):
            if j != i:
                aug[j] -= aug[j,i] * aug[i]

    return aug[:,n:]
                

        