# Run time_m1_homotopy.py to measure this solve including Julia process startup.
using Printf
using HomotopyContinuation

function classical_loop()
    y = [4, 3, 2, 1]
    @var a z[1:4] l[1:3]
    # Lagrangian: half-SSE + sum(l[k] * (z[k+1] - a*z[k])).
    equations = [
        -sum(l .* z[1:3]),
        z[1] - y[1] - a*l[1],
        z[2] - y[2] + l[1] - a*l[2],
        z[3] - y[3] + l[2] - a*l[3],
        z[4] - y[4] + l[3],
        (z[2:4] .- a .* z[1:3])...,
    ]
    F = System(equations; variables=[a; z; l])
    paths = solve(F; start_system=:polyhedral, seed=UInt32(73129),
                  iterator_only=true, threading=false, show_progress=false)
    tracked = successful = accepted = 0
    best_half_sse = Inf
    best_point = Float64[]
    for path in paths
        tracked += 1
        HomotopyContinuation.is_success(path) || continue
        successful += 1
        point = solution(path)
        x = real.(point)
        all(isfinite, point) || continue
        all(abs.(imag.(point)) .<= 1e-8 .* (1 .+ abs.(x))) || continue
        maximum(abs, F(x)) <= 1e-7 || continue
        accepted += 1
        half_sse = sum(abs2, x[2:5] .- y) / 2
        if half_sse < best_half_sse
            best_half_sse, best_point = half_sse, x
        end
    end
    isempty(best_point) && error("No verified real FONC candidate in $tracked paths.")
    return (; tracked, successful, accepted, best_half_sse, best_point)
end

result = classical_loop()
println("Paths: $(result.tracked) tracked, $(result.successful) successful, ",
        "$(result.accepted) accepted real endpoints")
@printf("Lowest verified half-SSE: %.15g | a: %.12g\n",
        result.best_half_sse, result.best_point[1])
println("Fitted trajectory: ", result.best_point[2:5])
