import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
    """
    # Write code here
    N = len(X)
    x = np.asarray(X)
    feature_means = np.mean(x, axis = 0)

    X_c = x - feature_means # centered data

    C = np.dot(X_c.T, X_c)/ (N - 1) # covariance matrix
    
    eigenvalues, eigenvectors = np.linalg.eigh(C) # eigenvalues/ vectors

    indices = np.argsort(eigenvalues)[::-1] # advance indexing for sorting in reverse

    eigenvalues = eigenvalues[indices]

    eigenvectors = eigenvectors[:, indices]

    W = eigenvectors[:,:k] # W matrix : d x k , with columns as top-k eigen vectors.

    X_proj = np.dot(X_c, W) # projection of the centered data onto the eigenvectors.

    return X_proj.tolist()

    

    
    