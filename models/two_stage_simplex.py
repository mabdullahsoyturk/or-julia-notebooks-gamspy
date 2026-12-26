"""Diet problem in the two phases of the simplex method (two-stage-simplex.ipynb).

Phase one minimizes the sum of the artificial variables R. Its optimum zero shows that the LP is feasible, and phase two
then minimizes the price.
"""

import gamspy as gp
import numpy as np


def solve():
    m = gp.Container()
    j = gp.Set(m, "j", records=["medicine1", "medicine2"])
    i = gp.Set(m, "i", records=["vitamin_a", "vitamin_b"])
    price = gp.Parameter(m, "price", j, records=np.array([10, 12]))
    content = gp.Parameter(m, "content", [i, j], records=np.array([[3, 4], [5, 3]]))
    need = gp.Parameter(m, "need", i, records=np.array([120, 150]))
    x = gp.Variable(m, "x", "positive", j)
    surplus = gp.Variable(m, "surplus", "positive", i)
    artificial = gp.Variable(m, "artificial", "positive", i)
    cover = gp.Equation(m, "cover", domain=i)
    cover[i] = gp.Sum(j, content[i, j] * x[j]) - surplus[i] + artificial[i] == need[i]

    phase_one = gp.Model(
        m, "phase_one", equations=[cover], problem="LP", sense="min", objective=gp.Sum(i, artificial[i])
    )
    phase_one.solve()
    assert phase_one.status == gp.ModelStatus.OptimalGlobal
    artificial.fx[i] = 0
    phase_two = gp.Model(
        m, "phase_two", equations=[cover], problem="LP", sense="min", objective=gp.Sum(j, price[j] * x[j])
    )
    phase_two.solve()
    assert phase_two.status == gp.ModelStatus.OptimalGlobal
    return {
        "phase_one": phase_one.objective_value,
        "objective": phase_two.objective_value,
        "x": x.toDense().tolist(),
    }


if __name__ == "__main__":
    print(solve())
