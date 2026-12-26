"""Transportation from three sources to four destinations (transportation-short.ipynb)."""

from _transport import transportation


def solve():
    costs = [[10, 13, 15, 14], [16, 11, 12, 19], [18, 20, 17, 21]]
    return transportation(costs, supply=[60, 150, 40], demand=[30, 100, 70, 50])


if __name__ == "__main__":
    print(solve())
