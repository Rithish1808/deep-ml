import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    rows = np.arange(n).reshape(-1 , 1)
    cols = np.arange(n)

    return (rows == cols).astype(np.float64)

    pass
