"""Build oracle/expected.json from oracle/notebook_results.json, printed upstream values and a few SciPy solves.

    python oracle/make_expected.py

notebook_results.json is written by oracle/run_notebooks.jl. GAMSPy is not used here.
"""

import itertools
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
RESULTS = json.loads((HERE / "notebook_results.json").read_text())
expected = {}


def value(notebook, cell):
    return RESULTS[notebook][str(cell)]["value"]


def jump(notebook, cell, variables=None, model="m"):
    """Objective of a JuMP model after a cell, and the values of some variables."""
    solution = RESULTS[notebook][str(cell)][f"model_{model}"]
    if variables is None:
        return solution["objective"]
    return [solution["variables"][name] for name in variables.split()]


def add(model, source, kind, values, **more):
    expected[f"models/{model}.py"] = {"source": source, "kind": kind, **more, "expected": values}


def executed(model, notebook, values, **more):
    add(model, f"{notebook}.ipynb", "executed", values, **more)


executed("assignment", "assignment", {"objective": jump("assignment", 12), "x": value("assignment", 13)})
executed("binpacking", "binpacking", {"objective": value("binpacking", 9)}, note="The packing is not unique.")


def node(cell, variables):
    return {
        "objective": jump("branch-and-bound", cell, model="model"),
        "x": jump("branch-and-bound", cell, variables, "model"),
    }


bb = "branch-and-bound"
executed(
    "branch_and_bound",
    bb,
    {
        "example_1": {"relaxed": jump(bb, 5, model="model"), **node(9, "x y")},
        "example_2": {"relaxed": jump(bb, 13, model="model"), **node(16, "x y")},
        "example_3_knapsack": {"relaxed": jump(bb, 31, model="model"), **node(49, "x1 x2 x3 x4")},
        "example_4": {"relaxed": 23.75, "objective": 23, "x": [3, 2]},
        "example_5": {"relaxed": 700 / 3, "objective": 233, "x": [16, 67]},
    },
    note="Examples 1 to 3 executed; examples 4 and 5 are text in the notebook (233.333 there is 700/3).",
)
cp = "capacity-planning"
executed(
    "capacity_planning",
    cp,
    {
        "fixed": {"objective": jump(cp, 10), "x": jump(cp, 10, "x y")},
        "total_capacity": {"objective": jump(cp, 17), "x": jump(cp, 17, "x y"), "capacity": jump(cp, 17, "cap1 cap2")},
        "budget_two_resources": {
            "objective": jump(cp, 26),
            "x": jump(cp, 26, "x1 x2"),
            "capacity": jump(cp, 26, "c1 c2"),
        },
        "budget_three_resources": {
            "objective": jump(cp, 34),
            "x": jump(cp, 34, "x1 x2"),
            "capacity": jump(cp, 34, "c1 c2 c3"),
        },
    },
)
digits = [
    (y, b, g, r)
    for y, b, g, r in itertools.product(range(1, 10), range(10), range(1, 10), range(1, 10))
    if 2010 * y + 110 * b + 901 * g == 799 * r
]
assert len(digits) == 1  # the riddle has one solution
executed("color_blocks", "color-blocks", dict(zip("ybgr", jump("color-blocks", 3, "y b g r"))))
executed("cpm", "cpm", {"objective": value("cpm", 11), "critical": value("cpm", 9)})
executed(
    "cutting_stock",
    "cutting-stock",
    {"objective": jump("cutting-stock", 6, model="model")},
    note="Only the objective is compared; the cutting plan is not unique.",
)
executed("diet", "diet", {"objective": value("diet", 4), "x": value("diet", 5)})
dig = "digit-finding-problem"
executed("digit_finding_problem", dig, {"goal_programming": value(dig, 6), "constraint_satisfaction": value(dig, 10)})
add(
    "dual_of_games",
    "dual-of-games.ipynb",
    "derived",
    {"primal": {"value": 4, "probabilities": [0, 1]}, "dual": {"value": 4, "probabilities": [1, 0]}},
    note="The notebook solves nothing. The payoff matrix has a saddle point in row 2, column 1.",
)
executed(
    "duality",
    "duality",
    {
        "primal": {"objective": value("duality", 24), "x": value("duality", 23)},
        "dual": {"objective": value("duality", 31)},
    },
    note="The dual has more than one solution, so only its objective is compared.",
)
add(
    "dual_simplex",
    "dual-simplex.ipynb",
    "published",
    {"example_1": {"objective": 1200, "x": [12, 0]}, "example_2": {"objective": 21 / 5, "x": [3 / 5, 6 / 5]}},
    note="Results of the tableaus in the notebook, which has no code.",
)
add(
    "entropy_dice",
    "entropy-dice.ipynb",
    "published",
    {"objective": math.log(6), "p": [1 / 6] * 6},
    note="Saved output of the notebook, equal to the closed-form solution. With current versions of JuMP and Ipopt the "
    "notebook stops at p = 0, because the gradient of its own logarithm is zero there.",
)
fc = "fixed-charge-problem"
executed("fixed_charge_problem", fc, {"objective": value(fc, 10), "x": value(fc, 8), "y": value(fc, 9)})
games = {}
for number, cell in enumerate((7, 15), 1):
    games[f"problem_{number}"] = value("game", cell)[0]
