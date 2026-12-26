"""Column generation for a product mix LP (notes/or/column_generation.pdf).

The restricted master problem starts without products. After each solve the product with the largest reduced cost
enters. One GAMSPy model is solved again and again; the set `active` holds the generated columns.
"""

import gamspy as gp
import numpy as np

USAGE = np.array([[5, 7, 6, 3, 8, 2, 9, 5], [7, 4, 8, 2, 9, 6, 7, 4], [4, 4, 3, 6, 8, 2, 5, 7]])
CAPACITY = np.array([1000, 1200, 1400])


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=["labour", "material", "machinery"], description="resources")
    j = gp.Set(m, "j", records=list("ABCDEFGI"), description="products")
    active = gp.Set(m, "active", j, description="products in the restricted master problem")
    a = gp.Parameter(m, "a", [i, j], records=USAGE)
    b = gp.Parameter(m, "b", i, records=CAPACITY)
    c = gp.Parameter(m, "c", j, records=np.array([5, 6, 8, 3, 4, 5, 7, 8]), description="unit profit")
    reduced_cost = gp.Parameter(m, "reduced_cost", j)

    x = gp.Variable(m, "x", "positive", j)
    slack = gp.Variable(m, "slack", "positive", i)
    use = gp.Equation(m, "use", domain=i)
    use[i] = gp.Sum(active[j], a[i, j] * x[j]) + slack[i] == b[i]
    master = gp.Model(m, "master", equations=[use], problem="LP", sense="max", objective=gp.Sum(active[j], c[j] * x[j]))

    objectives, entering = [], []
    while True:
        master.solve()
        assert master.status == gp.ModelStatus.OptimalGlobal
        objectives.append(master.objective_value)
        reduced_cost[j] = c[j] - gp.Sum(i, use.m[i] * a[i, j])
        prices = dict(zip(j.toList(), reduced_cost.toDense().tolist()))
        best = max(prices, key=prices.get)
        if prices[best] <= 1e-9:
            break
        entering.append(best)
        active[best] = True
    return {
        "objective": objectives[-1],
        "objectives": objectives,
        "entering": entering,
        "x": x.toDense().tolist(),
        "duals": use.toDense("marginal").tolist(),
        "reduced_costs": list(prices.values()),
    }


if __name__ == "__main__":
    print(solve())
