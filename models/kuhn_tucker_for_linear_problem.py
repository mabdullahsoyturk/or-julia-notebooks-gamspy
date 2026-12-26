"""A linear program and its KKT conditions as complementarity problem (kuhn-tucker-for-linear-problem.ipynb).

The notebook writes complementary slackness as products and solves nonlinear equations; the
MCP states it directly and does not need separate multipliers for x, y >= 0. The multipliers of
these bounds are the values of the stationarity expressions.
"""

import gamspy as gp


def solve():
    m = gp.Container()
    x = gp.Variable(m, "x", "positive")
    y = gp.Variable(m, "y", "positive")
    capacity = gp.Equation(m, "capacity")
    capacity[...] = 5 * x + 10 * y <= 100
    lp = gp.Model(m, "lp", equations=[capacity], problem="LP", sense="max", objective=3 * x + 5 * y)
    lp.solve()
    assert lp.status == gp.ModelStatus.OptimalGlobal
    objective = lp.objective_value

    lam = gp.Variable(m, "lam", "positive")
    slack = gp.Equation(m, "slack")
    slack[...] = gp.Number(100) >= 5 * x + 10 * y
    stationary_x = gp.Equation(m, "stationary_x")
    stationary_x[...] = 5 * lam >= gp.Number(3)
    stationary_y = gp.Equation(m, "stationary_y")
    stationary_y[...] = 10 * lam >= gp.Number(5)
    kkt = gp.Model(m, "kkt", problem="MCP", matches={stationary_x: x, stationary_y: y, slack: lam})
    kkt.solve()
    assert kkt.status in (gp.ModelStatus.OptimalLocal, gp.ModelStatus.OptimalGlobal)
    price = float(lam.toValue())
    multipliers = [price, 5 * price - 3, 10 * price - 5]
    return {"objective": objective, "x": [float(x.toValue()), float(y.toValue())], "multipliers": multipliers}


if __name__ == "__main__":
    print(solve())
