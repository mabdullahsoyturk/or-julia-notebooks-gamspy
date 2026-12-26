"""Product mix in which 500 hours are divided between labour and machines (optimal system design.ipynb)."""

import gamspy as gp
import numpy as np


def solve():
    m = gp.Container()
    j = gp.Set(m, "j", records=["product1", "product2"])
    i = gp.Set(m, "i", records=["labour", "machine"])
    hours = gp.Parameter(m, "hours", [i, j], records=np.array([[2, 3], [4, 2]]))
    x = gp.Variable(m, "x", "positive", j)
    capacity = gp.Variable(m, "capacity", "positive", i)
    use = gp.Equation(m, "use", domain=i)
    use[i] = gp.Sum(j, hours[i, j] * x[j]) <= capacity[i]
    total = gp.Equation(m, "total")
    total[...] = gp.Sum(i, capacity[i]) <= 500
    model = gp.Model(m, "design", equations=[use, total], problem="LP", sense="max", objective=gp.Sum(j, 3 * x[j]))
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {
        "objective": model.objective_value,
        "x": x.toDense().tolist(),
        "capacity": capacity.toDense().tolist(),
    }


if __name__ == "__main__":
    print(solve())
