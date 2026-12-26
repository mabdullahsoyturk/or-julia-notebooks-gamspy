"""Choice of phone packages with fixed and variable cost (fixed-charge-problem.ipynb).

The big-M of 10000 is that of the notebook; 200, the number of minutes, would be enough.
"""

import gamspy as gp


def packages(fixed_cost, minute_cost, total_minutes):
    m = gp.Container()
    i = gp.Set(m, "i", records=list(fixed_cost), description="packages")
    fixed = gp.Parameter(m, "fixed", i, records=list(fixed_cost.items()))
    per_minute = gp.Parameter(m, "per_minute", i, records=list(minute_cost.items()))
    x = gp.Variable(m, "x", "positive", i, description="minutes")
    y = gp.Variable(m, "y", "binary", i, description="1 if the package is bought")
    minutes = gp.Equation(m, "minutes")
    minutes[...] = gp.Sum(i, x[i]) == total_minutes
    link = gp.Equation(m, "link", domain=i)
    link[i] = x[i] <= 10000 * y[i]
    model = gp.Model(
        m,
        "packages",
        equations=[minutes, link],
        problem="MIP",
        sense="min",
        objective=gp.Sum(i, per_minute[i] * x[i] + fixed[i] * y[i]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {"objective": model.objective_value, "x": x.toDense().tolist(), "y": y.toDense().tolist()}


def solve():
    return packages({"A": 16, "B": 25, "C": 18}, {"A": 0.25, "B": 0.21, "C": 0.22}, 200)


if __name__ == "__main__":
    print(solve())
