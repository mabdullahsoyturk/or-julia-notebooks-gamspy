"""Assignment of three persons to three tasks (assignment.ipynb)."""

import gamspy as gp
import numpy as np


def assign(costs):
    m = gp.Container()
    i = gp.Set(m, "i", records=[f"per{n + 1}" for n in range(len(costs))], description="persons")
    j = gp.Set(m, "j", records=[f"task{n + 1}" for n in range(len(costs[0]))], description="tasks")
    c = gp.Parameter(m, "c", [i, j], records=np.array(costs))
    x = gp.Variable(m, "x", "binary", [i, j])

    one_task = gp.Equation(m, "one_task", domain=i)
    one_task[i] = gp.Sum(j, x[i, j]) == 1
    one_person = gp.Equation(m, "one_person", domain=j)
    one_person[j] = gp.Sum(i, x[i, j]) == 1
    model = gp.Model(
        m,
        "assign",
        equations=[one_task, one_person],
        problem="MIP",
        sense="min",
        objective=gp.Sum((i, j), c[i, j] * x[i, j]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {"objective": model.objective_value, "x": x.toDense().tolist()}


def solve():
    return assign([[1, 5, 4], [3, 9, 7], [3, 6, 2]])


if __name__ == "__main__":
    print(solve())
