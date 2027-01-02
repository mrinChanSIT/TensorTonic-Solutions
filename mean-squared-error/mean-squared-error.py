import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    pass

    N = len(y_pred)


    mse = 0

    for yp , yt in zip(y_pred, y_true):
        mse += (yp - yt)**2

    return (mse / N)