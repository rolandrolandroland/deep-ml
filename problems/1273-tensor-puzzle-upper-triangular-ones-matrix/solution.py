import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    vec = np.arange(n)
    out = (vec[None, :] >= vec[:,None]).astype(np.float64)
    return out
