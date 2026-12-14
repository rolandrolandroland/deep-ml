import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    ones = np.arange(n, dtype = np.float64)
    out = (ones[:,None] == ones[None,:]).astype(np.float64)
    return out
