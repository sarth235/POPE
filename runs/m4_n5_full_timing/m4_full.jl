# Table 4. One process, M4 N=5, SNR 0 dB. Run with time_run.py.
include(joinpath(@__DIR__, "..", "..", "scripts","console_homotopy.jl"))
using Random
const seed = UInt32(73129)
const model = joinpath(@__DIR__, "..", "..", "paperExamples", "M4")
names,y,e,v,g,order=read_console_foncs(joinpath(model,"foncs_N5_snr0.txt"),5)
@assert order==4 && length(e)==10
F=System(e;variables=v)
println("Julia ",VERSION," HC ",pkgversion(HC),", seed ",seed,", threads ",Threads.nthreads())
function checkreal(z)
    x = real.(z)
    all(isfinite,z) && all(abs.(imag.(z)) .<= 1e-8 .* (1 .+ abs.(x))) || return Inf
    res = maximum(abs,F(x))
    res<=1e-7 && maximum(abs,g(x))<=1e-7 || return Inf
    cost=sum(abs2,x[1:5].-y)/2
    println("verified ", x, " residual=",res," half-SSE=",cost)
    cost
end
function isolated(F)
    n=0
    best=Inf
    paths=solve(F;start_system=:polyhedral,seed,iterator_only=true,
        show_progress=false,tracker_options=TrackerOptions(max_steps=10000))
    for p in paths
        n+=1
        println("path ",n," ",p.return_code)
        HC.is_success(p) && (best=min(best,checkreal(solution(p))))
    end
    println("isolated paths=",n," best half-SSE=",best)
    best
end
t1=@elapsed best0=isolated(F)
println("isolated stage seconds=",t1); flush(stdout)
t2=@elapsed N=HC.numerical_irreducible_decomposition(F;seed,threading=false,show_progress=false)
println("decomposition seconds=",t2); println(N); flush(stdout)
function sample(F,N)
    sets=HC.witness_sets(N;only_irreducible=false)
    best=Inf
    for d in sort(collect(keys(sets)))
        for W in sets[d]
            println("witness set dim=",d," degree=",degree(W)," irreducible=",HC.is_irreducible(W))
            for z in solutions(W)
                println("original witness max imaginary=",maximum(abs,imag.(z))," residual=",maximum(abs,F(z)))
                best=min(best,checkreal(z))
            end
        end
        d>0 || continue
        Random.seed!(seed)
        L=HC.rand_subspace(length(v);codim=d,affine=true,real=true)
        Wreal=HC.witness_set(F,L;show_progress=false,threading=false,seed)
        println("real slice codimension=",d," degree=",degree(Wreal))
        for z in solutions(Wreal)
            best=min(best,checkreal(z))
        end
    end
    best
end
t3=@elapsed best=sample(F,N)
println("real slicing and verification seconds=",t3)
println("best half-SSE=",best)
@assert best < 1e-15 && isapprox(best0,1.7668007999950304;atol=1e-10)
