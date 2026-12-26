"""Smallest number of street lamps that lights every street (set-covering.ipynb)."""

import gamspy as gp

STREETS = [  # lamps along each street
    [1, 2, 3, 4], [5, 6, 7, 8, 9], [11, 12, 13, 14], [1, 5, 11], [2, 6], [3, 7, 12], [8, 13], [4, 9, 14],
]  # fmt: skip


def cover(streets, lamps, requirements):
    """Number of lamps that must be on, for each number of lamps that a street requires."""
    m = gp.Container()
    lamp = gp.Set(m, "lamp", records=range(1, lamps + 1))
    street = gp.Set(m, "street", records=[f"street{n + 1}" for n in range(len(streets))])
    along = gp.Set(
        m, "along", [street, lamp], records=[(f"street{n + 1}", k) for n, row in enumerate(streets) for k in row]
    )
    required = gp.Parameter(m, "required", description="number of lamps that a street needs")
    x = gp.Variable(m, "x", "binary", lamp)
    lit = gp.Equation(m, "lit", domain=street)
    lit[street] = gp.Sum(along[street, lamp], x[lamp]) >= required
    model = gp.Model(m, "cover", equations=[lit], problem="MIP", sense="min", objective=gp.Sum(lamp, x[lamp]))
    results = {}
    for number in requirements:
        required[...] = number
        model.solve(options=gp.Options(relative_optimality_gap=0))
        assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
        results[number] = model.objective_value
    return results


def solve():
    lamps = cover(STREETS, 14, [2, 1])
    return {"two_lamps": lamps[2], "one_lamp": lamps[1]}


if __name__ == "__main__":
    print(solve())
