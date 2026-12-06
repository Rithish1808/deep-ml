import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    A = np.ones(a.size)

    x = np.tril(A)

    return (x @ a)
    pass
