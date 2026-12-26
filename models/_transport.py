"""Balanced transportation problem, shared by the transportation and transshipment notebooks."""

import gamspy as gp
import numpy as np


def transportation(costs, supply, demand):
    assert sum(supply) == sum(demand)
    m = gp.Container()
    i = gp.Set(m, "i", records=[f"s{n + 1}" for n in range(len(supply))], description="sources")
    j = gp.Set(m, "j", records=[f"d{n + 1}" for n in range(len(demand))], description="destinations")
    c = gp.Parameter(m, "c", [i, j], records=np.array(costs))
    s = gp.Parameter(m, "s", i, records=np.array(supply))
    d = gp.Parameter(m, "d", j, records=np.array(demand))
    x = gp.Variable(m, "x", "positive", [i, j])

    ship_all = gp.Equation(m, "ship_all", domain=i)
    ship_all[i] = gp.Sum(j, x[i, j]) == s[i]
    meet_demand = gp.Equation(m, "meet_demand", domain=j)
    meet_demand[j] = gp.Sum(i, x[i, j]) == d[j]
    model = gp.Model(
        m,
        "transport",
        equations=[ship_all, meet_demand],
        problem="LP",
        sense="min",
        objective=gp.Sum((i, j), c[i, j] * x[i, j]),
    )
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "shipments": x.toDense().tolist()}
