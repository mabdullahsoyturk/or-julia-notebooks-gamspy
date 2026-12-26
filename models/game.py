"""Eight zero-sum games with pure and mixed strategies (game.ipynb).

For problems 7 and 8 the notebook also shows the strategy of the column player. As in OperationsResearchModels.jl
the value of the column player is that of the negated game.
"""

from _game import column_player, row_player

GAMES = {
    "problem_1": [[1, 4, 5], [2, 4, 6]],
    "problem_2": [[1, 4, 5, 3], [2, 4, 6, 8]],
    "problem_3": [[5, 7], [7, 6]],
    "problem_4": [[2, 3], [7, 6]],
    "problem_5": [[1, 3], [3, 1]],
    "problem_6": [[7, 5, 5], [8, 3, 5], [9, 4, 1]],
    "problem_7": [[16, 10, 7], [8, 9, 4], [9, 1, 2]],
    "problem_8": [[-8, 7, 2, 3], [1, -6, -2, 5], [4, -4, -8, 6], [7, 7, 3, 6]],
}


def solve():
    results = {name: row_player(payoff) for name, payoff in GAMES.items()}
    for name in ("problem_7", "problem_8"):
        results[f"{name}_column"] = column_player(GAMES[name])
    return results


if __name__ == "__main__":
    print(solve())
