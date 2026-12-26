"""Shadow price of a capacity (shadow_price.ipynb).

GAMS marginals are the change of the objective per unit of the right-hand side, like the shadow prices of
JuMP for this maximization problem. For the dual, a minimization problem, JuMP reports the negative value.
"""

from _lp import linear_program


def solve():
    return {
        "rhs_100": linear_program("max", [3, 5], [[1, 1]], ["<="], [100]),
        "rhs_101": linear_program("max", [3, 5], [[1, 1]], ["<="], [101]),
        "dual": linear_program("min", [100], [[1]], [">="], [5]),
    }


if __name__ == "__main__":
    print(solve())