for number, cell in zip((3, 4, 5, 6, 7, 8), (21, 23, 25, 27, 29, 32)):
    games[f"problem_{number}"] = RESULTS["game"][str(cell)]["result1"]
games["problem_7_column"] = RESULTS["game"]["30"]["result2"]
games["problem_8_column"] = RESULTS["game"]["33"]["result2"]
executed("game", "game", {k: {f: g[f] for f in ("value", "probabilities")} for k, g in games.items()})
rps = "game-stone-paper-scissors"
executed("game_stone_paper_scissors", rps, {"value": 0, "probabilities": [value(rps, k) for k in (15, 16, 17)]})
gp = "goal programming"
executed(
    "goal_programming",
    gp,
    {
        "max_profit": {"objective": jump(gp, 11), "x": jump(gp, 11, "x1 x2")},
        "weighted": {"objective": jump(gp, 17), "x": jump(gp, 17, "x1 x2"), "under": jump(gp, 17, "d1minus d2minus")},
        "priority_1": {"objective": jump(gp, 23)},
        "priority_2": {"objective": jump(gp, 26), "x": jump(gp, 26, "x1 x2")},
        "cassette": {"objective": jump(gp, 34, model="model")},
        "equal_amounts": {"objective": 30, "x": [45, 45]},
        "minimum_units": {"objective": 5, "x": [15, 10]},
    },
    note="The last two examples have no code; their solutions are in the text of the notebook.",
)
kp = "knapsack"
executed(
    "knapsack",
    kp,
    {
        "seven_items": {"objective": value(kp, 13), "selected": value(kp, 15)},
        "five_items": {"objective": value(kp, 25)},
        "six_items": {"objective": value(kp, 32)},
    },
    note="In the second instance all items have the same value per weight, so the selection is not unique.",
)
kt = value("kuhn-tucker1", 10)
executed(
    "kuhn_tucker1",
    "kuhn-tucker1",
    {"objective": kt[0] - kt[1], "x": kt[:2], "multiplier": kt[2]},
    note="Executed without the option autodiff = :forward, which current NLsolve versions reject.",
)
kl = "kuhn-tucker-for-linear-problem"
executed(
    "kuhn_tucker_for_linear_problem",
    kl,
    {"objective": value(kl, 14), "x": value(kl, 8)[:2], "multipliers": value(kl, 8)[2:]},
    note="Executed without the option autodiff = :forward, which current NLsolve versions reject.",
)
executed(
    "lad",
    "lad",
    {
        "phones": {"objective": jump("lad", 22)},
        "tiny": {"objective": jump("lad", 31), "betas": jump("lad", 31, "beta0 beta1")},
    },
    note="The line for the phone data is not unique: beta = (-56.609, 1.1727) upstream has the same sum of deviations.",
)
executed("maximum_flow", "maximum-flow", {"objective": value("maximum-flow", 12)})
executed("maximum_flow_2", "maximum-flow-2", {"objective": jump("maximum-flow-2", 3)})
tree = value("minimum-spanning-tree", 6)
executed(
    "minimum_spanning_tree",
    "minimum-spanning-tree",
    {
        "objective": tree["distance"],
        "edges": sorted(sorted((int(e["from"]), int(e["to"]))) for e in tree["connections"]),
    },
)
add(
    "multiobjective_lp",
    "multiobjective-lp.ipynb",
    "published",
    {"revenue": {"objective": 360, "x": [0, 60]}, "total_profit": {"objective": 240, "x": [0, 60]}},
    note="Values of the corner point table. The composite function in the text, 2 x1 + 5 x2, is a slip: the table and "
    "the goals 5 x1 + 6 x2 and 3 x1 + 2 x2 give 2 x1 + 4 x2 = 240.",
)
nls = "nonlinear-least-squares"
residuals = value(nls, 12)
executed(
    "nonlinear_least_squares",
    nls,
    {"objective": sum(r * r for r in residuals), "parameters": value(nls, 10), "residuals": residuals},
)
osd = "optimal system design"
executed(
    "optimal_system_design", osd, {"objective": jump(osd, 5), "x": jump(osd, 5, "x y"), "capacity": jump(osd, 5, "a b")}
)
pm = "p-median"
distances, served = np.array(value(pm, 12)), np.array(value(pm, 14))
executed(
    "p_median",
    pm,
    {"objective": float((distances * served).sum())},
    note="Depots 2 and 5 (upstream) and 2 and 6 are equally good.",
)
executed(
    "pert",
    "pert",
    {"mean": value("pert", 7), "path": value("pert", 6), "stddev": value("pert", 8), "interval": value("pert", 14)},
)
weights = np.array([0.06929729528398022, 0.46227492862100794, 0.46842777609501185])
variance = np.array([0.09823848828712521, 0.081138018655197, 0.07915284538303226])
mixed = [0.023345101542386483, 0.028396941284330915, -0.08309672286246783]
pairs = [weights[0] * weights[1], weights[0] * weights[2], weights[1] * weights[2]]
add(
    "portfolio_optimization",
    "portfolio-optimization.ipynb",
    "published",
    {
        "objective": float(variance @ weights**2 + np.dot(mixed, pairs)),
        "weights": weights.tolist(),
        "expected_return": 0.4977798298746803,
    },
    note="Saved output; the objective is the printed quadratic function at the printed weights.",
)
po = "portfolio-optimization-2"
executed("portfolio_optimization_2", po, {"objective": value(po, 10), "weights": value(po, 9)})
executed(
    "project_selection",
    "project-selection",
    {
        "three_years": {"objective": value("project-selection", 5), "selected": [3, 5]},
        "two_years": {"objective": value("project-selection", 12), "selected": [1, 2, 3, 6]},
    },
)

