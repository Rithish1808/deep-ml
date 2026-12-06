import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    # Your code here

    return A.flatten()[::A.shape[0]+1]
    pass
