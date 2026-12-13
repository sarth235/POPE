# Supervise one Julia worker per case, so repeats of that case share compiled code.
function sweep_worker(folder, options, N, snr_db, output, events)
    include(joinpath(@__DIR__, "console_homotopy.jl"))
    function report_repeat(run, seconds, tracked, status)
        open(events, "a") do io
            println(io, join((run, seconds, tracked, status, time()), ','))
        end
    end
    Base.invokelatest() do
        console_homotopy(folder, N, snr_db, options;
            output_folder=output, on_repeat=report_repeat, batch=true)
    end
end

function supervise_case(entry, output, N, snr_db, options)
    key = "N$(N)_" * (snr_db == Inf ? "clean" : "snr$(Int(snr_db))")
    println("\n=== $key ===")
    events, event_io = mktemp()
    close(event_io)
    command = `$(Base.julia_cmd()) --startup-file=no $entry --worker $N $snr_db $output $events`
    stats = Tuple{Float64,Union{Int,Nothing},String}[]
    checkpoint = time()
    worker = nothing
    status = "worker_error"
    try
        worker = run(pipeline(command; stdout, stderr); wait=false)
        while true
            running = process_running(worker)
            for line in Iterators.drop(readlines(events), length(stats))
                fields = split(line, ',')
                length(fields) == 5 || break
                _, seconds, tracked, outcome, finished = fields
                checkpoint = parse(Float64, finished)
                push!(stats, (parse(Float64, seconds), parse(Int, tracked), String(outcome)))
            end
            timed_out = any(stat -> stat[3] == "timeout", stats)
            if !running
                status = timed_out ? "timeout" :
                    success(worker) && length(stats) == options.repeats ?
                        (all(stat -> stat[3] == "completed", stats) ? "completed" : "solver_error") :
                        "worker_error"
                break
            end
            elapsed = time() - checkpoint
            if elapsed >= options.seconds
                if length(stats) < options.repeats && !timed_out
                    push!(stats, (elapsed, nothing, "timeout"))
                end
                status = "timeout"
                break
            end
            sleep(0.25)
        end
    finally
        if worker !== nothing && process_running(worker)
            kill(worker)
            wait(worker)
        end
        rm(events; force=true)
    end
    timeout_run = findfirst(stat -> stat[3] == "timeout", stats)
    warm_average = options.repeats > 1 && length(stats) == options.repeats &&
        all(stat -> stat[3] == "completed", @view(stats[2:end])) ?
        sum(first, @view(stats[2:end])) / (options.repeats - 1) : ""
    candidate_csv = "homotopy_$key.csv"
    has_candidates = isfile(joinpath(output, candidate_csv))
    println("$key: $status", timeout_run === nothing ? "" : " on repeat $timeout_run; rerun later")
    values = Any[key, status, something(timeout_run, ""), has_candidates ? candidate_csv : ""]
    for run in 1:options.repeats
        if run <= length(stats)
            seconds, tracked, outcome = stats[run]
            append!(values, (seconds, something(tracked, ""), outcome))
        else
            append!(values, ("", "", "not_run"))
        end
    end
    return join(push!(values, warm_average), ',')
end

function homotopy_sweep(entry, options, lengths, snrs)
    folder = dirname(entry)
    if !isempty(ARGS) && first(ARGS) == "--worker"
        _, n, snr, output, events = ARGS
        sweep_worker(folder, options, parse(Int, n), parse(Float64, snr), output, events)
        return
    end
    isempty(ARGS) || error("Edit the sweep settings at the top of $entry.")
    options.repeats >= 1 && isfinite(options.seconds) && options.seconds > 0 ||
        error("Choose a positive repeat count and finite positive time limit.")
    all(n -> n in (5, 10), lengths) && all(snr -> snr in (0, 30, Inf), snrs) ||
        error("Choose N=5 or 10 and SNR=0, 30, or Inf.")
    output = mktempdir(folder; prefix="homotopy_batch_", cleanup=false)
    summary = joinpath(output, "summary.csv")
    println("Batch output: $output")
    columns = ["Run$(run)_$metric" for run in 1:options.repeats
        for metric in ("Seconds", "PathsTracked", "Status")]
    open(summary, "w") do io
        println(io, join(vcat(["Case", "Status", "TimeoutRun", "CandidateCSV"],
            columns, ["WarmAverageSeconds"]), ','))
        flush(io)
        for N in lengths, snr_db in snrs
            println(io, supervise_case(entry, output, N, snr_db, options))
            flush(io)
        end
    end
    println("Saved $summary")
end
