"""Stone-paper-scissors as a linear program (game-stone-paper-scissors.ipynb)."""

from _game import row_player


def solve():
    return row_player([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])


if __name__ == "__main__":
    print(solve())
