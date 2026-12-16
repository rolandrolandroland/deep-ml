import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    vg = v[g]
    z = np.zeros_like(v)
    z[:len(vg)] = vg
    return z
