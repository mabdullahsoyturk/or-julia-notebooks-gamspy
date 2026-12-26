"""Digits behind colored blocks in an addition (color-blocks.ipynb).

Y B B G + G R Y Y + Y R Y R = R G Y Y, a pure feasibility problem.
"""

import gamspy as gp
import numpy as np

ADDENDS = ["ybbg", "gryy", "yryr"]
TOTAL = "rgyy"


def solve():
    m = gp.Container()
    color = gp.Set(m, "color", records=["y", "b", "g", "r"])
    word = gp.Set(m, "word", records=["one", "two", "three", "total"])
    place = np.array(
        [[sum(10 ** (3 - k) for k, letter in enumerate(w) if letter == c) for c in "ybgr"] for w in [*ADDENDS, TOTAL]]
    )
    weight = gp.Parameter(m, "weight", [word, color], records=place, description="place values of a color")
    sign = gp.Parameter(m, "sign", word, records=np.array([1, 1, 1, -1]))

    digit = gp.Variable(m, "digit", "integer", color)
    digit.lo[color] = 1
    digit.lo["b"] = 0
    digit.up[color] = 9
    addition = gp.Equation(m, "addition")
    addition[...] = gp.Sum((word, color), sign[word] * weight[word, color] * digit[color]) == 0
    model = gp.Model(m, "blocks", equations=[addition], problem="MIP", sense="feasibility")
    model.solve()
    assert model.status in (gp.ModelStatus.OptimalGlobal, gp.ModelStatus.Integer)
    return {name: round(value) for name, value in digit.toList()}


if __name__ == "__main__":
    print(solve())
