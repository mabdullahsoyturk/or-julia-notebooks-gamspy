"""Production with one of two alternative materials (switching-constraints.ipynb).

A binary switches the material constraints with the big-M of the notebook.
"""

import gamspy as gp


def switch(profit, labour_row, material1_row, material2_row, big_m):
    """Each row holds the use per unit of x, the use per unit of y and the capacity."""
    m = gp.Container()
    x = gp.Variable(m, "x", "positive")
    y = gp.Variable(m, "y", "positive")
    z = gp.Variable(m, "z", "binary", description="1 if material 1 is used, 0 if material 2 is used")
    labour = gp.Equation(m, "labour")
    a, b, capacity = labour_row
    labour[...] = a * x + b * y <= capacity
    material1 = gp.Equation(m, "material1")
    a, b, capacity = material1_row
    material1[...] = a * x + b * y <= capacity + big_m * (1 - z)
    material2 = gp.Equation(m, "material2")
    a, b, capacity = material2_row
    material2[...] = a * x + b * y <= capacity + big_m * z
    model = gp.Model(
        m, "switch", equations=m.getEquations(), problem="MIP", sense="max", objective=profit[0] * x + profit[1] * y
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {"objective": model.objective_value, "x": float(x.toValue()), "y": float(y.toValue())}


def solve():
    return switch([60, 50], [7, 9, 1250], [4, 8, 3600], [6, 4, 5655], big_m=100000)


if __name__ == "__main__":
    print(solve())
