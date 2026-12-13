# Experiment using the same sparse polynomial input as MATLAB.
using HomotopyContinuation

const HC = HomotopyContinuation

function read_console_foncs(filename, N)
    lines = readlines(filename)
    names = split(lines[2])
    n, order = parse.(Int, split(lines[3]))
    n == N && 0 <= order < N || error("Invalid FONC header")
    y = parse.(Float64, split(lines[4]))
    length(y) == N && all(isfinite, y) || error("Invalid measurement row")
    variables = HC.Variable.(Symbol.(names))
    equations = [HC.Expression(0) for _ in names]
    seen = falses(length(names))
    for line in lines[5:end]
        fields = split(line)
        length(fields) == length(names) + 2 || error("Invalid polynomial term width")
        index = parse(Int, fields[1])
        coefficient = parse(Float64, fields[2])
        exponents = parse.(Int, fields[3:end])
        term = HC.Expression(coefficient)
        for (variable, exponent) in zip(variables, exponents)
            exponent == 0 || (term *= variable^exponent)
        end
        equations[index] += term
        seen[index] = true
    end
    all(seen) || error("Missing polynomial equation")
    constraints = System(equations[end-(N-order)+1:end]; variables)
    return names, y, equations, variables, constraints, order
end

function console_homotopy(folder, N, snr_db, options;
    output_folder=folder, on_repeat=(args...)->nothing, batch=false)
    N in (5, 10) && snr_db in (0, 30, Inf) || error("Choose N=5 or 10 and SNR=0, 30, or Inf.")
    options.repeats >= 1 && options.seconds > 0 || error("Choose positive repeats and seconds.")
    options.start in (:polyhedral, :total_degree, :multihomogeneous) || error("Unknown start system.")
    condition = snr_db == Inf ? "clean" : "snr$(Int(snr_db))"
    key = "N$(N)_$condition"
    names, y, equations, variables, constraints, order =
        read_console_foncs(joinpath(folder, "foncs_$key.txt"), N)
    full = System(equations; variables)
    if options.start == :multihomogeneous
        p = length(variables) - N - (N-order)
        target = System(equations; variable_groups=[variables[1:N], variables[N+1:N+p], variables[N+p+1:end]])
    else
        target = full
    end
    start = options.start == :multihomogeneous ? :total_degree : options.start
    println("$(basename(folder)) $key | $(length(names)) unreduced FONCs | $(options.start)")
    if basename(folder) == "M4" && N == 5
        println("M4 N=5 admits a continuum of exact fits. Finite candidates cannot enumerate it.")
    end
    candidates = Tuple{Float64,Vector{Float64}}[]
    run_stats = Tuple{Float64,Int}[]
    warm_complete = true
    for run in 1:options.repeats
        seed = options.seed + (run-1)*options.seed_step
        started = time_ns()
        elapsed() = (time_ns()-started)/1e9
        status = "path iterator exhausted"
        tracked = successful = accepted = 0
        try
            paths = solve(target; start_system=start, seed=UInt32(seed),
                iterator_only=true, show_progress=false,
                tracker_options=TrackerOptions(max_steps=options.max_steps))
            state = nothing
            while elapsed() < options.seconds
                next = isnothing(state) ? iterate(paths) : iterate(paths, state)
                isnothing(next) && break
                path, state = next
                tracked += 1
                if options.verbose && (tracked == 1 || tracked % options.progress_every == 0)
                    println("  run $run, paths tracked $tracked, elapsed ", round(elapsed(); digits=2), " s")
                end
                HC.is_success(path) || continue
                successful += 1
                candidate = solution(path)
                x = real.(candidate)
                all(isfinite, candidate) &&
                    all(abs.(imag.(candidate)) .<= options.real_tol .* (1 .+ abs.(x))) || continue
                maximum(abs, full(x)) <= options.fonc_tol || continue
                maximum(abs, constraints(x)) <= options.constraint_tol || continue
                cost = sum(abs2, x[1:N] .- y)
                isfinite(cost) || continue
                accepted += 1
                duplicate = any(candidates) do (_, point)
                    all(abs.(point .- x) .<= options.merge_tol .* (1 .+ max.(abs.(point), abs.(x))))
                end
                duplicate || push!(candidates, (cost, x))
            end
            elapsed() >= options.seconds && (status = "time target reached; partial results")
        catch err
            err isa InterruptException && rethrow()
            status = "solver error: " * sprint(showerror, err)
        end
        seconds = elapsed()
        push!(run_stats, (seconds, tracked))
        outcome = seconds >= options.seconds ? "timeout" :
            status == "path iterator exhausted" ? "completed" : "solver_error"
        run > 1 && outcome != "completed" && (warm_complete = false)
        on_repeat(run, seconds, tracked, outcome)
        println("Run $run/$(options.repeats) | seed $seed | $(round(seconds; digits=3)) s | $status",
            " | $tracked tracked, $successful successful, $accepted verified real")
        batch && outcome == "timeout" && break
    end
    println("\n$(length(candidates)) distinct verified real FONC candidates (numerical, possibly incomplete)")
    println("Columns: ", join(names, ' '), " | full SSE")
    sort!(candidates; by=first)
    for (cost, point) in candidates
        println(join(point, ' '), " | ", cost)
    end
    if options.save_csv && !isempty(candidates)
        filename = joinpath(output_folder, "homotopy_$key.csv")
        run_headers = ["Run$(run)_$metric" for run in eachindex(run_stats)
            for metric in ("Seconds", "PathsTracked")]
        headers = vcat(["Runs", "Equations", "Variables", "MaxPolynomialDegree"], run_headers, ["SSE"])
        metadata = (options.repeats, length(equations), length(variables),
            maximum(HC.ModelKit.degrees(full)))
        run_values = join(Iterators.flatten(run_stats), ',')
        warm_average = batch && warm_complete && length(run_stats) == options.repeats && options.repeats > 1 ?
            sum(first, @view(run_stats[2:end])) / (options.repeats - 1) : missing
        open(filename, "w") do io
            println(io, join(names, ','), ',', join(headers, ','), batch ? ",WarmAverageSeconds" : "")
            for (cost, point) in candidates
                print(io, join(point, ','), ',', join(metadata, ','), ',', run_values, ',', cost)
                batch && print(io, ',', ismissing(warm_average) ? "" : warm_average)
                println(io)
            end
        end
        println("Saved ", filename)
    end
end
