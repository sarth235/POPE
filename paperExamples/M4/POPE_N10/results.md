# Experiment B | M4, N10_snr0

| it | number of equations | number of variables | maximum degree of the equations in system | time taken by solve_final (s) | globally optimum/best 1/2 SSE | global optimum guaranteed (Yes/No) |
|---|---|---|---|---|---|---|
| 1 | 1 | 4 | rational 12/12 | 1.906 | 0.3437081537473 | Yes |
| 2 | 1 | 4 | 12 | 15.497 | 0.3437081537473 | Yes |
| 3 | 3 | 10 | 5 | 14.234 | 0.3437081537473 | Yes |

1. Projected distance and box bounds ([report](iteration_01/report.md), [certificate evidence](iteration_01/result.json)).

2. Homogeneous determinant and Bernstein subdivision ([report](iteration_02/report.md), [certificate evidence](iteration_02/result.json)).

3. Hankel rank-constrained fit and ball separation ([report](iteration_03/report.md), [certificate evidence](iteration_03/result.json)).

Lowest verified feasible witness from iteration 1. Full SSE 0.687416307494677. Parameters [-0.03691367241857556, 10.791067239638483, 9.392583553683233, 12.4301258312524]. Fitted trajectory [0.7683676204740648, -0.283527677961689, -0.625391613001052, 0.7826291984971715, 0.1103161372568009, -0.9569955616575408, 0.8029687704482263, 0.407688972999352, 1.0324233899859645, 0.0076645977599072]. Objective tolerance applies to full SSE. Input freezing precedes per-strategy timings. No supplied FONCs used. Uniqueness and total stationary count unknown.

[Campaign journal and failure timing](journal.md). Iteration 3 counts the two enforced pivot-chart minors and the objective. The full rank description has six minors. Iteration 2 counts the simplex determinant sign objective (total degree 12 in four free coordinates). Each certificate covers the entire feasible set.
