# POPE: structure-first polynomial parameter estimation

## Invocation and scope

- Start with `Use POPE` or `@POPE`. Supply the model, measurements, objective and restrictions inline or as files.
- Example — `Use POPE with data y = [4, 3, 2, 1] and model z[k+1] = a*z[k]. Fit a and z[0] by least squares.`
- Read and follow the [experiment loop](SERIAL_SEARCH.md) and [certification rules](NUMERICAL_OPTIMALITY.md).
- Keep session settings unless instructed otherwise. If the agent is unavailable, say so and follow these steps here.

## Serial methodology-search campaign (default)

- Run **three distinct strategies in sequence** unless instructed otherwise. Complete all three even after an early certificate.
- Fix the problem and tolerances across attempts. Set no wall-clock limits.
- Learn from earlier attempts in this run. Compute and verify each candidate and certificate independently.
- Refine promising methods. If blocked, record the obstacle, count the attempt as unresolved and move on.

## 1. Freeze the input

- Use the requested folder or create `runs/POPE_<case>_<unique-id>/`. Separate datasets and write UTF-8 text.
- Save the original data, model, supplied first-order necessary conditions (FONCs) and [tolerances](numerical_tolerances.json).
- Record sources, hashes, indexing, units and numeric interpretation in `input.md`. Preserve input precision.
- State the defaults used. Assume unrestricted real parameters, unit weights and all outputs fitted, including initial values.
- Honor supplied constraints, weights and known values. Treat generation settings as metadata. Ask only about essential ambiguities.
- Save a machine-readable model. Inspect executable inputs before use.
- For Julia, follow [the model example](../examples/m1.jl) for `name`, `order`, `parameters`, `y`, `phi(window, parameters)` and optional `weights`.

## 2. Inspect the problem and decide whether to use the supplied FONCs

- Before solving, record the objective, constraints, variable order, counts and degrees in `structure.md`.
- Look for linear blocks, sparsity, factors, symmetries, rank conditions and identifiable parameter combinations.
- Explain why you use all, some or none of the FONCs. Check ordering, scaling and multipliers against the original problem. Report discrepancies.
  - Weighted SSE — `J = sum_i w_i (z_i - y_i)^2` subject to `g(z, theta) = 0`.
  - Example Lagrangian — `L = J/2 + lambda' g`.
- Optionally run `julia scripts/pope_formulate.jl MODEL.jl RUN/formulation` from the package root with a fresh output folder.
  - The [helper](../scripts/pope_formulate.jl) writes `equations.txt` and `preflight.toml` without solving. Keep supplied FONCs separate.
  - It uses half-SSE and orders outputs, parameters, then multipliers. Use another formulation for bounds or fixed variables.

## 3. Choose and document the mathematical route

- Choose a reduction or bound suited to the equations. Consider recurrence substitution, variable projection or elimination.
- In `transformations.md`, record assumptions, variable changes, sizes, degrees and reconstruction maps.
- Retain all admissible branches. Check singularities, boundaries, positive-dimensional components and limits at infinity.
  - Before dividing, handle the case where the denominator vanishes. Check rank loss when eliminating variables.
- Reject spurious roots. Prove added bounds preserve the optimum.
- Never solve the full FONCs with any backend or launch historical baselines.
- Never use homotopy on full, reduced, eliminated or renamed FONCs, even for pilots, fallbacks or checks.
- Justify any non-FONC homotopy and establish coverage separately.

## 4. Always script and execute the final solve

- Write the final formulation in `system`. Provide one command covering preparation, all branches, reconstruction and verification.
- Save inputs, intermediate files, dependencies, versions, precision, tolerances and seeds. Never hard-code results.
- Locate Python and use `julia` on PATH as needed.
- **Sturm isolation** — Use `solve_final.py`. Save the exact polynomial, root counts and intervals. Check multiplicities, endpoints and cost ordering.
- **Non-FONC homotopy** — Use `solve_final.jl` with HomotopyContinuation.jl. Log real candidates, residuals, failed or singular paths and coverage.
- **Other methods** — Default to `solve_final.py` for linear algebra, interval bounds or semidefinite relaxations.
- Run the solver. Save checkpoints, command, stdout, stderr and exit status.
- Record final-process time separately from total time, including failures and retries.

## 5. Verify the original problem

- Run a separate verifier from the final solver. Reconstruct each real candidate and check original constraints, domains and full weighted SSE.
- Save costs, feasibility decisions and tolerances in `candidate_costs.json` or `candidate_costs.toml`.
- Use the [certification rules](NUMERICAL_OPTIMALITY.md) to compare the global lower bound `L` and feasible upper bound `U` against tolerance `T`. Include numerical uncertainty.
  - **Global (exact)** requires an exact proof.
  - **Global within numerical tolerance** requires proven feasibility, conservative bounds and `0 <= U - L <= T`.
  - **Not certain** applies when feasibility or the gap remains unresolved.
- **Near-zero fit** — With positive weights, zero is a global lower bound. A verified feasible upper bound `U <= T` suffices. Preserve the actual SSE.

## 6. Deliver and preserve evidence

- Update [the seven-column table](SERIAL_SEARCH.md#results) in `results.md` after each attempt. Report half-SSE there and full SSE separately.
- Save solution counts, degrees, timings and status in `solutions.md`, `result.json` and `results.json`.
- In `report.md`, give parameters, initial outputs, trajectory, SSE, residuals, bounds, gap and threshold. Address uniqueness and identifiability separately.
- In `evidence.md`, link derivations, scripts, logs and proof or obstruction. End with the actual route. Mention FONCs only if used.
  - Example — Original problem → Recurrence substitution → Univariate reduction → Python Sturm isolation → Reconstruction and verification → Global optimum.

## Independent paper experiments

- Give every method identical inputs and supplied FONCs. Use only these inputs, the workflow and generic tools.
- Preserve prior runs and agent instructions. Never consult archived solutions, scripts, reductions, proofs or logs during a search.
- Disclose prior exposure. Claim a blind run only if there was none.
- Document common budgets and preparation time. Charge extra derivations to the relevant attempt.
- Compare methods and perform shared checks after the blind run.
