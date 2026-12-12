"""Fibonacci series program.

Usage:
    python fibonacci.py          # prompts for how many terms
    python fibonacci.py 10       # prints the first 10 terms
"""

import sys


def fibonacci(n):
    """Return a list with the first n Fibonacci numbers (starting 0, 1)."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    series = []
    a, b = 0, 1
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series


def main():
    if len(sys.argv) > 1:
        raw = sys.argv[1]
    else:
        raw = input("How many Fibonacci terms? ")
    try:
        n = int(raw)
        if n < 0:
            raise ValueError
    except ValueError:
        print("Please enter a non-negative whole number.")
        sys.exit(1)

    print(" ".join(str(x) for x in fibonacci(n)))


if __name__ == "__main__":
    main()
