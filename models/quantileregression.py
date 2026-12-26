"""Quantile regression of the phone data for 21 quantiles (quantileregression.ipynb).

The notebook plots the lines of `quantileregression` from LinRegOutliers.jl for the quartiles and for
tau = 0, 0.05, ..., 1. Here the linear program is solved for each tau.
"""

from _regression import PHONES, YEARS, quantile_regression


def solve():
    taus = [n / 20 for n in range(21)]
    fits = quantile_regression(YEARS, PHONES, taus)
    quartiles = {f"q{round(100 * tau)}": fit["betas"] for tau, fit in zip(taus, fits) if tau in (0.25, 0.5, 0.75)}
    return {"objectives": [fit["objective"] for fit in fits], **quartiles}


if __name__ == "__main__":
    print(solve())
