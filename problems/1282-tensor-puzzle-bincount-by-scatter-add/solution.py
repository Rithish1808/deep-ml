import numpy as np

def bincount(a, n_bins):
    bins = np.arange(n_bins)
    bins = bins.reshape(-1, 1)

    mask = bins == a

    return mask.sum(axis=1)