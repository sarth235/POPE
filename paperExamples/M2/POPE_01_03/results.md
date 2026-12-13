# Experiment D | M2, N10_snr0

| it | number of equations | number of variables | maximum degree of the equations in system | time taken by solve_final (s) | globally optimum/best 1/2 SSE | global optimum guaranteed (Yes/No) |
|---|---|---|---|---|---|---|
| 1 | 1 | 5 | 218 | 2.186 | 0.272974039231661 | No |
| 2 | 9 | 13 | 3 | 1.844 | 0.272974039231655 | No |
| 3 | 6 | 10 | 5 | 2.243 | 0.272974039231655 | No |

Each timer covers strategy investigation, implementation, execution, validation and the iteration report. Shared input copying, comparison assembly and PDF publication are excluded. Python launch-to-exit includes the separate verifier. No preset time limit.

1. [Forward shooting](iteration_01/report.md), 140.681 s end to end. The degree-218 objective is nonconvex. The universal lower bound of zero leaves a positive gap. Next, retain intermediate states to lower the polynomial degree.

2. [Simultaneous constrained fit and Lagrangian dual](iteration_02/report.md), 36.934 s end to end. Every nonzero constant multiplier gives an unbounded Lagrangian and the zero multiplier gives lower bound zero. Next, eliminate parameters to obtain a trajectory-only lower bound.

3. [Trajectory minors and interval exclusion](iteration_03/report.md), 56.004 s end to end. Exact interval exclusion gives full-SSE lower bound 0.0017371093647738. A point satisfying the relaxed minor has full SSE below 0.074615, so even an exact one-minor relaxation cannot certify the incumbent.
