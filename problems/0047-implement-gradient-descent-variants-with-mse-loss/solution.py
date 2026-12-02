import numpy as np

def gradient_descent(X, y, weights, learning_rate, n_epochs, batch_size=1, method='batch'):
    """
    Perform gradient descent optimization.
    
    Args:
        X: Feature matrix of shape (m, n)
        y: Target values of shape (m,)
        weights: Initial weights of shape (n,)
        learning_rate: Step size for gradient descent
        n_epochs: Number of complete passes through the dataset
        batch_size: Size of batches for mini-batch gradient descent (default: 1)
        method: Type of gradient descent ('batch', 'stochastic', or 'mini_batch')
    
    Returns:
        Optimized weights
    """
    # Your code here
    m, n = X.shape
    y = y.reshape(-1, 1)
    theta = weights.reshape(-1, 1).copy()
    if method == 'batch':
        for i in range(n_epochs):
            diff = X @ theta -y 
            grad = X.T @ diff /m *2
            theta = theta -grad * learning_rate
    if method == 'stochastic' or method == 'mini_batch':
        if method == 'stochastic':
            batch_size = 1
        for i in range(n_epochs):
            for j in range(0, m, batch_size):
                X_j = X[j:j+batch_size]
                y_j = y[j:j+batch_size]
                diff = X_j@ theta - y_j
                grad = X_j.T @ diff / len(X_j) *2
                theta = theta - grad* learning_rate
    return theta.flatten()
