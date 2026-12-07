import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    n = v[g].copy()

    x = v.size - n.size

    return np.concatenate((n , np.zeros(x)))

    pass
