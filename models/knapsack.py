"""Three 0-1 knapsack problems (knapsack.ipynb)."""

from _knapsack import knapsack


def solve():
    return {
        "seven_items": knapsack([8, 7, 10, 6, 5, 9, 4], [10, 12, 9, 11, 9, 8, 13], 25),
        "five_items": knapsack([10, 20, 30, 40, 50], [1, 2, 3, 4, 5], 10),
        "six_items": knapsack([5, 7, 5, 10, 11, 12], [9, 4, 5, 2, 5, 9], 20),
    }


if __name__ == "__main__":
    print(solve())
