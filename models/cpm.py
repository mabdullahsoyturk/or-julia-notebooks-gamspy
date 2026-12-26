"""Critical path method as a longest path problem (cpm.ipynb).

The notebook calls `solve(::CpmProblem)` of OperationsResearchModels.jl. Here an LP minimizes the project duration, and
two more LPs find the earliest and the latest start times for it. Activities for which both are equal are critical.
"""

from _project import critical_path

ACTIVITIES = {  # duration and predecessors
    "A": (5, ""), "B": (3, ""), "C": (7, "A"), "D": (8, "BC"), "E": (2, "CD"), "F": (8, "D"), "G": (4, "CD"),
    "H": (10, "EF"),
}  # fmt: skip


def solve():
    return critical_path(ACTIVITIES)


if __name__ == "__main__":
    print(solve())
