"""The two LPs of the simplex demonstration (simplex-iterations.ipynb).

The notebook prints the tableaus of OperationsResearchModels.jl; only the models and their solutions are translated.
"""

from _lp import linear_program


def solve():
    return {
        "maximize": linear_program("max", [2, 3], [[1, 2], [2, 1]], ["<=", "<="], [100, 150]),
        "minimize": linear_program("min", [100, 150], [[1, 2], [2, 1]], [">=", ">="], [2, 3]),
    }


if __name__ == "__main__":
    print(solve())
