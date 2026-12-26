"""Two depots for six locations, p-median model (p-median.ipynb)."""

import gamspy as gp
import numpy as np

COORDINATES = np.array([[1, 5], [2, 4], [4, 3], [2, 1], [7, 8], [8, 7]])


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=range(1, 7), description="locations")
    j = gp.Alias(m, "j", i)
    axis = gp.Set(m, "axis", records=["horizontal", "vertical"])
    pos = gp.Parameter(m, "pos", [i, axis], records=COORDINATES)
    d = gp.Parameter(m, "d", [i, j], description="Euclidean distance")
    d[i, j] = gp.math.sqrt(gp.Sum(axis, gp.math.sqr(pos[i, axis] - pos[j, axis])))

    z = gp.Variable(m, "z", "binary", [i, j], description="1 if location i is served by the depot in j")
    y = gp.Variable(m, "y", "binary", j, description="1 if j has a depot")
    depots = gp.Equation(m, "depots")
    depots[...] = gp.Sum(j, y[j]) == 2
    open_first = gp.Equation(m, "open_first", domain=[i, j])
    open_first[i, j] = z[i, j] <= y[j]
    serve = gp.Equation(m, "serve", domain=i)
    serve[i] = gp.Sum(j, z[i, j]) == 1
    model = gp.Model(
        m,
        "median",
        equations=[depots, open_first, serve],
        problem="MIP",
        sense="min",
        objective=gp.Sum((i, j), d[i, j] * z[i, j]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {"objective": model.objective_value, "depots": [int(site) for site, level in y.toList() if level > 0.5]}


if __name__ == "__main__":
    print(solve())
