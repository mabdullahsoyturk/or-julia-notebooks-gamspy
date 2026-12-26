"""A riddle about a three-digit number as goal program and as feasibility problem (digit-finding-problem.ipynb).

The number lies between 400 and 800, its digits add up to 15, and the second digit is twice the first.
"""

import gamspy as gp


def riddle(goal):
    m = gp.Container()
    place = gp.Set(m, "place", records=["hundreds", "tens", "ones"])
    value = gp.Parameter(m, "value", place, records=[("hundreds", 100), ("tens", 10), ("ones", 1)])
    digit = gp.Variable(m, "digit", "integer", place)
    digit.up[place] = 9
    number = gp.Sum(place, value[place] * digit[place])

    lower = gp.Equation(m, "lower")
    lower[...] = number >= 400
    upper = gp.Equation(m, "upper")
    upper[...] = number <= 800
    twice = gp.Equation(m, "twice")
    twice[...] = digit["tens"] == 2 * digit["hundreds"]
    digit_sum = gp.Equation(m, "digit_sum")
    if goal:
        under = gp.Variable(m, "under", "positive")
        over = gp.Variable(m, "over", "positive")
        digit_sum[...] = gp.Sum(place, digit[place]) + under - over == 15
        model = gp.Model(m, "goal", equations=m.getEquations(), problem="MIP", sense="min", objective=under + over)
    else:
        digit_sum[...] = gp.Sum(place, digit[place]) == 15
        model = gp.Model(m, "satisfy", equations=m.getEquations(), problem="MIP", sense="feasibility")
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return [round(level) for _, level in digit.toList()]


def solve():
    return {"goal_programming": riddle(True), "constraint_satisfaction": riddle(False)}


if __name__ == "__main__":
    print(solve())
