"""Transshipment over two intermediate nodes as a transportation problem (transshipment.ipynb).

The intermediate nodes A1 and A2 are sources and destinations with a buffer of the total supply.
"""

from _transport import transportation


def solve():
    costs = [[4, 3, 5, 2, 4], [3, 5, 7, 3, 8], [0, 2, 2, 9, 11], [5, 0, 7, 2, 5]]
    return transportation(costs, supply=[120, 150, 270, 270], demand=[270, 270, 70, 90, 110])


if __name__ == "__main__":
    print(solve())
