# POPE experiment loop

- Run **three distinct strategies in sequence** unless instructed otherwise. Complete all three even after an early certificate.
- Fix the inputs, feasible set, objective and [evaluation policy](NUMERICAL_OPTIMALITY.md) across attempts.
- Create `iteration_01/`, `iteration_02/` and `iteration_03/` in the [run folder](POPE.md).
- Set no wall-clock limits. Monitor progress without requesting time extensions.

## For each strategy

- **Start the clock** before investigating the method.
- **Choose a method.** Change the reduction, projection, bound or proof.
  - Changing only the seed, precision, starting point or software does not count.
- **Implement the method.** Use earlier insights from this run. Compute and verify your own candidate and certificate.
- **Run the solver.** Save checkpoints. Diagnose failures and refine the method while a justified next step remains.
- **Check the evidence.** Finish the attempt when certified. If blocked, record the obstacle and mark the attempt unresolved.
- **Log the outcome.** Update `results.md` and record the next choice and rationale in `journal.md`.
- **Continue.** An unresolved attempt counts. Never retry an unchanged failure or fall back to a FONC homotopy.

## Before execution

- Write `methodology.md` with the derivation, references, coverage limits and differences from prior methods.
- Write the final equations or indexed definitions in a plain-text file named `system`.
- Specify fixed coefficients, domains, objective, ordered unknowns, auxiliaries, branch conditions, exceptions and reconstruction.
- For optimization, include inequalities and matrix sizes.
- Use `solve_final.py` by default. Use `solve_final.jl` for justified non-FONC homotopy, even after Python preparation.
- Record interpreter and dependency versions, precision, solver settings and seeds. Never hard-code results.

## Timing

- Log the command, backend, stdout, stderr, exit status, checkpoints and failures.
- Treat polling intervals and algorithmic limits as diagnostics. Neither sets a campaign deadline.
- Measure `solve_final_seconds` from launch to exit, including startup, compilation, solving, reconstruction and verification.
- Report total iteration time separately. Include investigation, derivation, implementation, retries, failures and verification.
- Record numerical time including failed runs. Include token counts only when available.
- Identify failures, interruptions and timeouts. Mark missing values `unavailable`.

## Results

- Append one row to `results.md` per attempt, including failures. Use only that attempt's results.

| it | number of equations | number of variables | maximum degree of the equations in system | time taken by solve_final (s) | globally optimum/best 1/2 SSE | global optimum guaranteed (Yes/No) |
|---|---|---|---|---|---|---|

- Enter **Yes** only for an exact proof or a rigorous POPE gap certificate. **No** means this attempt left optimality unproved.
- Link the certificate and executed verifier. Track the best feasible fit separately with its source iteration.
- Save method, backend, timing scope, status, proof basis, counts and links beside the table and in `results.json`.
- In `solutions.md` and `result.json`, separate isolated complex roots found, distinct feasible real candidates and the total.
- Explain deduplication and completeness. Use `unknown` for an unproved total and `infinite` only with evidence of a continuum.

## Counts and degrees

- Identify the final formulation counted in the table. Record original, final and per-branch counts in `system`.
- Count scalar equations and actual unknowns. For optimization, count one objective expression and list inequalities separately.
- Compute total degree in the final unknowns. Treat data as constants. Include the objective in the maximum when counted.
- Record each expression's degree and each branch maximum in `system`, `result.json` and `results.json`.
- Give numerator and denominator degrees separately for ratios, alongside any polynomial maximum.
- Document denominator clearing and exceptions. Label nonpolynomial expressions.
- For matrix inequalities, give dimensions and entry degrees. Count determinants only if solved explicitly.

## Independent comparisons

- Give each method identical inputs and supplied FONCs. Freeze reusable improvements before evaluation.
- State common budgets and whether input preparation is timed. Charge extra derivations to the method that needs them.
- Keep competing outputs, comparisons and independent verification outside the blind run.

## References

- [Karpathy, autoresearch](https://github.com/karpathy/autoresearch)
- [Piga and Forgione, ASIA](https://github.com/dariopi/ASIA)
