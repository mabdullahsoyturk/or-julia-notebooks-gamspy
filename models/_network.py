"""Shortest path and maximum flow on a directed graph."""

import gamspy as gp


def graph(arcs):
    """Container with the nodes, the arcs and the arc data."""
    m = gp.Container()
    nodes = sorted({node for tail, head, _ in arcs for node in (tail, head)})
    i = gp.Set(m, "i", records=[f"n{node}" for node in nodes], description="nodes")
    j = gp.Alias(m, "j", i)
    data = [(f"n{tail}", f"n{head}", value) for tail, head, value in arcs]
    arc = gp.Set(m, "arc", [i, j], records=[row[:2] for row in data])
    value = gp.Parameter(m, "value", [i, j], records=data)
    return m, i, j, arc, value


def shortest_path(arcs, source, sink):
    m, i, j, arc, length = graph(arcs)
    x = gp.Variable(m, "x", "binary", [i, j], description="1 if the arc is on the path")
    balance = gp.Parameter(m, "balance", i, records=[(f"n{source}", 1), (f"n{sink}", -1)])
    flow = gp.Equation(m, "flow", domain=i)
    flow[i] = gp.Sum(arc[i, j], x[i, j]) - gp.Sum(arc[j, i], x[j, i]) == balance[i]
    model = gp.Model(
        m, "path", equations=[flow], problem="MIP", sense="min", objective=gp.Sum(arc[i, j], length[i, j] * x[i, j])
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    successor = {tail: head for tail, head, level in x.toList() if level > 0.5}
    path = [f"n{source}"]
    while path[-1] != f"n{sink}":
        path.append(successor[path[-1]])
    return {"objective": model.objective_value, "path": [int(node[1:]) for node in path]}


def maximum_flow(arcs, source, sink):
    m, i, j, arc, capacity = graph(arcs)
    x = gp.Variable(m, "x", "positive", [i, j], description="flow on the arc")
    x.up[arc[i, j]] = capacity[i, j]
    f = gp.Variable(m, "f", description="flow from source to sink")
    balance = gp.Parameter(m, "balance", i, records=[(f"n{source}", 1), (f"n{sink}", -1)])
    flow = gp.Equation(m, "flow", domain=i)
    flow[i] = gp.Sum(arc[i, j], x[i, j]) - gp.Sum(arc[j, i], x[j, i]) == balance[i] * f
    model = gp.Model(m, "max_flow", equations=[flow], problem="LP", sense="max", objective=f)
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "flow": {f"{a[1:]}-{b[1:]}": v for a, b, v in x.toList()}}
