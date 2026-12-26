"""Cutting stock with three given patterns (cutting-stock.ipynb)."""

import gamspy as gp
import numpy as np


def solve():
    m = gp.Container()
    p = gp.Set(m, "p", records=["3-3-3", "3-3-4", "4-4"], description="patterns")
    o = gp.Set(m, "o", records=["3m", "4m"], description="ordered lengths")
    pieces = gp.Parameter(m, "pieces", [o, p], records=np.array([[3, 2, 0], [0, 1, 2]]))
    order = gp.Parameter(m, "order", o, records=np.array([20, 15]))
    x = gp.Variable(m, "x", "integer", p, description="number of cables cut with a pattern")
    fill = gp.Equation(m, "fill", domain=o)
    fill[o] = gp.Sum(p, pieces[o, p] * x[p]) >= order[o]
    model = gp.Model(m, "cut", equations=[fill], problem="MIP", sense="min", objective=gp.Sum(p, x[p]))
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {"objective": model.objective_value, "x": x.toDense().tolist()}


if __name__ == "__main__":
    print(solve())