calls = np.array(value("lad", 4))
years = np.arange(50.0, 74.0)


def check_loss(betas, tau):
    r = calls - betas[0] - betas[1] * years
    return float(np.maximum(tau * r, (tau - 1) * r).sum())


def quantile_lp(tau):
    n = len(calls)
    a = np.hstack([np.ones((n, 1)), years[:, None], np.eye(n), -np.eye(n)])
    cost = np.r_[0, 0, np.full(n, tau), np.full(n, 1 - tau)]
    return linprog(cost, A_eq=a, b_eq=calls, bounds=[(None, None)] * 2 + [(0, None)] * 2 * n).fun


losses = [quantile_lp(k / 20) for k in range(21)]
for cell, tau in ((3, 0.25), (4, 0.5), (5, 0.75)):
    losses[round(20 * tau)] = check_loss(value("quantileregression", cell)["betas"], tau)
executed(
    "quantileregression",
    "quantileregression",
    {"objectives": losses},
    note="Quartiles: loss of the coefficients from the notebook. Other quantiles are only plotted there; "
    "their loss is computed with SciPy. The lines are not unique (e.g. for 0.25 and 0.5), so the losses are compared.",
)
se = "sensitivity"
runs = {"base": 23, "rhs_15_percent": 28, "rhs_50_percent": 33, "rhs_100_percent": 37, "cost_y_5": 53, "cost_x_6": 54}
executed(
    "sensitivity",
    se,
    {
        **{name: {"objective": jump(se, c), "x": jump(se, c, "x y")} for name, c in runs.items()},
        "dual": {"objective": jump(se, 62), "x": jump(se, 62, "a b")},
    },
    note="The text gives z = 24 for the first solution (4, 4); the code and 3 * 4 + 4 * 4 give 28.",
)
executed("set_covering", "set-covering", {"two_lamps": value("set-covering", 5), "one_lamp": value("set-covering", 10)})
sp = "shadow_price"
executed(
    "shadow_price",
    sp,
    {
        "rhs_100": {"objective": value(sp, 8), "x": [value(sp, 6), value(sp, 7)], "duals": [value(sp, 9)]},
        "rhs_101": {"objective": value(sp, 14), "x": [value(sp, 12), value(sp, 13)], "duals": [value(sp, 15)]},
        "dual": {"objective": value(sp, 20), "x": [value(sp, 23)], "duals": [value(sp, 22)]},
    },
)
executed("shortestpath", "shortestpath", {"objective": jump("shortestpath", 15), "path": [1, 3, 6, 7]})
executed("shortest_path_winston", "shortest-path-winston", {"objective": value("shortest-path-winston", 12)})
si = "simplex-iterations"
add(
    "simplex_iterations",
    f"{si}.ipynb",
    "published",
    {
        "maximize": {"objective": value(si, 25)["objective_value"], "x": [200 / 3, 50 / 3]},
        "minimize": {"objective": 550 / 3, "x": [4 / 3, 1 / 3]},
    },
    note="Printed solutions (183.33, 66.67, 16.67 and 183.33, 1.333, 0.333) as fractions.",
)
sw = "switching-constraints"
executed(
    "switching_constraints",
    sw,
    {"objective": jump(sw, 10, model="model"), "x": jump(sw, 10, "x", "model")[0], "y": jump(sw, 10, "y", "model")[0]},
)
for name, cell in {
    "transportation": 18,
    "transportation-short": 2,
    "transshipment": 12,
    "transshipment-winston": 13,
}.items():
    executed(
        name.replace("-", "_"),
        name,
        {"objective": value(name, cell)},
        note="Only the cost is compared; the shipments are not unique.",
    )
