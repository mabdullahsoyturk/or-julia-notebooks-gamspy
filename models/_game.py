"""Optimal mixed strategy of the row player of a two-person zero-sum game."""

import gamspy as gp
import numpy as np


def row_player(payoff):
    payoff = np.array(payoff, dtype=float)
    m = gp.Container()
    r = gp.Set(
        m, "r", records=[f"r{n + 1}" for n in range(payoff.shape[0])], description="strategies of the row player"
    )
    c = gp.Set(m, "c", records=[f"c{n + 1}" for n in range(payoff.shape[1])], description="strategies of the opponent")
    a = gp.Parameter(m, "a", [r, c], records=payoff)
    p = gp.Variable(m, "p", "positive", r, description="probability of a strategy")
    g = gp.Variable(m, "g", description="value of the game")

    guarantee = gp.Equation(m, "guarantee", domain=c)
    guarantee[c] = gp.Sum(r, a[r, c] * p[r]) >= g
    total = gp.Equation(m, "total")
    total[...] = gp.Sum(r, p[r]) == 1
    model = gp.Model(m, "game", equations=[guarantee, total], problem="LP", sense="max", objective=g)
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"value": model.objective_value, "probabilities": p.toDense().tolist()}


def column_player(payoff):
    """The column player is the row player of the game with the negated and transposed payoff matrix."""
    return row_player(-np.array(payoff, dtype=float).T)
