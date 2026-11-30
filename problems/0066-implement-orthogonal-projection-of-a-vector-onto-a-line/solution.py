
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    #v dot l / l dot l times L
    numerator = sum(vec * line for vec, line in zip(v, L))
    denom = sum(line * line for line in L)
    out = [numerator / denom * line for line in L]


    return out

