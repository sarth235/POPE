using HomotopyContinuation, LinearAlgebra, TOML
const MK = HomotopyContinuation.ModelKit

function save_toml(path, data)
    tmp = path * ".tmp"
    open(io -> TOML.print(io, data), tmp, "w")
    mv(tmp, path; force=true)
end

function formulate(m)
    n, N, l = m.order, length(m.y), length(m.parameters)
    n >= 0 && N > n && l > 0 || error("Require N > order >= 0 and at least one parameter")
    all(isfinite, m.y) || error("Measurements must be finite")
    length(unique(m.parameters)) == l || error("Parameter names must be unique")
    hasproperty(m, :bounds) && error("Bounds require boundary analysis; the equality engine cannot ignore them")
    w = hasproperty(m, :weights) ? m.weights : ones(N)
    length(w) == N && all(x -> isfinite(x) && x > 0, w) || error("Weights must be finite, positive, and match data")
    z = [MK.Variable(:z, i) for i in 1:N]
    p = [MK.Variable(:theta, i) for i in 1:l]
    phi = MK.Expression[]
    for k in 1:N-n
        r = Base.invokelatest(m.phi, z[k:k+n], p)
        append!(phi, r isa AbstractVector ? r : [r])
    end
    lam = [MK.Variable(:lambda, i) for i in eachindex(phi)]
    objective = sum(w[i]*(z[i]-m.y[i])^2/2 for i in 1:N)
    lagrangian = objective + sum(lam .* phi)
    vars = vcat(z, p, lam)
    equations = vcat(vec(MK.differentiate(lagrangian, vcat(z,p))), phi)
    F = System(equations; variables=vars)
    MK.degrees(F) # Reject non-polynomial expressions before solving.
    (F=F, phi=System(phi; variables=vars), z=z, p=p, lam=lam,
     vars=vars, objective=objective, weights=w)
end
