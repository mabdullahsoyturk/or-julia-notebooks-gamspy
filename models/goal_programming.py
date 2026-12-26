"""Weighted and pre-emptive goal programming (goal programming.ipynb).

Four examples: a product mix with two goals (profit LP, weighted goals, goals in order of priority), the
cassette tape example, and two examples that the notebook states without code.
"""

import gamspy as gp
import numpy as np

SONGS = [8, 3, 5, 5, 9, 6, 7, 12]


def product_mix():
    m = gp.Container()
    j = gp.Set(m, "j", records=["A", "B"], description="products")
    i = gp.Set(m, "i", records=["labour", "machine"])
    k = gp.Set(m, "k", records=["profit_goal", "a_goal"], description="goals")
    profit = gp.Parameter(m, "profit", j, records=np.array([10, 11]))
    usage = gp.Parameter(m, "usage", [i, j], records=np.array([[6, 8], [9, 7]]))
    capacity = gp.Parameter(m, "capacity", i, records=np.array([960, 870]))
    target = gp.Parameter(m, "target", k, records=np.array([1320, 15]))
    effect = gp.Parameter(m, "effect", [k, j], records=np.array([[10, 11], [1, 0]]), description="effect on a goal")

    x = gp.Variable(m, "x", "positive", j)
    under = gp.Variable(m, "under", "positive", k)
    over = gp.Variable(m, "over", "positive", k)
    use = gp.Equation(m, "use", domain=i)
    use[i] = gp.Sum(j, usage[i, j] * x[j]) <= capacity[i]
    goal = gp.Equation(m, "goal", domain=k)
    goal[k] = gp.Sum(j, effect[k, j] * x[j]) + under[k] - over[k] == target[k]

    def run(name, equations, sense, objective):
        model = gp.Model(m, name, equations=equations, problem="LP", sense=sense, objective=objective)
        model.solve()
        assert model.status == gp.ModelStatus.OptimalGlobal
        return {
            "objective": model.objective_value,
            "x": x.toDense().tolist(),
            "under": under.toDense().tolist(),
            "over": over.toDense().tolist(),
        }

    best = run("profit_max", [use], "max", gp.Sum(j, profit[j] * x[j]))
    results = {"max_profit": {"objective": best["objective"], "x": best["x"]}}
    results["weighted"] = run("weighted", [use, goal], "min", 2 * under["profit_goal"] + under["a_goal"])
    results["priority_1"] = {"objective": run("first", [use, goal], "min", 1 * under["a_goal"])["objective"]}
    under.fx["a_goal"] = results["priority_1"]["objective"]
    results["priority_2"] = run("second", [use, goal], "min", 1 * under["profit_goal"])
    return results


def cassette():
    """Distribute eight songs on two sides of at most 30 minutes, as close to 30 minutes as possible."""
    m = gp.Container()
    i = gp.Set(m, "i", records=[f"song{n}" for n in range(1, 9)])
    s = gp.Set(m, "s", records=["side1", "side2"])
    minutes = gp.Parameter(m, "minutes", i, records=np.array(SONGS))
    x = gp.Variable(m, "x", "binary", i, description="1 if the song is on side 1")
    under = gp.Variable(m, "under", "positive", s)
    over = gp.Variable(m, "over", "positive", s)
    length = gp.Sum(i, minutes[i] * x[i])
    rest = gp.Sum(i, minutes[i] * (1 - x[i]))

    goal = gp.Equation(m, "goal", domain=s)
    goal[s] = length.where[s.first] + rest.where[s.last] + under[s] - over[s] == 30
    capacity = gp.Equation(m, "capacity", domain=s)
    capacity[s] = length.where[s.first] + rest.where[s.last] <= 30
    model = gp.Model(
        m, "tape", equations=[goal, capacity], problem="MIP", sense="min", objective=gp.Sum(s, under[s] + over[s])
    )
    model.solve(options=gp.Options(relative_optimality_gap=0))
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {"objective": model.objective_value}


def equal_amounts():
    """At least 300 USD of profit and all of the labour used, with equal amounts of both products."""
    m = gp.Container()
    x1 = gp.Variable(m, "x1", "positive")
    x2 = gp.Variable(m, "x2", "positive")
    k = gp.Set(m, "k", records=["profit", "labour"], description="goals")
    under = gp.Variable(m, "under", "positive", k)
    over = gp.Variable(m, "over", "positive", k)
    profit = gp.Equation(m, "profit_goal")
    profit[...] = 2 * x1 + 4 * x2 + under["profit"] - over["profit"] == 300
    labour = gp.Equation(m, "labour_goal")
    labour[...] = 3 * x1 + 7 * x2 + under["labour"] - over["labour"] == 450
    capacity = gp.Equation(m, "capacity")
    capacity[...] = 3 * x1 + 7 * x2 <= 450
    equal = gp.Equation(m, "equal")
    equal[...] = x1 == x2
    model = gp.Model(
        m,
        "equal_mix",
        equations=m.getEquations(),
        problem="LP",
        sense="min",
        objective=under["profit"] + under["labour"] + over["labour"],
    )
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "x": [float(x1.toValue()), float(x2.toValue())]}


def minimum_units():
    """At least 15 units of A (weight 3) and of B (weight 1)."""
    m = gp.Container()
    j = gp.Set(m, "j", records=["A", "B"])
    i = gp.Set(m, "i", records=["labour", "machine"])
    usage = gp.Parameter(m, "usage", [i, j], records=np.array([[6, 3], [3, 3]]))
    capacity = gp.Parameter(m, "capacity", i, records=np.array([120, 90]))
    weight = gp.Parameter(m, "weight", j, records=np.array([3, 1]))
    x = gp.Variable(m, "x", "positive", j)
    under = gp.Variable(m, "under", "positive", j)
    over = gp.Variable(m, "over", "positive", j)
    use = gp.Equation(m, "use", domain=i)
    use[i] = gp.Sum(j, usage[i, j] * x[j]) <= capacity[i]
    goal = gp.Equation(m, "goal", domain=j)
    goal[j] = x[j] + under[j] - over[j] == 15
    model = gp.Model(
        m, "units", equations=[use, goal], problem="LP", sense="min", objective=gp.Sum(j, weight[j] * under[j])
    )
    model.solve()
    assert model.status == gp.ModelStatus.OptimalGlobal
    return {"objective": model.objective_value, "x": x.toDense().tolist()}


def solve():
    return {
        **product_mix(),
        "cassette": cassette(),
        "equal_amounts": equal_amounts(),
        "minimum_units": minimum_units(),
    }


if __name__ == "__main__":
    print(solve())
