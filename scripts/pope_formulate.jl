# Generate the original FONCs without path counting, pilots, or solving.
include(joinpath(@__DIR__, "estimate.jl"))
using SHA

function pope_formulate(modelpath, out)
    modelpath = abspath(modelpath)
    isdir(out) && !isempty(readdir(out)) && error("Use a fresh formulation directory")
    started = time()
    m = Base.include(@__MODULE__, modelpath)
    b = formulate(m)
    mkpath(out)
    expressions = MK.expressions(b.F)
    degrees = MK.degrees(b.F)
    open(joinpath(out, "equations.txt"), "w") do io
        println(io, "Unknown order: ", b.vars)
        println(io, "Parameter labels: ", m.parameters)
        println(io, "Half-SSE objective: ", b.objective)
        println(io, "Original recurrence constraints:")
        for (i, equation) in enumerate(MK.expressions(b.phi))
            println(io, "g", i, " = ", equation, " = 0")
        end
        println(io, "Unreduced Lagrange FONCs:")
        for (i, equation) in enumerate(expressions)
            println(io, "F", i, " = ", equation, " = 0")
        end
    end
    save_toml(joinpath(out, "preflight.toml"), Dict(
        "stage" => "formulation_only", "solver_started" => false,
        "model_sha256" => bytes2hex(sha256(read(modelpath))),
        "measurements" => m.y, "weights" => b.weights,
        "parameter_labels" => m.parameters, "order" => m.order,
        "variables" => length(b.vars), "equations" => length(expressions),
        "recurrence_constraints" => length(b.lam),
        "variable_order" => string.(b.vars), "equation_degrees" => degrees,
        "total_degree_product" => string(prod(BigInt.(degrees))),
        "degree_note" => "Product is not an isolated-root count; inspect zero/dependent equations and components.",
        "path_counts" => "not requested; structure analysis comes next",
        "formulation_seconds" => time() - started))
    b
end

if abspath(PROGRAM_FILE) == @__FILE__
    length(ARGS) == 2 || error("Usage: pope_formulate.jl MODEL.jl OUTPUT")
    pope_formulate(ARGS[1], ARGS[2])
end
