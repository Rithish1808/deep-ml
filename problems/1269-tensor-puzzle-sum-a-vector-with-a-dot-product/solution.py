import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    # Your code here
    n = a.size
    b = np.arange(n , dtype = np.float64)* 0 + 1

    return a @ b
    pass
