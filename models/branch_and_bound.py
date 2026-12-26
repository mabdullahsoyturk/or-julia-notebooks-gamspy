"""Branch and bound on LP relaxations for five small integer programs (branch-and-bound.ipynb).

The notebook adds the branching bounds by hand. Here a loop branches on the first
fractional variable and prunes with the best integer solution. Every node is an LP
solved by GAMSPy, and the result is compared with a direct MIP solve.
"""

import math

import numpy as np
from _lp import linear_program

EXAMPLES = {  # cost, matrix, right-hand side, upper bound; all constraints are <=
    "example_1": ([3, 4], [[2, 4], [6, 3]], [470, 360], np.inf),
    "example_2": ([5, 4], [[1, 1], [10, 6]], [5, 45], np.inf),
    "example_3_knapsack": ([5, 7, 11, 8], [[10, 12, 13, 14]], [30], 1),
    "example_4": ([5, 4], [[1, 1], [10, 6]], [5, 45], np.inf),
    "example_5": ([2, 3], [[1, 2], [2, 1]], [150, 100], np.inf),
}


def branch_and_bound(cost, matrix, rhs, upper):
    n = len(cost)
    best = {"objective": -math.inf, "x": None}
    relaxed = None
    nodes = [(np.zeros(n), np.full(n, float(upper)))]
    while nodes:
        lo, up = nodes.pop()
        node = linear_program("max", cost, matrix, ["<="] * len(rhs), rhs, lower=lo, upper=up)
        if relaxed is None:
            relaxed = node["objective"]
        if node is None or node["objective"] <= best["objective"] + 1e-9:
            continue
        fractional = [k for k, x in enumerate(node["x"]) if abs(x - round(x)) > 1e-6]
        if not fractional:
            best = {"objective": node["objective"], "x": [float(round(x)) for x in node["x"]]}
            continue
        k = fractional[0]
        down_up, up_lo = up.copy(), lo.copy()
        down_up[k] = math.floor(node["x"][k])
        up_lo[k] = math.ceil(node["x"][k])
        nodes += [(lo, down_up), (up_lo, up)]
    return {"relaxed": relaxed, **best}


def solve():
    results = {}
    for name, (cost, matrix, rhs, upper) in EXAMPLES.items():
        results[name] = branch_and_bound(cost, matrix, rhs, upper)
        direct = linear_program("max", cost, matrix, ["<="] * len(rhs), rhs, integer=True, upper=min(upper, 1000))
        assert abs(direct["objective"] - results[name]["objective"]) < 1e-6
    return results


if __name__ == "__main__":
    print(solve())
