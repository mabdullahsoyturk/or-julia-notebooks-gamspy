"""Least absolute deviations regression as goal program (lad.ipynb)."""

from _regression import PHONES, YEARS, quantile_regression


def solve():
    results = {}
    data = {"phones": (YEARS, PHONES), "tiny": ([1, 2, 3, 4, 5], [3.0, 6.5, 5.5, 8.5, 9.8])}
    for name, (x, y) in data.items():
        (fit,) = quantile_regression(x, y, [0.5])
        # With tau = 0.5 the objective is half of the sum of absolute deviations.
        results[name] = {"objective": 2 * fit["objective"], "betas": fit["betas"]}
    return results


if __name__ == "__main__":
    print(solve())
