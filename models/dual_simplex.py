"""The two LPs of the dual simplex examples (dual-simplex.ipynb).

The notebook works through the tableaus by hand; here GAMSPy calls the dual simplex method of CPLEX by default.
"""

from _lp import linear_program


def solve():
    return {
        "example_1": linear_program("min", [100, 120], [[3, 2], [2, 4]], [">=", ">="], [36, 24]),
        "example_2": linear_program("min", [3, 2], [[3, 1], [4, 3], [1, 1]], [">=", ">=", "<="], [3, 6, 3]),
    }


if __name__ == "__main__":
    print(solve())
