# Numerical optimality

## Fix the scale

- Use the same frozen [tolerances](numerical_tolerances.json) for all methods. Keep solver settings separate.
- Use the original measurements `y`, fitted outputs `z`, positive weights `w` and original units.
- Compute full weighted SSE as `J = sum_i w_i (z_i - y_i)^2`.
- Fix the data energy `S = sum_i w_i y_i^2`.
- Set `T = objective_gap_atol + objective_gap_rtol * S`.
- Report `J/2` in the comparison. If testing on that scale, halve both bounds and `T` as well.

## Check feasibility

- For each original polynomial `g_j = sum_alpha c_alpha x^alpha`, compute `B_j = sum_alpha abs(c_alpha x^alpha)`.
- Require `abs(g_j) <= feasibility_atol + feasibility_rtol * B_j` for equalities.
- Apply the same limit to positive inequality violations. Check bounds, domains and excluded denominators separately.
- Save raw residuals and scales. Small residuals alone cannot establish an exactly feasible point.

## Certify the objective

- Establish a global lower bound `L` and feasible upper bound `U`. Include evaluation uncertainty in both.
- For positive weights, `L = 0` is valid. A verified feasible fit with `U <= T` can settle the gap directly.
- Otherwise tighten the bound or cover all candidates, exceptions, boundaries and limits. Justify the cost ordering.
- Keep the actual cost, even near zero. Local convergence, path completion or agreement alone cannot certify a minimum.

## Assign a status

- **Global (exact)** requires an exact proof.
- **Global within numerical tolerance** requires original feasibility and justified bounds satisfying `0 <= U - L <= T`.
  - For a numerical benchmark, label any reliance on approximate feasibility explicitly.
  - For **POPE**, prove feasibility and conservative bounds using exact reconstruction, intervals or another rigorous argument.
- **Not certain** applies whenever the required evidence is missing. Report the remaining gap or obstruction.

## Save the evidence

- Record policy ID, tolerances, `S`, residuals, scales, feasibility evidence, `L`, `U`, gap, `T` and proof basis.
- For automated checks, call [`assess`](../scripts/numerical_optimality.py) with the frozen `policy_path`.
- Verify the original domains, scales and bounds before passing them to the helper.
- Set `exact_zero_proof` and `complete_system_proof` only when proved. Default both to false.
- In binary benchmark tables, map either global status to `Global`. Retain the qualification and gap separately.
- Recheck historical evidence before changing any status. Mark reassessment of the first M3 POPE run as retrospective.
