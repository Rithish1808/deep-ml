import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    nrows, ncols = A.shape

    idx = np.arange(A.size)

    rows = idx // ncols
    cols = idx % ncols

    return A[rows, cols]