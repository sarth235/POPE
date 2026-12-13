# Run this file with Julia to repeat the ten-measurement comparison at 0 dB.
# To retry selected cases, narrow these tuples (keep the comma for one item).
const LENGTHS = (10,)
const SNRS_DB = (0,)  # Inf = clean
const OPTIONS = (
    repeats = 5,
    seconds = 3600.0,       # Hard wall-time limit per repeat
    verbose = false,
    save_csv = true,
    seed = 73129,
    seed_step = 1,          # Set to 0 to repeat the same seed
    start = :polyhedral,    # :polyhedral, :total_degree, :multihomogeneous
    max_steps = 10_000,
    progress_every = 25,
    real_tol = 1e-8,
    fonc_tol = 1e-7,
    constraint_tol = 1e-7,
    merge_tol = 1e-7,
)

include(joinpath(@__DIR__, "..", "..", "scripts", "run_homotopy_sweep.jl"))
homotopy_sweep(abspath(@__FILE__), OPTIONS, LENGTHS, SNRS_DB)
