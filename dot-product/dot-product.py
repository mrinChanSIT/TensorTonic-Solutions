import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    pass
    # dot = 0
    # if x == [] or y == []:
    #     return 
    # for i, j in zip(x, y):
    #     dot += i*j

    # return dot

    # return np.dot(x,y
    x = np.array(x)
    y = np.array(y)

    return x.T@y