"""Traveling salesman problem on six points, MTZ formulation (traveling-salesman.ipynb).

The notebook runs a genetic algorithm with a cost function that differs from the tour length: `mycost +=
mycost + ...` doubles the open path, and the closing distance always starts at the last point of the list instead
of the last point of the tour. This model minimizes the length of the closed tour.
"""

import gamspy as gp
import numpy as np

POINTS = np.array([[0, 0], [2, 1], [3, 2], [4, 2], [5, 5], [1, 2]])


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=range(1, 7), description="points")
    j = gp.Alias(m, "j", i)
    axis = gp.Set(m, "axis", records=["horizontal", "vertical"])
    pos = gp.Parameter(m, "pos", [i, axis], records=POINTS)
    d = gp.Parameter(m, "d", [i, j])
    d[i, j] = gp.math.sqrt(gp.Sum(axis, gp.math.sqr(pos[i, axis] - pos[j, axis])))
    different = gp.Set(m, "different", [i, j])
    different[i, j] = i.val != j.val

    x = gp.Variable(m, "x", "binary", [i, j])
    position = gp.Variable(m, "position", "positive", i, description="position in the tour after point 1")
    position.up[i] = 5
    leave = gp.Equation(m, "leave", domain=i)
    leave[i] = gp.Sum(different[i, j], x[i, j]) == 1
    enter = gp.Equation(m, "enter", domain=j)
    enter[j] = gp.Sum(different[i, j], x[i, j]) == 1
    order = gp.Equation(m, "order", domain=[i, j])
    order[different[i, j]].where[~i.first & ~j.first] = position[j] >= position[i] + 1 - 5 * (1 - x[i, j])
    model = gp.Model(
        m,
        "tour",
        equations=[leave, enter, order],
        problem="MIP",
        sense="min",
        objective=gp.Sum(different[i, j], d[i, j] * x[i, j]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    successor = {a: b for a, b, level in x.toList() if level > 0.5}
    tour = ["1"]
    while len(tour) < len(successor):
        tour.append(successor[tour[-1]])
    return {"objective": model.objective_value, "tour": [int(point) for point in tour]}


if __name__ == "__main__":
    print(solve())
