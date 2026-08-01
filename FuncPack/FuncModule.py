# FuncModule provides common mathematical functions.


def Factorial(n):
    """Return the factorial of n using an iterative approach."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def SumUptoN(n):
    """Return the sum of all numbers from 1 to n."""
    if n < 0:
        raise ValueError("SumUptoN is not defined for negative numbers.")
    return n * (n + 1) // 2


def EvenOrOddCheck(n):
    """Return a string indicating whether n is even or odd."""
    return "Even" if n % 2 == 0 else "Odd"
