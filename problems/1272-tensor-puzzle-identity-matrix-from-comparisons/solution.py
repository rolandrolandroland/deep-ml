import numpy as np

def eye(n: int) -> np.ndarray:
    """n x n identity matrix without np.eye."""
    # Your code here
    ones = np.arange(n, dtype = np.float64)
    out = np.ndarray((n, n)) *0.0
    for i in range(n):
        for j in range(n):
            if i ==j:
                out[i, j] = 1
    return out
