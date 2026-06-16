#!/usr/bin/env python3
"""A simple Python project."""


def greet(name: str) -> str:
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to Python."


def fibonacci(n: int) -> list[int]:
    """Generate the first n Fibonacci numbers."""
    if n <= 0:
        return []
    fib = [0, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib[:n]


class Calculator:
    """A simple calculator class."""

    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b


if __name__ == "__main__":
    print(greet("Developer"))
    print(f"Fibonacci(10): {fibonacci(10)}")

    calc = Calculator()
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 / 3 = {calc.divide(10, 3):.2f}")
