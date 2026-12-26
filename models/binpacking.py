"""Bin packing with bins of different capacity (binpacking.ipynb)."""

import gamspy as gp
import numpy as np


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=[f"item{n}" for n in range(1, 5)])
    j = gp.Set(m, "j", records=[f"bin{n}" for n in range(1, 4)])
    size = gp.Parameter(m, "size", i, records=np.array([2, 3, 3, 2]))
    capacity = gp.Parameter(m, "capacity", j, records=np.array([5, 6, 7]))
    x = gp.Variable(m, "x", "binary", [i, j], description="1 if the item is in the bin")
    y = gp.Variable(m, "y", "binary", j, description="1 if the bin is used")

    pack = gp.Equation(m, "pack", domain=i)
    pack[i] = gp.Sum(j, x[i, j]) == 1
    fit = gp.Equation(m, "fit", domain=j)
    fit[j] = gp.Sum(i, size[i] * x[i, j]) <= capacity[j] * y[j]
    model = gp.Model(m, "bins", equations=[pack, fit], problem="MIP", sense="min", objective=gp.Sum(j, y[j]))
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {"objective": model.objective_value, "x": x.toDense().tolist()}


if __name__ == "__main__":
    print(solve())
