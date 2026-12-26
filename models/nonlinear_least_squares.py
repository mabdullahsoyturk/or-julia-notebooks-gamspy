"""Least squares fit of a logistic curve (nonlinear-least-squares.ipynb).

The model y = S / (V + exp(-B x)) is fitted to five points. The solution is a local optimum, as in the notebook.
"""

import gamspy as gp
import numpy as np


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=range(1, 6), description="observations")
    y = gp.Parameter(m, "y", i, records=np.array([2, 8, 26, 67, 100]))
    s = gp.Variable(m, "s")
    v = gp.Variable(m, "v", "positive")  # keeps the denominator away from zero
    b = gp.Variable(m, "b")
    s.l, v.l, b.l = 1, 1, 1
    residual = gp.Variable(m, "residual", domain=i)
    fit = gp.Equation(m, "fit", domain=i)
    fit[i] = residual[i] == s / (v + gp.math.exp(-b * i.val)) - y[i]
    model = gp.Model(
        m,
        "least_squares",
        equations=[fit],
        problem="NLP",
        sense="min",
        objective=gp.Sum(i, gp.math.sqr(residual[i])),
    )
    model.solve(solver="CONOPT")
    assert model.status in (gp.ModelStatus.OptimalLocal, gp.ModelStatus.OptimalGlobal)
    return {
        "objective": model.objective_value,
        "parameters": [float(p.toValue()) for p in (s, v, b)],
        "residuals": [level for _, level in residual.toList()],
    }


if __name__ == "__main__":
    print(solve())
