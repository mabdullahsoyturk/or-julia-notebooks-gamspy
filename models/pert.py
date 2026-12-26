"""PERT: critical path with uncertain durations (pert.ipynb).

The expected durations (a + 4 m + b) / 6 define the critical path, and the variances ((b - a) / 6)^2 on this path
add up to the variance of the project duration. A and B have the same expected duration, so there are two critical
paths; a second objective takes the one with the larger variance, which is also the path in the notebook.
"""

import math

import gamspy as gp

ACTIVITIES = {  # optimistic, most likely, pessimistic, predecessors
    "A": (1, 3, 4, ""), "B": (2, 3, 3, ""), "C": (4, 5, 5, "AB"), "D": (3, 3, 5, "B"), "E": (2, 2, 3, "CD"),
    "F": (4, 4, 4, "BC"), "G": (2, 4, 6, "AD"), "H": (1, 5, 6, "BCD"), "I": (2, 4, 5, "FGH"), "J": (5, 5, 6, "ABDH"),
    "K": (1, 2, 4, "AGI"),
}  # fmt: skip


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=list(ACTIVITIES), description="activities")
    j = gp.Alias(m, "j", i)
    pairs = [(before, a) for a, (*_, predecessors) in ACTIVITIES.items() for before in predecessors]
    arc = gp.Set(m, "arc", [i, j], records=pairs)
    mean = gp.Parameter(m, "mean", i, records=[(n, (a + 4 * k + b) / 6) for n, (a, k, b, _) in ACTIVITIES.items()])
    variance = gp.Parameter(
        m, "variance", i, records=[(n, ((b - a) / 6) ** 2) for n, (a, _, b, _) in ACTIVITIES.items()]
    )

    # One unit of flow along the longest path through the network.
    x = gp.Variable(m, "x", "binary", [i, j], description="1 if j follows i on the path")
    start = gp.Variable(m, "start", "binary", i)
    end = gp.Variable(m, "end", "binary", i)
    on_path = gp.Sum(arc[j, i], x[j, i]) + start[i]
    one_start = gp.Equation(m, "one_start")
    one_start[...] = gp.Sum(i, start[i]) == 1
    flow = gp.Equation(m, "flow", domain=i)
    flow[i] = on_path == gp.Sum(arc[i, j], x[i, j]) + end[i]
    length = gp.Sum(i, mean[i] * on_path)
    spread = gp.Sum(i, variance[i] * on_path)

    def maximize(name, equations, objective):
        model = gp.Model(m, name, equations=equations, problem="MIP", sense="max", objective=objective)
        model.solve(options=gp.Options(relative_optimality_gap=0))
        assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
        return model.objective_value

    duration = maximize("longest_path", [one_start, flow], length)
    critical = gp.Equation(m, "critical")
    critical[...] = length >= duration - 1e-6
    deviation = math.sqrt(maximize("largest_variance", [one_start, flow, critical], spread))
    visited = {node for a, b, level in x.toList() if level > 0.5 for node in (a, b)}
    return {
        "mean": duration,
        "path": sorted(visited),
        "stddev": deviation,
        "interval": [duration - 1.96 * deviation, duration + 1.96 * deviation],
    }


if __name__ == "__main__":
    print(solve())
