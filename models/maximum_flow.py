"""Maximum flow on five nodes (maximum-flow.ipynb)."""

from _network import maximum_flow

ARCS = [  # tail, head, capacity
    (1, 2, 20), (1, 3, 30), (1, 4, 10), (2, 3, 40), (2, 5, 30), (3, 4, 10), (3, 5, 20), (4, 3, 5), (4, 5, 20),
]  # fmt: skip


def solve():
    return maximum_flow(ARCS, 1, 5)


if __name__ == "__main__":
    print(solve())
