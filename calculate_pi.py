"""
Calculate Pi using Ramanujan's Formula (n = 0)

Ramanujan discovered a rapidly converging series for 1/pi:

    1/pi = (2*sqrt(2) / 9801) * sum_{n=0}^{inf} [ (4n)! * (1103 + 26390*n) / ((n!)^4 * 396^(4n)) ]

This program computes pi using only the n=0 term, which already gives
8 correct decimal places of pi.
"""

import math
import sys


def factorial(n: int) -> int:
    """Compute factorial of n."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def ramanujan_pi(n: int) -> float:
    """
    Calculate pi using Ramanujan's formula for a single term n.

    Args:
        n: The term index (0, 1, 2, ...)

    Returns:
        pi calculated using the n-th term of Ramanujan's series.
    """
    four_n_factorial = factorial(4 * n)
    numerator = four_n_factorial * (1103 + 26390 * n)
    denominator = (factorial(n) ** 4) * (396 ** (4 * n))

    # Ramanujan's series for 1/pi
    one_over_pi = (2 * math.sqrt(2) / 9801) * (numerator / denominator)

    return 1.0 / one_over_pi


def main():
    """Main function to calculate and display pi using Ramanujan's formula."""
    n = 0

    pi_value = ramanujan_pi(n)

    print("=" * 50)
    print("  Pi Calculation using Ramanujan's Formula")
    print(f"  Term: n = {n}")
    print("=" * 50)
    print()
    print(f"  Calculated pi: {pi_value:.15f}")
    print(f"  Actual   pi:   {math.pi:.15f}")
    print()
    print(f"  Difference:  {abs(pi_value - math.pi):.2e}")
    print()
    print(f"  Correct decimal places: {count_correct_decimals(pi_value, math.pi)}")
    print("=" * 50)

    return pi_value


def count_correct_decimals(calculated: float, actual: float) -> int:
    """Count how many decimal places match between calculated and actual pi."""
    diff = abs(calculated - actual)
    if diff == 0:
        return -1  # perfect match

    # Number of correct decimals is roughly -log10(diff)
    return max(0, int(-math.log10(diff)) - 1)


if __name__ == "__main__":
    main()
