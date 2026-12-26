"""Quantile regression as a linear program; tau = 0.5 gives least absolute deviations."""

import gamspy as gp
import numpy as np

# Belgian phone calls 1950-1973, a standard data set with outliers
PHONES = [4.4, 4.7, 4.7, 5.9, 6.6, 7.3, 8.1, 8.8, 10.6, 12.0, 13.5, 14.9, 16.1, 21.2, 119.0, 124.0,
          142.0, 159.0, 182.0, 212.0, 43.0, 24.0, 27.0, 29.0]  # fmt: skip
YEARS = list(range(50, 74))


def quantile_regression(x, y, taus):
    m = gp.Container()
    i = gp.Set(m, "i", records=[f"o{n}" for n in range(len(x))], description="observations")
    xs = gp.Parameter(m, "xs", i, records=np.array(x, dtype=float))
    ys = gp.Parameter(m, "ys", i, records=np.array(y, dtype=float))
    tau = gp.Parameter(m, "tau")
    beta0 = gp.Variable(m, "beta0")
    beta1 = gp.Variable(m, "beta1")
    above = gp.Variable(m, "above", "positive", i, description="residual of an observation above the line")
    below = gp.Variable(m, "below", "positive", i)
    fit = gp.Equation(m, "fit", domain=i)
    fit[i] = beta0 + beta1 * xs[i] + above[i] - below[i] == ys[i]
    model = gp.Model(
        m,
        "regression",
        equations=[fit],
        problem="LP",
        sense="min",
        objective=gp.Sum(i, tau * above[i] + (1 - tau) * below[i]),
    )
    results = []
    for value in taus:
        tau[...] = value
        model.solve()
        assert model.status == gp.ModelStatus.OptimalGlobal
        results.append({"objective": model.objective_value, "betas": [float(beta0.toValue()), float(beta1.toValue())]})
    return results
