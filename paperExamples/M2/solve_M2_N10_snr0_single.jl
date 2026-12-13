# Dedicated M2, N10_snr0: ONE homotopy run, no repeats or automatic retries.
const M2_SEED = UInt32(73129)  # <<< CHANGE THE SEED HERE
# No wall-clock time limit. Stop manually if needed.
const M2_MAX_STEPS = 10_000   # Maximum tracker steps per path.
const M2_PROGRESS_EVERY = 1   # Print every returned path.

# Reuse only the existing sparse FONC reader; including this file runs no solve.
include(joinpath(@__DIR__, "..", "..", "scripts", "console_homotopy.jl"))
using TOML
# Local workaround for HomotopyContinuation 2.22.4 on 64-bit Windows.
# solve!(BinomialSystemSolver) uses MPZ.set_si! on Int64 HNF entries,
# but GMP signed-long arguments are Clong == Int32 on Windows.
# The copies are redundant: hnf!(H_big,U_big,A) rebuilds BOTH matrices.
# Preserve the existing solver algorithm, omitting only the unsafe copies.
# This changes only the current Julia process, not the installed package.
if Sys.iswindows() && sizeof(Clong) < sizeof(Int) && Base.pkgversion(HC) == v"2.22.4"
    @eval HC begin
        function solve!(BSS::BinomialSystemSolver)
            try
                hnf!(BSS.H, BSS.U, BSS.A)
                solve!(BSS, BSS.H, BSS.U)
                if !validate_result(BSS)
                    hnf!(BSS.H_big, BSS.U_big, BSS.A)
                    solve!(BSS, BSS.H_big, BSS.U_big)
                end
            catch e
                isa(e, OverflowError) || rethrow(e)
                hnf!(BSS.H_big, BSS.U_big, BSS.A)
                solve!(BSS, BSS.H_big, BSS.U_big)
            end
            BSS.X
        end
    end
    println("Applied local HomotopyContinuation 2.22.4 Windows GMP conversion workaround.")
end

