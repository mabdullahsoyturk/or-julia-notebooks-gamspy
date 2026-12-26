"""Equipment replacement as a shortest path problem (shortest-path-winston.ipynb).

The example is taken by the notebook from W. L. Winston, Operations Research: Applications and Algorithms.
"""

from _network import shortest_path

COST = {1: 7, 2: 12, 3: 21, 4: 31, 5: 44}  # cost of an arc by the number of periods it covers


def solve():
    arcs = [(i, j, COST[j - i]) for i in range(1, 6) for j in range(i + 1, 7)]
    return shortest_path(arcs, 1, 6)


if __name__ == "__main__":
    print(solve())
