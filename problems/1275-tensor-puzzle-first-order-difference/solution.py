import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    # Your code here
    a_i = a[1:]
    a_i1 = a[:-1]
    out = a
    out[1:] = a_i - a_i1
    return out