"""Changes of the right-hand side and of the objective, and the dual of an LP (sensitivity.ipynb)."""

from _lp import linear_program

USAGE = [[2, 4], [6, 3]]


def primal(cost=(3, 4), rhs=(24, 36)):
    return linear_program("max", cost, USAGE, ["<=", "<="], rhs)


def solve():
    return {
        "base": primal(),
        "rhs_15_percent": primal(rhs=(27.599, 41.4)),  # 27.6 is typed as 27.599 in the notebook
        "rhs_50_percent": primal(rhs=(36, 54)),
        "rhs_100_percent": primal(rhs=(48, 72)),
        "cost_y_5": primal(cost=(3, 5)),
        "cost_x_6": primal(cost=(6, 4)),
        "dual": linear_program("min", [24, 36], [[2, 6], [4, 3]], [">=", ">="], [3, 4]),
    }


if __name__ == "__main__":
    print(solve())
