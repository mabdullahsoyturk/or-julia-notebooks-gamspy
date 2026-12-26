"""Maximum entropy distribution of a die (entropy-dice.ipynb).

Upstream registers a logarithm that is zero at zero; GAMSPy's `entropy` function is defined that way.
"""

import gamspy as gp


def solve():
    m = gp.Container()
    i = gp.Set(m, "i", records=range(1, 7), description="faces")
    p = gp.Variable(m, "p", "positive", i)
    p.l[i] = 0.1
    total = gp.Equation(m, "total")
    total[...] = gp.Sum(i, p[i]) == 1
    model = gp.Model(
        m, "entropy_max", equations=[total], problem="NLP", sense="max", objective=gp.Sum(i, gp.math.entropy(p[i]))
    )
    model.solve()
    assert model.status in (gp.ModelStatus.OptimalLocal, gp.ModelStatus.OptimalGlobal)
    return {"objective": model.objective_value, "p": [level for _, level in p.toList()]}


if __name__ == "__main__":
    print(solve())
