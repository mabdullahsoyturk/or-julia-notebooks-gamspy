"""Minimum variance portfolio of three assets (portfolio-optimization.ipynb).

The notebook draws its data without a seed. The means and covariances of the saved run are printed there with
all digits in the model listing, and these are used here.
"""

from _portfolio import minimum_variance

MEAN = [0.4778868007974609, 0.5295082706329425, 0.4694110390922367]
VARIANCE = [0.09823848828712521, 0.081138018655197, 0.07915284538303226]
# The listing shows 2 * covariance for the mixed terms.
COV_12, COV_13, COV_23 = 0.023345101542386483 / 2, 0.028396941284330915 / 2, -0.08309672286246783 / 2


def solve():
    covariance = [[VARIANCE[0], COV_12, COV_13], [COV_12, VARIANCE[1], COV_23], [COV_13, COV_23, VARIANCE[2]]]
    return minimum_variance(MEAN, covariance, 0.4)


if __name__ == "__main__":
    print(solve())
