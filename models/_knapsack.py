"""0-1 knapsack with one or more capacity rows."""

import gamspy as gp
import numpy as np


def knapsack(values, weights, capacities):
    weights = np.atleast_2d(np.array(weights, dtype=float))
    m = gp.Container()
    j = gp.Set(m, "j", records=[f"item{n + 1}" for n in range(len(values))])
    i = gp.Set(m, "i", records=[f"row{n + 1}" for n in range(len(weights))])
    v = gp.Parameter(m, "v", j, records=np.array(values, dtype=float))
    w = gp.Parameter(m, "w", [i, j], records=weights)
    cap = gp.Parameter(m, "cap", i, records=np.atleast_1d(np.array(capacities, dtype=float)))
    x = gp.Variable(m, "x", "binary", j)
    limit = gp.Equation(m, "limit", domain=i)
    limit[i] = gp.Sum(j, w[i, j] * x[j]) <= cap[i]
    model = gp.Model(m, "pack", equations=[limit], problem="MIP", sense="max", objective=gp.Sum(j, v[j] * x[j]))
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {"objective": model.objective_value, "selected": [n + 1 for n, (_, x) in enumerate(x.toList()) if x > 0.5]}
