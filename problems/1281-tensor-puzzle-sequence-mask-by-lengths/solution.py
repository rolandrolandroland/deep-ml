import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    # Your code here
    max = values.shape[1]
    vec = np.arange(max)
    mat = (vec[None,:] < lengths[:,None])
    return values * mat
