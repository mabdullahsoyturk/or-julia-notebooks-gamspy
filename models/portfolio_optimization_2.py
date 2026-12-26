"""Minimum variance portfolio of two assets from random returns (portfolio-optimization-2.ipynb).

`data/portfolio_returns.csv` holds the returns that upstream draws from MersenneTwister(1234).
"""

from pathlib import Path

import numpy as np
from _portfolio import minimum_variance

DATA = Path(__file__).resolve().parent.parent / "data" / "portfolio_returns.csv"


def solve():
    returns = np.loadtxt(DATA, delimiter=",")
    return minimum_variance(returns.mean(axis=0), np.cov(returns, rowvar=False), 0.45)


if __name__ == "__main__":
    print(solve())
