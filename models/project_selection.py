"""Selection of projects under yearly budgets (project-selection.ipynb)."""

from _knapsack import knapsack


def solve():
    three_years = knapsack(
        [50, 75, 80, 90, 100],
        [[10, 15, 20, 22, 20], [12, 17, 22, 25, 25], [15, 19, 23, 25, 30]],
        [40, 50, 60],
    )
    two_years = knapsack(
        [50, 55, 60, 70, 75, 70],
        [[10, 12, 14, 17, 15, 12], [11, 10, 13, 16, 19, 20]],
        [50, 55],
    )
    return {"three_years": three_years, "two_years": two_years}


if __name__ == "__main__":
    print(solve())