function run_m2_snr0(; check_only=false)
    input = joinpath(@__DIR__, "foncs_N10_snr0.txt")
    names, y, equations, variables, constraints, order = read_console_foncs(input, 10)
    @assert order == 2 && length(names) == 21
    @assert names[11:13] == ["a", "b", "d"]
    full = System(equations; variables)
    @assert all(isfinite, full(ones(21)))
    if check_only
        println("CHECK PASSED: M2 N10_snr0, 21 variables/equations, 8 constraints; seed=$M2_SEED. No homotopy run launched.")
        return
    end

    output = mktempdir(@__DIR__; prefix="homotopy_M2_N10_snr0_single_", cleanup=false)
    # Julia String/open/print write UTF-8 text without platform code-page conversion.
    write(joinpath(output, "foncs_N10_snr0.txt"), read(input, String))
    write(joinpath(output, "model.txt"), read(joinpath(@__DIR__, "model.txt"), String))
    write(joinpath(output, "solver_snapshot.jl"), read(@__FILE__, String))
    settings = Dict("seed"=>Int(M2_SEED), "time_limit"=>"none",
        "max_steps"=>M2_MAX_STEPS, "start_system"=>"polyhedral", "julia_version"=>string(VERSION),
        "homotopycontinuation_version"=>string(Base.pkgversion(HC)),
        "real_tol"=>1e-8, "fonc_tol"=>1e-7, "constraint_tol"=>1e-7, "merge_tol"=>1e-7,
        "case"=>"M2 N10_snr0", "repeats"=>1)
    open(io -> TOML.print(io, settings), joinpath(output,"settings.toml"), "w")
    println("Output folder: $output")
    log = open(joinpath(output,"run.log"),"w")
    paths_log = open(joinpath(output,"paths.csv"),"w")
    candidates_log = open(joinpath(output,"candidates_as_found.csv"),"w")
    println(paths_log,"path_number,return_code,successful")
    extra_headers = ["FullSSE","HalfSSE","MaxFONCResidual","MaxConstraintResidual"]
    println(candidates_log,join(vcat(names,extra_headers),',')); flush(candidates_log)
    function say(message)
        println(message); flush(stdout); println(log,message); flush(log)
    end
    candidates = Tuple{Float64,Vector{Float64},Float64,Float64}[]
    tracked = successful = accepted = 0
    status = "running"
    phase = "constructing homotopy iterator"
    started = time_ns()
    elapsed() = (time_ns()-started)/1e9
    try
        say("M2 N10_snr0 | ONE run | seed=$M2_SEED | polyhedral | 21 unreduced FONCs")
        paths = solve(full; start_system=:polyhedral, seed=M2_SEED,
            iterator_only=true, show_progress=true,
            tracker_options=TrackerOptions(max_steps=M2_MAX_STEPS))
        state = nothing
        while true
            phase = "requesting path result $(tracked+1)"
            next = isnothing(state) ? iterate(paths) : iterate(paths,state)
            if isnothing(next)
                status = "iterator_exhausted"; break
            end
            path,state = next
            tracked += 1
            ok = HC.is_success(path)
            code = hasproperty(path,:return_code) ? string(path.return_code) : "unavailable"
            println(paths_log,join((tracked,code,ok),',')); flush(paths_log)
            say("Path $tracked | return_code=$code | successful=$ok")
            say(sprint(show, MIME"text/plain"(), path; context=:limit=>false))
            if tracked == 1 || tracked % M2_PROGRESS_EVERY == 0
                say("$(round(elapsed();digits=2)) s | $tracked returned paths | $successful successful | $(length(candidates)) distinct verified candidates")
            end
            ok || continue
            successful += 1
            phase = "verifying successful path $tracked"
            raw = solution(path); x = real.(raw)
            all(isfinite,raw) && all(abs.(imag.(raw)) .<= 1e-8 .* (1 .+ abs.(x))) || continue
            fonc_res = maximum(abs,full(x))
            constraint_res = maximum(abs,constraints(x))
            fonc_res <= 1e-7 && constraint_res <= 1e-7 || continue
            cost = sum(abs2,x[1:10].-y)
            isfinite(cost) || continue
            accepted += 1
            say("Verified real candidate | full SSE=$cost | half SSE=$(cost/2) | FONC residual=$fonc_res | constraint residual=$constraint_res")
            say(join(("$(names[i])=$(x[i])" for i in eachindex(names)), "\n"))
            duplicate = any(candidates) do item
                point = item[2]
                all(abs.(point.-x) .<= 1e-7 .* (1 .+ max.(abs.(point),abs.(x))))
            end
            if !duplicate
                push!(candidates,(cost,Float64.(x),fonc_res,constraint_res))
                println(candidates_log,join(vcat(x,[cost,cost/2,fonc_res,constraint_res]),','))
                flush(candidates_log)
            end
        end
    catch err
        bt = catch_backtrace()
        status = err isa InterruptException ? "interrupted" : "solver_error"
        open(joinpath(output,"error.txt"),"w") do io
            println(io,"Phase: $phase\nReturned paths before exception: $tracked\nSeed: $M2_SEED")
            showerror(io,err,bt); println(io)
        end
        say("$status during $phase: $(sprint(showerror,err))")
        say(sprint(showerror,err,bt))
        say("Full exception and stack trace also saved in error.txt")
    finally
        seconds = elapsed()
        close(paths_log); close(candidates_log)
        sort!(candidates;by=first)
        open(joinpath(output,"candidates.csv"),"w") do io
            println(io,join(vcat(names,extra_headers),','))
            for (cost,x,fr,cr) in candidates
                println(io,join(vcat(x,[cost,cost/2,fr,cr]),','))
            end
        end
        summary = Dict("status"=>status,"phase_at_exit"=>phase,"seed"=>Int(M2_SEED),
            "solver_seconds"=>seconds,"paths_returned"=>tracked,"paths_successful"=>successful,
            "paths_unsuccessful"=>tracked-successful,"verified_real_before_deduplication"=>accepted,
            "distinct_verified_candidates"=>length(candidates),
            "global_optimality_established"=>false,
            "candidate_classification"=>"Numerically feasible FONC stationary candidates; local minima not certified.")
        if !isempty(candidates)
            summary["best_full_sse"] = candidates[1][1]
            summary["best_half_sse"] = candidates[1][1]/2
            say("Best FULL SSE = $(candidates[1][1]); HALF SSE = $(candidates[1][1]/2)")
        end
        open(io -> TOML.print(io,summary),joinpath(output,"summary.toml"),"w")
        say("Finished: $status | $(round(seconds;digits=3)) s | $tracked returned paths, $successful successful")
        say("Saved $(length(candidates)) distinct candidates, sorted by full SSE, in candidates.csv")
        say("Iterator exhaustion alone does not certify globality or local minimality.")
        say("Output folder: $output")
        close(log)
    end
    return output
end

# --check validates input and dependencies only; ordinary execution performs ONE run.
if abspath(PROGRAM_FILE) == @__FILE__
    all(arg -> arg == "--check",ARGS) || error("Only optional argument: --check")
    run_m2_snr0(;check_only="--check" in ARGS)
end
