# Run the code cells of the upstream notebooks and write their results to a JSON file.
#
#   julia --project=<project> oracle/run_notebooks.jl <upstream checkout> <output.json>
#
# The project needs JSON3, JuMP, HiGHS, Ipopt, NLsolve, OperationsResearchModels, LsqFit and LinRegOutliers.
# After each cell the value of the cell, every solved JuMP model and the variables result1 and result2 are recorded. Plots and package
# management are left out; cells that need them are listed as errors.
using JSON3, JuMP

# Notebooks without an optimization model (see README) and long demonstrations of heuristics
const SKIPPED = string.(
    [
        "SAW - Simple Additive Weighting", "bisection-method", "convexity", "entropy-shannon", "flux-xor-nn", "german-tank-problem",
        "gradient-descent", "hooke-jeeves", "julia-object-model", "k-nearest-neighbour", "linear-equation-system",
        "logistic-regression", "markov-chain", "metaheuristics", "multi-dimensional-scaling", "newton-multiple",
        "nlsolve-example", "nsga2", "random-number-generators", "standard-normal-table", "symbolicregression",
        "topsis", "traveling-salesman",
    ],
    ".ipynb",
)
# Packages that a notebook uses without a `using` line of its own
const PRELOAD = Dict("diet" => :(using JuMP, HiGHS), "knapsack" => :(using JuMP, HiGHS, OperationsResearchModels))

function clean(line)
    startswith(lstrip(line), "?") && return ""
    line = replace(line, r"(using|import) Pkg;?" => "", r"Pkg\.activate\([^)]*\);?" => "")
    line = replace(line, r",\s*Plots" => "", r"using Plots\s*$" => "")
    # NLsolve 4.6 takes ADTypes objects instead of symbols; its default (finite differences) is used here.
    return replace(line, ", autodiff = :forward" => "")
end

plain(x::Bool) = x
plain(x::Real) = isfinite(x) ? float(x) : string(x)
plain(x::Union{AbstractString,Symbol}) = string(x)
plain(x::AbstractVector) = [plain(e) for e in x]
plain(x::AbstractMatrix) = [plain(collect(r)) for r in eachrow(x)]
plain(x::Tuple) = [plain(e) for e in x]
plain(x::AbstractDict) = Dict(string(k) => plain(v) for (k, v) in x)
plain(::Nothing) = nothing
plain(x::AbstractModel) = nothing
function plain(x)
    hasproperty(x, :zero) && return plain(x.zero)  # solution of NLsolve
    startswith(string(parentmodule(typeof(x))), "OperationsResearchModels") || return nothing
    return Dict(string(f) => plain(getfield(x, f)) for f in fieldnames(typeof(x)))
end

function solved(model)
    has_values(model) || return nothing
    names = [name(v) for v in all_variables(model)]
    return Dict(
        "objective" => objective_value(model),
        "variables" => Dict(n => value(v) for (n, v) in zip(names, all_variables(model)) if n != ""),
    )
end

function run_notebook(path)
    space = Module(gensym())
    Core.eval(space, :(using Base; include_string(m, s) = Base.include_string(m, s)))
    notebook = basename(path)[1:end-6]
    haskey(PRELOAD, notebook) && Core.eval(space, PRELOAD[notebook])
    results = Dict{String,Any}()
    for (index, cell) in enumerate(JSON3.read(read(path, String)).cells)
        cell.cell_type == "code" || continue
        lines = split(cell.source isa AbstractString ? cell.source : join(cell.source), "\n")
        code = join(clean.(lines), "\n")
        entry = Dict{String,Any}()
        try
            entry["value"] = plain(redirect_stdout(() -> Base.include_string(space, code), devnull))
        catch err
            entry["error"] = first(sprint(showerror, err), 200)
        end
        for n in Base.invokelatest(names, space; all = true)
            Base.invokelatest(isdefined, space, n) || continue
            object = Base.invokelatest(getglobal, space, n)
            n in (:result1, :result2) && (entry[string(n)] = Base.invokelatest(plain, object))
            object isa Model && try
                entry["model_$n"] = Base.invokelatest(solved, object)
            catch
            end
        end
        results[string(index - 1)] = entry
    end
    return results
end

upstream, output = ARGS
all_results = Dict{String,Any}()
for file in sort(readdir(upstream))
    endswith(file, ".ipynb") || continue
    file in SKIPPED && continue
    println(stderr, file)
    all_results[file[1:end-6]] = Base.invokelatest(run_notebook, joinpath(upstream, file))
end
write(output, JSON3.write(all_results))
