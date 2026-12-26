"""Transshipment with more supply than demand, balanced by a dummy customer (transshipment-winston.ipynb)."""

from _transport import transportation


def solve():
    costs = [[8, 13, 25, 25, 0], [15, 12, 26, 25, 0], [0, 6, 16, 17, 0], [6, 0, 14, 16, 0]]
    return transportation(costs, supply=[150, 200, 350, 350], demand=[350, 350, 130, 130, 90])


if __name__ == "__main__":
    print(solve())
