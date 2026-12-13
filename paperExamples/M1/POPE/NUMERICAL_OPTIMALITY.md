# Shared numerical optimality policy

This policy applies equally to POPE, Julia/HomotopyContinuation, MacaulayLab,
and any other methodology. The single source of tolerance values is
`agent/numerical_tolerances.json`. Freeze a copy with each evaluated run.
These are evaluation tolerances, not solver convergence, rank, clustering or
path-tracking settings. Do not tune them separately by method or after viewing
a case's result. This policy was adopted after the first M3 POPE run; its
reassessment must be identified as retrospective.

For the original full weighted SSE J = sum_i w_i (z_i-y_i)^2, use
S = sum_i w_i y_i^2 and objective tolerance
T = objective_gap_atol + objective_gap_rtol * S.
Use the same original measurements, weights, units and S for every method.
Do not substitute half-SSE, a reduced objective, or fitted-output energy.

Evaluate every original constraint and explicit domain restriction. For a
polynomial constraint g_j = sum_alpha c_alpha x^alpha in the frozen input
representation, use B_j = sum_alpha abs(c_alpha x^alpha). Require
abs(g_j) <= feasibility_atol + feasibility_rtol * B_j. Apply this to equality
residuals and positive inequality violations; check bounds and excluded
denominators separately. Retain raw residuals and scales. Numerical feasibility
is an acceptance test, not proof of a nearby exactly feasible point.

Report **Global within numerical tolerance** when original feasibility passes
and a justified global lower bound L and feasible objective upper bound U
satisfy 0 <= U-L <= T. Include evaluation uncertainty in conservative bounds.
For positive-weight SSE, L=0 is always available, so an independently verified
feasible near-zero fit with U<=T needs no exhaustive stationary-point search.
An approximate feasible witness supports a numerical classification only;
describe it as a rigorous gap certificate only if exact reconstruction,
interval verification, or another argument establishes an actual feasible
witness and conservative U. A small constraint residual alone is insufficient.

For positive-cost fits not close to zero, require a valid tighter lower bound
or complete relevant candidate/exceptional/boundary/infinity analysis with
reliable objective ordering. Local convergence, path completion, or agreement
between methods alone does not prove global optimality. Without sufficient
evidence use **Not certain**. Preserve **Global (exact)** for exact proofs.

Save policy ID, values, input scale, residuals/scales, L, U, gap, threshold,
feasibility evidence, and assessment basis. Keep exact_zero_proof and
complete_system_proof false unless actually established; numerical optimality
does not imply either flag. For two-valued benchmark tables, map both exact
and numerical global status to Global, retaining the qualification and gap in
separate fields. Never promote old records without checking their evidence.

`scripts/numerical_optimality.py` supplies the common bound/feasibility decision
for method-independent evaluation. Callers remain responsible for verifying
the original problem and supplying justified bounds, domains and scales.
