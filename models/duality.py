"""An LP and its dual (duality.ipynb).

The marginals of the primal are the solution of the dual, up to alternative optima.
"""

from _lp import linear_program


def solve():
    primal = linear_program("max", [3, 4], [[2, 4], [3, 2]], ["<=", "<="], [16, 24])
    dual = linear_program("min", [16, 24], [[2, 3], [4, 2]], [">=", ">="], [3, 4])
    return {"primal": primal, "dual": dual}


if __name__ == "__main__":
    print(solve())
