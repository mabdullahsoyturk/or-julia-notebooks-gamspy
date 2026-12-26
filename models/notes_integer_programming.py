"""Seven integer programs of the lecture note (notes/or/integer-programming/integerprogramming.tex).

They have the same structure as models of the notebooks and use the functions of these files with other data. The
related items 3 and 4 of the knapsack are one item in the second knapsack.
"""

from _knapsack import knapsack
from _network import shortest_path
from assignment import assign
from fixed_charge_problem import packages
from set_covering import cover
from switching_constraints import switch

STREETS = [[1, 2, 3], [4, 5], [6, 7, 8], [9, 10], [1, 4, 6, 9], [2, 5, 7], [3, 8, 10]]
ARCS = [
    (1, 2, 3), (1, 3, 2), (1, 4, 3), (2, 5, 5), (3, 5, 2), (3, 7, 4), (3, 6, 3), (4, 6, 6), (5, 7, 7), (6, 7, 6),
]  # fmt: skip


def solve():
    projects = [[50, 60, 40, 30, 20], [20, 30, 10, 40, 50], [30, 20, 50, 30, 40]]
    return {
        "knapsack": knapsack([3, 4, 5, 6, 10, 8], [2, 3, 4, 5, 9, 7], 15),
        "knapsack_related_items": knapsack([3, 4, 11, 10, 8], [2, 3, 9, 9, 7], 15)["objective"],
        "projects": knapsack([200, 250, 150, 180, 160], projects, [150, 100, 120]),
        "assignment": assign([[9, 2, 7, 8], [6, 4, 3, 7], [5, 8, 1, 8], [7, 6, 9, 4]]),
        "packages": packages({"A": 20, "B": 30, "C": 25, "D": 19}, {"A": 1, "B": 0.8, "C": 0.9, "D": 1.2}, 250),
        "lamps": cover(STREETS, 10, [2])[2],
        "shortest_path": shortest_path(ARCS, 1, 7),
        "switching": switch([30, 40], [7, 8, 5600], [2, 3, 2000], [4, 2, 2400], big_m=1e6),
    }


if __name__ == "__main__":
    print(solve())
