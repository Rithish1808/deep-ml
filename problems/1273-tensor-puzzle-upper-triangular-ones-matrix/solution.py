import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here

    rows = np.arange(n).reshape(n , 1)

    cols = np.arange(n)

    return (rows  <= cols).astype(np.float64)
    pass
