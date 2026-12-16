import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    vec = np.arange(len(a))
    mat = (vec[None,:] <= vec[:,None]).astype(np.float64)
    out = mat @ a
    return out
