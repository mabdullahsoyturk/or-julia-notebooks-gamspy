"""Product mix with the goals of high revenue and low labour cost (multiobjective-lp.ipynb).

The notebook enumerates the corner points and combines both goals to a total profit.
"""

from _lp import linear_program

LABOUR, MACHINE = [3, 2], [2, 4]
REVENUE = [5, 6]


def solve():
    results = {}
    goals = {"revenue": REVENUE, "total_profit": [r - w for r, w in zip(REVENUE, LABOUR)]}
    for name, coefficients in goals.items():
        lp = linear_program("max", coefficients, [LABOUR, MACHINE], ["<=", "<="], [120, 240])
        results[name] = {"objective": lp["objective"], "x": lp["x"]}
    return results


if __name__ == "__main__":
    print(solve())
