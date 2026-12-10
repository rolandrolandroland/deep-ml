def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if mode == "row":
        means = [sum(row)/len(row) for row in matrix]
    if mode == "column":
        means = [sum(column)/len(column) for column in zip(*matrix)]
    return means