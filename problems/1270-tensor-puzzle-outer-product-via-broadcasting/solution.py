import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Your code here
    outer = np.zeros((len(a), len(b)))
    for i in range(len(a)):
        for j in range(len(b)):
            outer[i,j] = a[i] * b[j]
    return outer
