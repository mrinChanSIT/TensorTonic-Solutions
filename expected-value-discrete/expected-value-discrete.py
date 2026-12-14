import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    pass
    E = 0
    for xi,pi in zip(x, p):
        E += xi*pi

    return E