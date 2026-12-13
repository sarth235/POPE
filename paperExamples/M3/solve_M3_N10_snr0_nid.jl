# Table 3, M3 with ten observations at 0 dB. Run from any directory.
# julia solve_M3_N10_snr0_nid.jl [--check | --test-m4] [--seed=73129] [--slices=3]
include(joinpath(@__DIR__, "..", "..", "scripts", "console_homotopy.jl"))
include(joinpath(@__DIR__, "m3_windows_gmp_workaround.jl"))
using Random

function run_nid(args)
    check = "--check" in args
    test = "--test-m4" in args
    check && test && error("Use either --check or --test-m4.")
    seed, slices = UInt32(73129), 3
    for a in args
        if startswith(a, "--seed=")
            seed = parse(UInt32, split(a, '=')[2])
        elseif startswith(a, "--slices=")
            slices = parse(Int, split(a, '=')[2])
        elseif !(a in ("--check", "--test-m4"))
            error("Unknown option $a")
        end
    end
    slices >= 1 || error("Provide at least one real slice.")
    model, n, order = test ? ("M4",5,4) : ("M3",10,1)
    input = joinpath(dirname(@__DIR__), model, "foncs_N$(n)_snr0.txt")
    names,y,eqs,vars,g,k = read_console_foncs(input,n)
    F = System(eqs; variables=vars)
    m = length(names)
    @assert k == order && m == (test ? 10 : 21) && length(y) == n
    @assert length(g(ones(m))) == n-order && all(isfinite,F(ones(m)))
    @assert names[1:n] == ["z$i" for i in 1:n]
    info = "$model N=$n SNR=0dB | $m full FONCs | $(n-order) constraints | seed=$(Int(seed)) | slices=$slices | Julia $VERSION | HC $(pkgversion(HC)) | $(Threads.nthreads()) threads"
    println(info)
    check && return println("M3 input check passed. No solve started.")

    out = mktempdir(@__DIR__; prefix="nid_$(model)_N$(n)_snr0_",cleanup=false)
    println("Output folder: ",out)
    cp(input,joinpath(out,basename(input)))
    cp(@__FILE__,joinpath(out,"solver_snapshot.jl"))
    open(joinpath(out,"run.log"),"w") do log
        function say(msg)
            println(msg); flush(stdout)
            println(log,msg); flush(log)
        end
        say(info)
        say("Computing a numerical irreducible decomposition with no dimension supplied.")
        start = time_ns()
        seconds() = round((time_ns()-start)/1e9;digits=3)
        threads = Threads.nthreads()>1
        tracker = TrackerOptions(max_steps=10_000)
        try
            N = HC.numerical_irreducible_decomposition(F;seed,threading=threads,
                tracker_options=tracker,show_progress=!test)
            isnothing(N) && error("Decomposition did not return a result.")
            say("Decomposition elapsed $(seconds()) s, including compilation.")
            say(sprint(show,MIME"text/plain"(),N))
            sets = HC.witness_sets(N;only_irreducible=false)
            isempty(sets) && error("No witness sets returned. Inconclusive.")
            best = Dict{Int,Float64}()
            rng = MersenneTwister(seed)
            tasks = Tuple{Int,Int,HC.WitnessSet}[]
            open(joinpath(out,"samples.csv"),"w") do csv
                println(csv,join(["dimension","set","slice","point","max_imag","complex_residual",
                    "verified_real","real_residual","constraint_residual","half_SSE",
                    names...,("imag_" .* names)...],','))
                function record(W,d,id,s)
                    count = 0
                    for (i,z) in enumerate(solutions(W))
                        x = real.(z)
                        imax = maximum(abs,imag.(z))
                        cr = maximum(abs,F(z))
                        r = maximum(abs,F(x))
                        gr = maximum(abs,g(x))
                        cost = sum(abs2,x[1:n] .- y)/2
                        ok = all(isfinite,z) && all(abs.(imag.(z)) .<= 1e-8 .* (1 .+ abs.(x))) &&
                             r <= 1e-7 && gr <= 1e-7 && isfinite(cost)
                        if ok
                            best[d] = min(get(best,d,Inf),cost)
                            count += 1
                        end
                        println(csv,join((d,id,s,i,imax,cr,ok,r,gr,ok ? cost : "",x...,imag.(z)...),','))
                    end
                    flush(csv)
                    say("dimension=$d set=$id slice=$s points=$(degree(W)) verified_real=$count")
                end
                # Save original witnesses before moving any slice. Never solve a dense
                # randomly augmented M3 system from scratch just to change slices.
                for d in sort(collect(keys(sets));rev=true)
                    for (id,W) in enumerate(sets[d])
                        say("dimension=$d set=$id degree=$(degree(W)) irreducible=$(HC.is_irreducible(W))")
                        record(W,d,id,0)
                        d > 0 && degree(W)>0 && push!(tasks,(d,id,W))
                    end
                end
                for (d,id,W) in tasks, s in 1:slices
                    Random.seed!(rand(rng,UInt32))
                    L = HC.rand_subspace(m;codim=d,real=true,affine=true)
                    moved = HC.witness_set(W,L;seed=rand(rng,UInt32),threading=threads,
                        tracker_options=tracker,show_progress=false)
                    degree(moved)==degree(W) || say("Warning: slice $s returned $(degree(moved)) of $(degree(W)) points.")
                    record(moved,d,id,s)
                end
            end
            isempty(tasks) && say("No positive-dimensional witness points returned.")
            for d in sort(collect(keys(best)))
                say("Dimension $d best sampled real half-SSE = $(best[d])")
            end
            isempty(best) && say("No verified real samples returned.")
            if test
                @assert get(best,3,Inf)<1e-15 && isapprox(get(best,0,Inf),1.7668007999950304;atol=1e-8)
                say("M4 regression passed.")
            end
            say("Finished in $(seconds()) s. Sampling is not a certificate of global optimality or completeness.")
        catch err
            say("Incomplete after $(seconds()) s. " * sprint(showerror,err))
            rethrow()
        end
    end
end
run_nid(ARGS)
