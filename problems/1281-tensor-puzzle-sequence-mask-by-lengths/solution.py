import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    # Your code here
    positions = np.arange(values.shape[1])
    colss = lengths.reshape(-1, 1)

    mat = positions < colss

    return np.where(mat, values, 0)

    pass
