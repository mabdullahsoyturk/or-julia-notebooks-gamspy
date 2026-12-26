"""Shortest path on seven nodes (shortestpath.ipynb)."""

from _network import shortest_path

ARCS = [(1, 2, 3), (1, 3, 2), (1, 4, 4), (2, 5, 3), (3, 5, 1), (3, 6, 1), (4, 6, 2), (5, 7, 6), (6, 7, 5)]


def solve():
    return shortest_path(ARCS, 1, 7)


if __name__ == "__main__":
    print(solve())
