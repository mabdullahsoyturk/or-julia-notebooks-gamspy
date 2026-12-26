"""Maximum flow over two separate routes (maximum-flow-2.ipynb).

The notebook has no balance for node 3, so nothing links x13 and x34 there. The missing row
x13 = x34 is part of this flow model; the optimum is the same.
"""

from _network import maximum_flow

ARCS = [(1, 2, 10), (1, 3, 15), (3, 4, 20), (2, 5, 25), (5, 6, 12), (4, 6, 13)]  # tail, head, capacity


def solve():
    return maximum_flow(ARCS, 1, 6)


if __name__ == "__main__":
    print(solve())
