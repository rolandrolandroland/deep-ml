def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
    """
    Compute the determinant and trace of a square matrix.
    
    Args:
        matrix: A square matrix (n x n) represented as list of lists
    
    Returns:
        Tuple of (determinant, trace)
    """
    # Your code here
    n = len(matrix)
    tc = []
    # Create a float copy so the original matrix isn't modified
    M = [list(map(float, row)) for row in matrix]
    det = 1.0

    for i in range(n):
        # Find pivot row
        pivot = i
        tc.append(matrix[i][i])
        while pivot < n and M[pivot][i] == 0:
            pivot += 1
        if pivot == n:
            return (0.0, sum(tc))  # Matrix is singular

        # Swap rows if needed (swapping flips the sign of the determinant)
        if pivot != i:
            M[i], M[pivot] = M[pivot], M[i]
            det *= -1

        det *= M[i][i]

        # Eliminate entries below the pivot
        for j in range(i + 1, n):
            factor = M[j][i] / M[i][i]
            for k in range(i, n):
                M[j][k] -= factor * M[i][k]
    return(det, sum(tc))