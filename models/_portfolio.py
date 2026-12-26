"""Minimum variance portfolio with a lower bound on the expected return."""

import gamspy as gp
import numpy as np


def minimum_variance(mean, covariance, required_return):
    m = gp.Container()
    i = gp.Set(m, "i", records=[f"asset{n + 1}" for n in range(len(mean))])
    j = gp.Alias(m, "j", i)
    mu = gp.Parameter(m, "mu", i, records=np.array(mean))
    sigma = gp.Parameter(m, "sigma", [i, j], records=np.array(covariance))
    w = gp.Variable(m, "w", "positive", i, description="portfolio weights")
    w.up[i] = 1
    budget = gp.Equation(m, "budget")
    budget[...] = gp.Sum(i, w[i]) == 1
    earn = gp.Equation(m, "earn")
    earn[...] = gp.Sum(i, mu[i] * w[i]) >= required_return
    model = gp.Model(
        m,
        "variance",
        equations=[budget, earn],
        problem="QCP",
        sense="min",
        objective=gp.Sum((i, j), w[i] * sigma[i, j] * w[j]),
    )
    model.solve(solver="CONOPT")
    assert model.status in (gp.ModelStatus.OptimalLocal, gp.ModelStatus.OptimalGlobal)
    weights = w.toDense()
    return {
        "objective": model.objective_value,
        "weights": weights.tolist(),
        "expected_return": float(np.dot(weights, mean)),
    }
