# Operations research notebooks in GAMSPy

GAMSPy translations of the optimization notebooks in
[jbytecode/notebooks](https://github.com/jbytecode/notebooks) by Mehmet Hakan Satman: textbook examples of
linear programming, duality, transportation, network flows, project scheduling, integer programming,
games, goal programming, regression as LP and small nonlinear programs.

Translated from `jbytecode/notebooks` at commit `08883a1cd636918fa81dc67e88d38fd5ba0692f2`.
This is an independent adaptation, not affiliated with the original author.

## Usage

```sh
uv sync
uv run python models/transportation.py   # run one model
uv run pytest -n 4                       # compare every model with its reference value
```

## How the translations are checked

Each model defines `solve()`, which returns its results. The test suite compares them with `oracle/expected.json`.
Reference values are of three kinds:

- executed: the code cells of the notebook were run with Julia 1.12 (`oracle/run_notebooks.jl`), and the results are
  stored in `oracle/notebook_results.json`;
- published: the value is printed in the notebook or in the lecture note;
- derived: computed independently of GAMSPy, because the notebook has no usable result.

`oracle/make_expected.py` builds `expected.json` from these sources. Where a problem has several optimal
solutions, only the objective is compared. The notes in `expected.json` say where this is the case.

Notebooks that call an algorithm of OperationsResearchModels.jl (critical path, minimum spanning tree, knapsack,
transportation, games) are written as explicit models here.

## Known upstream issues

- `multiobjective-lp.ipynb`: the composite objective is given as 2 x1 + 5 x2. The two goals and the table of the
  notebook give 2 x1 + 4 x2 with optimum 240.
- `sensitivity.ipynb`: the text gives z = 24 for the first solution; code, table and dual give 28.
- `traveling-salesman.ipynb`: the cost function of the genetic algorithm doubles the path length and closes the tour from the
  wrong point, so its value 20.097 is not a tour length. The shortest tour has length 15.0486.
- `entropy-dice.ipynb`: with current JuMP and Ipopt versions the run stops at p = 0. The saved output is correct.
- `kuhn-tucker*.ipynb`: the option `autodiff = :forward` is rejected by current NLsolve versions.
- `simplex-iterations.ipynb`: current versions of `OperationsResearchModels.Simplex` do not export `solve!`, so two cells fail.

## Models

| Model | Description | Translated from | Reference value |
|---|---|---|---|
| [assignment](models/assignment.py) | Assignment of three persons to three tasks (assignment.ipynb). | `assignment.ipynb` | executed |
| [binpacking](models/binpacking.py) | Bin packing with bins of different capacity (binpacking.ipynb). | `binpacking.ipynb` | executed |
| [branch_and_bound](models/branch_and_bound.py) | Branch and bound on LP relaxations for five small integer programs (branch-and-bound.ipynb). | `branch-and-bound.ipynb` | executed |
| [capacity_planning](models/capacity_planning.py) | Product mix with given and with purchased capacities (capacity-planning.ipynb). | `capacity-planning.ipynb` | executed |
| [color_blocks](models/color_blocks.py) | Digits behind colored blocks in an addition (color-blocks.ipynb). | `color-blocks.ipynb` | executed |
| [cpm](models/cpm.py) | Critical path method as a longest path problem (cpm.ipynb). | `cpm.ipynb` | executed |
| [cutting_stock](models/cutting_stock.py) | Cutting stock with three given patterns (cutting-stock.ipynb). | `cutting-stock.ipynb` | executed |
| [diet](models/diet.py) | Cheapest mix of two medicines that covers the vitamin requirements (diet.ipynb). | `diet.ipynb` | executed |
| [digit_finding_problem](models/digit_finding_problem.py) | A riddle about a three-digit number as goal program and as feasibility problem (digit-finding-problem.ipynb). | `digit-finding-problem.ipynb` | executed |
| [dual_of_games](models/dual_of_games.py) | The LP of the row player and its dual, the LP of the column player (dual-of-games.ipynb). | `dual-of-games.ipynb` | derived |
| [dual_simplex](models/dual_simplex.py) | The two LPs of the dual simplex examples (dual-simplex.ipynb). | `dual-simplex.ipynb` | published |
| [duality](models/duality.py) | An LP and its dual (duality.ipynb). | `duality.ipynb` | executed |
| [entropy_dice](models/entropy_dice.py) | Maximum entropy distribution of a die (entropy-dice.ipynb). | `entropy-dice.ipynb` | published |
| [fixed_charge_problem](models/fixed_charge_problem.py) | Choice of phone packages with fixed and variable cost (fixed-charge-problem.ipynb). | `fixed-charge-problem.ipynb` | executed |
| [game](models/game.py) | Eight zero-sum games with pure and mixed strategies (game.ipynb). | `game.ipynb` | executed |
| [game_stone_paper_scissors](models/game_stone_paper_scissors.py) | Stone-paper-scissors as a linear program (game-stone-paper-scissors.ipynb). | `game-stone-paper-scissors.ipynb` | executed |
| [goal_programming](models/goal_programming.py) | Weighted and pre-emptive goal programming (goal programming.ipynb). | `goal programming.ipynb` | executed |
| [knapsack](models/knapsack.py) | Three 0-1 knapsack problems (knapsack.ipynb). | `knapsack.ipynb` | executed |
| [kuhn_tucker1](models/kuhn_tucker1.py) | Linear objective on the unit disk and its KKT conditions (kuhn-tucker1.ipynb). | `kuhn-tucker1.ipynb` | executed |
| [kuhn_tucker_for_linear_problem](models/kuhn_tucker_for_linear_problem.py) | A linear program and its KKT conditions as complementarity problem (kuhn-tucker-for-linear-problem.ipynb). | `kuhn-tucker-for-linear-problem.ipynb` | executed |
| [lad](models/lad.py) | Least absolute deviations regression as goal program (lad.ipynb). | `lad.ipynb` | executed |
| [maximum_flow](models/maximum_flow.py) | Maximum flow on five nodes (maximum-flow.ipynb). | `maximum-flow.ipynb` | executed |
| [maximum_flow_2](models/maximum_flow_2.py) | Maximum flow over two separate routes (maximum-flow-2.ipynb). | `maximum-flow-2.ipynb` | executed |
| [minimum_spanning_tree](models/minimum_spanning_tree.py) | Minimum spanning tree with a flow formulation (minimum-spanning-tree.ipynb). | `minimum-spanning-tree.ipynb` | executed |
| [multiobjective_lp](models/multiobjective_lp.py) | Product mix with the goals of high revenue and low labour cost (multiobjective-lp.ipynb). | `multiobjective-lp.ipynb` | published |
| [nonlinear_least_squares](models/nonlinear_least_squares.py) | Least squares fit of a logistic curve (nonlinear-least-squares.ipynb). | `nonlinear-least-squares.ipynb` | executed |
| [notes_column_generation](models/notes_column_generation.py) | Column generation for a product mix LP (notes/or/column_generation.pdf). | `notes/or/column_generation.pdf` | published |
| [notes_integer_programming](models/notes_integer_programming.py) | Seven integer programs of the lecture note (notes/or/integer-programming/integerprogramming.tex). | `notes/or/integer-programming/integerprogramming.tex` | published |
| [optimal_system_design](models/optimal_system_design.py) | Product mix in which 500 hours are divided between labour and machines (optimal system design.ipynb). | `optimal system design.ipynb` | executed |
| [p_median](models/p_median.py) | Two depots for six locations, p-median model (p-median.ipynb). | `p-median.ipynb` | executed |
| [pert](models/pert.py) | PERT: critical path with uncertain durations (pert.ipynb). | `pert.ipynb` | executed |
| [portfolio_optimization](models/portfolio_optimization.py) | Minimum variance portfolio of three assets (portfolio-optimization.ipynb). | `portfolio-optimization.ipynb` | published |
| [portfolio_optimization_2](models/portfolio_optimization_2.py) | Minimum variance portfolio of two assets from random returns (portfolio-optimization-2.ipynb). | `portfolio-optimization-2.ipynb` | executed |
| [project_selection](models/project_selection.py) | Selection of projects under yearly budgets (project-selection.ipynb). | `project-selection.ipynb` | executed |
| [quantileregression](models/quantileregression.py) | Quantile regression of the phone data for 21 quantiles (quantileregression.ipynb). | `quantileregression.ipynb` | executed |
| [sensitivity](models/sensitivity.py) | Changes of the right-hand side and of the objective, and the dual of an LP (sensitivity.ipynb). | `sensitivity.ipynb` | executed |
| [set_covering](models/set_covering.py) | Smallest number of street lamps that lights every street (set-covering.ipynb). | `set-covering.ipynb` | executed |
| [shadow_price](models/shadow_price.py) | Shadow price of a capacity (shadow_price.ipynb). | `shadow_price.ipynb` | executed |
| [shortest_path_winston](models/shortest_path_winston.py) | Equipment replacement as a shortest path problem (shortest-path-winston.ipynb). | `shortest-path-winston.ipynb` | executed |
| [shortestpath](models/shortestpath.py) | Shortest path on seven nodes (shortestpath.ipynb). | `shortestpath.ipynb` | executed |
| [simplex_iterations](models/simplex_iterations.py) | The two LPs of the simplex demonstration (simplex-iterations.ipynb). | `simplex-iterations.ipynb` | published |
| [switching_constraints](models/switching_constraints.py) | Production with one of two alternative materials (switching-constraints.ipynb). | `switching-constraints.ipynb` | executed |
| [transportation](models/transportation.py) | Transportation from four suppliers to three retailers (transportation.ipynb). | `transportation.ipynb` | executed |
| [transportation_short](models/transportation_short.py) | Transportation from three sources to four destinations (transportation-short.ipynb). | `transportation-short.ipynb` | executed |
| [transshipment](models/transshipment.py) | Transshipment over two intermediate nodes as a transportation problem (transshipment.ipynb). | `transshipment.ipynb` | executed |
| [transshipment_winston](models/transshipment_winston.py) | Transshipment with more supply than demand, balanced by a dummy customer (transshipment-winston.ipynb). | `transshipment-winston.ipynb` | executed |
| [traveling_salesman](models/traveling_salesman.py) | Traveling salesman problem on six points, MTZ formulation (traveling-salesman.ipynb). | `traveling-salesman.ipynb` | derived |
| [two_stage_simplex](models/two_stage_simplex.py) | Diet problem in the two phases of the simplex method (two-stage-simplex.ipynb). | `two-stage-simplex.ipynb` | executed |

## Not translated

Notebooks on algorithms, statistics or programming, without an optimization model:

- Heuristics and descent methods on test functions: `metaheuristics`, `hooke-jeeves`, `gradient-descent`,
  `newton-multiple`, `bisection-method`, `nsga2`.
- Multi-criteria ranking formulas: `SAW - Simple Additive Weighting`, `topsis`.
- Statistics and machine learning: `german-tank-problem`, `k-nearest-neighbour`, `flux-xor-nn`, `symbolicregression`,
  `multi-dimensional-scaling` (random data without a seed), `logistic-regression` (separable data, so no maximum
  likelihood estimate exists), `entropy-shannon`, `standard-normal-table`, `random-number-generators`, `markov-chain`.
- Calculus, linear algebra and Julia: `convexity`, `linear-equation-system`, `nlsolve-example`, `julia-object-model`.
- `notes/or`: the notes on integer programming and column generation are translated. The notes on the simplex method, duality,
  transportation, assignment, spanning trees, shortest paths and Newton's method work small examples by hand and have the same model
  types as the notebooks.

## License

MIT, as the original. The copyright notice of the original author is kept in [LICENSE](LICENSE).
The models were rewritten for GAMSPy; data and problem statements come from the notebooks.
