# M1 | measured outputs [4, 3, 2, 1]

| it | number of equations | number of variables | maximum degree of the equations in system | time taken by solve_final (s) | globally optimum/best 1/2 SSE | global optimum guaranteed (Yes/No) |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 7 | 0.2840 | 0.0743413351256292 | Yes |
| 2 | 1 | 1 | rational: numerator 6 / denominator 6 | 0.4084 | 0.0743413353064519 | Yes |
| 3 | 1 | 1 | 1 (objective); indexed inequality affine in bound | 0.2776 | 0.0743413351256293 | Yes |

Python exact rational arithmetic. Costs are feasible upper bounds. Global certification uses the frozen full-SSE threshold of 3.001e-9. Strategy times include investigation through verification. Shared setup and tracker preparation are outside the solver-process times.

**1. Amplitude projection and Descartes isolation**. Full-SSE gap 4.819e-23. End-to-end 140.54 s. [System](iteration_01/system) | [Certificate](iteration_01/certificate.json) | [Verifier](iteration_01/verify.py) | [Execution log](iteration_01/executions.json).

**2. Rational Bernstein branch and bound**. Full-SSE gap 7.174e-10. End-to-end 102.80 s. [System](iteration_02/system) | [Certificate](iteration_02/certificate.json) | [Verifier](iteration_02/verify.py) | [Execution log](iteration_02/executions.json).

**3. Polynomial lower-bound certificate by square completion**. Full-SSE gap 3.751e-10. End-to-end 32.86 s. [System](iteration_03/system) | [Certificate](iteration_03/certificate.json) | [Verifier](iteration_03/verify.py) | [Execution log](iteration_03/executions.json).

Lowest verified witness from iteration 1. Fitted a = 0.676358519883. Trajectory 4.115490334360, 2.783546951140, 1.882675695897, 1.273363747096. Full SSE 0.148682670251258. All original residuals exactly zero.
