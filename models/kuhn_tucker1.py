"""Linear objective on the unit disk and its KKT conditions (kuhn-tucker1.ipynb).

The notebook solves the KKT system as nonlinear equations. Here the problem is solved as
NLP and the KKT conditions as a mixed complementarity problem.
"""

import gamspy as gp


def solve():
    m = gp.Container()
    x1 = gp.Variable(m, "x1")
    x2 = gp.Variable(m, "x2")
    disk = gp.Equation(m, "disk")
    disk[...] = gp.Number(1) >= gp.math.sqr(x1) + gp.math.sqr(x2)
    nlp = gp.Model(m, "nlp", equations=[disk], problem="NLP", sense="max", objective=x1 - x2)
    nlp.solve()
    assert nlp.status in (gp.ModelStatus.OptimalLocal, gp.ModelStatus.OptimalGlobal)
    objective = nlp.objective_value

    lam = gp.Variable(m, "lam", "positive", description="multiplier of the disk")
    x1.l, x2.l, lam.l = 0.5, -0.5, 1
    stationary1 = gp.Equation(m, "stationary1")
    stationary1[...] = 2 * lam * x1 == gp.Number(1)
    stationary2 = gp.Equation(m, "stationary2")
    stationary2[...] = 2 * lam * x2 == gp.Number(-1)
    kkt = gp.Model(m, "kkt", problem="MCP", matches={stationary1: x1, stationary2: x2, disk: lam})
    kkt.solve()
    assert kkt.status in (gp.ModelStatus.OptimalLocal, gp.ModelStatus.OptimalGlobal)
    return {"objective": objective, "x": [float(x1.toValue()), float(x2.toValue())], "multiplier": float(lam.toValue())}


if __name__ == "__main__":
    print(solve())
