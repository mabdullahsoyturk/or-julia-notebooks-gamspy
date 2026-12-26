"""Cheapest mix of two medicines that covers the vitamin requirements (diet.ipynb)."""

import gamspy as gp
import numpy as np


def solve():
    m = gp.Container()
    j = gp.Set(m, "j", records=["medicine1", "medicine2"])
    i = gp.Set(m, "i", records=["vitamin_a", "vitamin_d"])
    price = gp.Parameter(m, "price", j, records=np.array([10, 12]))
    content = gp.Parameter(m, "content", [i, j], records=np.array([[3, 6], [4, 2]]))
    need = gp.Parameter(m, "need", i, records=np.array([240, 200]))
    x = gp.Variable(m, "x", "positive", j)
    cover = gp.Equation(m, "cover", domain=i)
    cover[i] = gp.Sum(j, content[i, j] * x[j]) >= need[i]
    model = gp.Model(m, "mix", equations=[cover], problem="LP", sense="min", objective=gp.Sum(j, price[j] * x[j]))
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "x": x.toDense().tolist()}


if __name__ == "__main__":
    print(solve())
