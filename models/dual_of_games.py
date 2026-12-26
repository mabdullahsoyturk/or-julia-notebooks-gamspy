"""The LP of the row player and its dual, the LP of the column player (dual-of-games.ipynb).

The notebook derives the dual on paper and solves nothing.
"""

import gamspy as gp
import numpy as np
from _game import row_player

PAYOFF = np.array([[2, 3], [4, 5]])


def dual_program():
    """Minimize the largest expected payment g over the mixed strategies of the column player."""
    m = gp.Container()
    r = gp.Set(m, "r", records=["r1", "r2"])
    c = gp.Set(m, "c", records=["c1", "c2"])
    a = gp.Parameter(m, "a", [r, c], records=PAYOFF)
    x = gp.Variable(m, "x", "positive", c)
    g = gp.Variable(m, "g")
    limit = gp.Equation(m, "limit", domain=r)
    limit[r] = gp.Sum(c, a[r, c] * x[c]) <= g
    total = gp.Equation(m, "total")
    total[...] = gp.Sum(c, x[c]) == 1
    model = gp.Model(m, "dual_game", equations=[limit, total], problem="LP", sense="min", objective=g)
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"value": model.objective_value, "probabilities": x.toDense().tolist()}


def solve():
    return {"primal": row_player(PAYOFF), "dual": dual_program()}


if __name__ == "__main__":
    print(solve())
