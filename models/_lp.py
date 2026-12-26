"""A linear program in matrix form, shared by the small textbook examples."""

import gamspy as gp
import numpy as np


def linear_program(sense, cost, matrix, relations, rhs, integer=False, lower=0.0, upper=np.inf):
    """Optimize cost * x subject to matrix * x (<=, >=, ==) rhs and lower <= x <= upper."""
    m = gp.Container()
    j = gp.Set(m, "j", records=[f"x{n + 1}" for n in range(len(cost))], description="variables")
    i = gp.Set(m, "i", records=[f"c{n + 1}" for n in range(len(rhs))], description="constraints")
    rows = {op: [f"c{n + 1}" for n, r in enumerate(relations) if r == op] for op in ("<=", ">=", "==")}
    le = gp.Set(m, "le", i, records=rows["<="])
    ge = gp.Set(m, "ge", i, records=rows[">="])
    eq = gp.Set(m, "eq", i, records=rows["=="])
    c = gp.Parameter(m, "c", j, records=np.array(cost, dtype=float))
    a = gp.Parameter(m, "a", [i, j], records=np.array(matrix, dtype=float))
    b = gp.Parameter(m, "b", i, records=np.array(rhs, dtype=float))

    x = gp.Variable(m, "x", "integer" if integer else "free", j)
    x.lo[j] = gp.Parameter(m, "lower", j, records=np.broadcast_to(np.array(lower, dtype=float), len(cost)))[j]
    x.up[j] = gp.Parameter(m, "upper", j, records=np.broadcast_to(np.array(upper, dtype=float), len(cost)))[j]

    constraints = {}
    for op, subset in {"<=": le, ">=": ge, "==": eq}.items():
        if not rows[op]:
            continue
        lhs = gp.Sum(j, a[i, j] * x[j])
        equation = gp.Equation(m, f"row_{subset.name}", domain=i)
        equation[subset[i]] = lhs <= b[i] if op == "<=" else lhs >= b[i] if op == ">=" else lhs == b[i]
        constraints[op] = equation

    model = gp.Model(
        m,
        "matrix_form",
        equations=list(constraints.values()),
        problem="MIP" if integer else "LP",
        sense=sense,
        objective=gp.Sum(j, c[j] * x[j]),
    )
    model.solve(options=gp.Options(relative_optimality_gap=0) if integer else None)
    if model.status in (gp.ModelStatus.InfeasibleGlobal, gp.ModelStatus.InfeasibleNoSolution):
        return None
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    marginals = {row: value for e in constraints.values() for row, value in e.toList("marginal")}
    return {
        "objective": model.objective_value,
        "x": [value for _, value in x.toList()],
        "duals": [marginals[f"c{n + 1}"] for n in range(len(rhs))],
    }
