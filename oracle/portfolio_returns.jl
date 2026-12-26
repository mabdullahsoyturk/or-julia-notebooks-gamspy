# Regenerate data/portfolio_returns.csv: the random returns of portfolio-optimization-2.ipynb.
using Random

data = rand(MersenneTwister(1234), 5, 2)
path = joinpath(@__DIR__, "..", "data", "portfolio_returns.csv")
write(path, join((join(row, ",") for row in eachrow(data)), "\n") * "\n")
