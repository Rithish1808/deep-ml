import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    # Your code here

    b = a[:-1]
    c = a[1:]

    

    return np.hstack((a[0] , c-b))
    pass