points = np.array([[0, 0], [2, 1], [3, 2], [4, 2], [5, 5], [1, 2]])
tours = ([0, *order, 0] for order in itertools.permutations(range(1, 6)))
shortest = min(sum(math.dist(points[a], points[b]) for a, b in itertools.pairwise(tour)) for tour in tours)
add(
    "traveling_salesman",
    "traveling-salesman.ipynb",
    "derived",
    {"objective": shortest},
    note="Enumeration of all tours. The value 20.097 of the genetic algorithm is not a tour length because of two "
    "errors in the upstream cost function (see the docstring of the model).",
)
ts = "two-stage-simplex"
executed("two_stage_simplex", ts, {"phase_one": 0, "objective": value(ts, 32), "x": [value(ts, 30), value(ts, 31)]})
add(
    "notes_integer_programming",
    "notes/or/integer-programming/integerprogramming.tex",
    "published",
    {
        "knapsack": {"objective": 18, "selected": [1, 2, 3, 4]},
        "knapsack_related_items": 18,
        "projects": {"selected": [1, 2, 4]},
        "assignment": {"objective": 13, "x": [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]},
        "packages": {"objective": 230, "x": [0, 250, 0, 0]},
        "lamps": 8,
        "shortest_path": {"objective": 6, "path": [1, 3, 7]},
        "switching": {"objective": 28000, "x": 0, "y": 700},
    },
    note="The note has no output for the knapsack with related items; its optimum 18 follows because the printed "
    "solution already contains items 3 and 4.",
)
add(
    "notes_column_generation",
    "notes/or/column_generation.pdf",
    "published",
    {
        "objective": 1763.6364,
        "objectives": [0, 1200, 1600, 1763.6364],
        "entering": ["C", "I", "F"],
        "x": [0, 0, 0, 0, 0, 90.9091, 0, 163.6364],
        "duals": [1.2727, 0.4091, 0],
        "reduced_costs": [-4.2273, -4.5455, -2.9091, -1.6364, -9.8636, 0, -7.3182, 0],
    },
    atol=6e-5,
    note="The PDF prints four decimals.",
)
(HERE / "expected.json").write_text(json.dumps(expected, indent=2) + "\n")
print(len(expected), "models")
