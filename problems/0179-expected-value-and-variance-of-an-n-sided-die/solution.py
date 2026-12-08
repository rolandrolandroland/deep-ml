def dice_statistics(n: int) -> tuple[float, float]:
    """
    Compute the expected value and variance of a fair n-sided die roll.

    Args:
        n (int): Number of sides of the die

    Returns:
        tuple: (expected_value, variance)
    """
    # Your code here
    options = range(n+1) 
    exp = sum(options[1:]) / n
    var = sum((x - exp)**2 for x in options[1:]) / (n)
    return exp, var