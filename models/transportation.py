"""Transportation from four suppliers to three retailers (transportation.ipynb)."""

from _transport import transportation


def solve():
    costs = [[10, 9, 15], [7, 19, 9], [11, 21, 11], [15, 8, 10]]
    return transportation(costs, supply=[100, 50, 60, 40], demand=[100, 100, 50])


if __name__ == "__main__":
    print(solve())
