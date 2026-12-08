import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    g_exps = range(len(g_coeffs)-1, -1, -1)
    h_exps = range(len(h_coeffs)-1, -1, -1)
    g = sum(g_coef *(x**g_exp) for g_coef, g_exp in zip(g_coeffs, g_exps))
    h = sum(h_coef *(x**h_exp) for h_coef, h_exp in zip(h_coeffs, h_exps))
    gd= sum((g_coef * g_exp) *(x**(g_exp-1))for g_coef, g_exp in zip(g_coeffs[:-1], g_exps[:-1]))
    hd = sum((h_coef *h_exp)*(x**(h_exp-1)) for h_coef, h_exp in zip(h_coeffs[:-1], h_exps[:-1]))
    return ((h * gd) - (hd *g)) / h**2