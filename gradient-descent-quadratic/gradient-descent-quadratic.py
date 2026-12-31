def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    x = x0
    for _ in range(steps):
        grad = 2 * a * x + b   # derivative of f(x) = a x^2 + b x + c
        x = x - lr * grad
    return x