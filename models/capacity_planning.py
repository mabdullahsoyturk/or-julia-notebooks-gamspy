"""Product mix with given and with purchased capacities (capacity-planning.ipynb).

Four LPs: fixed capacities, a total capacity that is divided between two resources, and a money
budget for two and for three resources.
"""

import gamspy as gp
import numpy as np


def purchased(profit, usage, price, budget):
    """Capacities are variables that share a budget."""
    m = gp.Container()
    j = gp.Set(m, "j", records=[f"p{n + 1}" for n in range(len(profit))], description="products")
    i = gp.Set(m, "i", records=[f"r{n + 1}" for n in range(len(price))], description="resources")
    c = gp.Parameter(m, "c", j, records=np.array(profit))
    a = gp.Parameter(m, "a", [i, j], records=np.array(usage))
    p = gp.Parameter(m, "p", i, records=np.array(price), description="price per unit of capacity")
    x = gp.Variable(m, "x", "positive", j)
    capacity = gp.Variable(m, "capacity", "positive", i)

    use = gp.Equation(m, "use", domain=i)
    use[i] = gp.Sum(j, a[i, j] * x[j]) <= capacity[i]
    spend = gp.Equation(m, "spend")
    spend[...] = gp.Sum(i, p[i] * capacity[i]) <= budget
    model = gp.Model(m, "plan", equations=[use, spend], problem="LP", sense="max", objective=gp.Sum(j, c[j] * x[j]))
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {
        "objective": model.objective_value,
        "x": x.toDense().tolist(),
        "capacity": capacity.toDense().tolist(),
    }


def fixed():
    m = gp.Container()
    j = gp.Set(m, "j", records=["x", "y"], description="products")
    i = gp.Set(m, "i", records=["r1", "r2"], description="resources")
    c = gp.Parameter(m, "c", j, records=np.array([3, 4]))
    a = gp.Parameter(m, "a", [i, j], records=np.array([[1, 2], [2, 1]]))
    x = gp.Variable(m, "amount", "positive", j)
    use = gp.Equation(m, "use", domain=i)
    use[i] = gp.Sum(j, a[i, j] * x[j]) <= 300
    model = gp.Model(m, "mix", equations=[use], problem="LP", sense="max", objective=gp.Sum(j, c[j] * x[j]))
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "x": x.toDense().tolist()}


def solve():
    return {
        "fixed": fixed(),
        # The notebook uses an equation for the total capacity; the optimum uses all of it either way.
        "total_capacity": purchased([3, 4], [[1, 2], [2, 1]], [1, 1], 600),
        "budget_two_resources": purchased([10, 13], [[3, 5], [7, 4]], [5, 18], 1000),
        "budget_three_resources": purchased([10, 13], [[3, 5], [7, 4], [3, 11]], [5, 18, 2], 1000),
    }


if __name__ == "__main__":
    print(solve())
