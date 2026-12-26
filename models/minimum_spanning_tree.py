"""Minimum spanning tree with a flow formulation (minimum-spanning-tree.ipynb).

The notebook uses the graph algorithm of OperationsResearchModels.jl. Here node 1 sends one unit
of flow to each of the other nodes, and only chosen edges can carry flow.
"""

import gamspy as gp

EDGES = [(1, 2, 4), (1, 3, 5), (1, 4, 7), (1, 5, 1), (2, 3, 6), (2, 4, 11), (2, 5, 9), (3, 4, 12), (3, 5, 13)]


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=range(1, 6), description="nodes")
    j = gp.Alias(m, "j", i)
    edge = gp.Set(m, "edge", [i, j], records=[e[:2] for e in EDGES])
    length = gp.Parameter(m, "length", [i, j], records=EDGES)
    arc = gp.Set(m, "arc", [i, j], description="both directions of the edges")
    arc[i, j] = edge[i, j] | edge[j, i]
    others = len(i) - 1

    use = gp.Variable(m, "use", "binary", [i, j])
    flow = gp.Variable(m, "flow", "positive", [i, j])
    count = gp.Equation(m, "count")
    count[...] = gp.Sum(edge[i, j], use[i, j]) == others
    capacity = gp.Equation(m, "capacity", domain=[i, j])
    capacity[edge[i, j]] = flow[i, j] + flow[j, i] <= others * use[i, j]
    balance = gp.Equation(m, "balance", domain=i)
    balance[i].where[~i.first] = gp.Sum(arc[j, i], flow[j, i]) - gp.Sum(arc[i, j], flow[i, j]) == 1
    model = gp.Model(
        m,
        "tree",
        equations=[count, capacity, balance],
        problem="MIP",
        sense="min",
        objective=gp.Sum(edge[i, j], length[i, j] * use[i, j]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {
        "objective": model.objective_value,
        "edges": sorted([int(a), int(b)] for a, b, level in use.toList() if level > 0.5),
    }


if __name__ == "__main__":
    print(solve())
