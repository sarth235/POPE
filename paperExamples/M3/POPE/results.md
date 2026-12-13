# M3, N10_snr0

| it | number of equations | number of variables | maximum degree of the equations in system | time taken by solve_final (s) | globally optimum/best 1/2 SSE | global optimum guaranteed (Yes/No) |
|---|---|---|---|---|---|---|
| 1 | 1 | 2 | rational 18 / 18 | 4.875 | 0.053617887529944 | Yes |
| 2 | 1 | 3 | 74 | 60.904 | 0.053617887529944 | Yes |
| 3 | 3 | 2 | 72 | 30.538 | 0.053617887529944 | Yes |

All times are observed wall-clock seconds. The first approach includes common preparation and interpreter discovery. Each subsequent clock begins at the previous verification checkpoint, including planning, implementation, diagnostics and execution through verifier exit. The clock starts with input staging after the initial protocol read. Shared publication and tracker preparation are excluded. Each final process includes a separate verifier. One objective is counted in each formulation; row 3 includes two interior critical equations. Candidate-search code is shared and rerun for each method.

- **1. Projected objective with exact Bernstein bounds**. End-to-end 231.37 s. Python. Full-SSE gap 4.70682e-11. [Method](iteration_01/methodology.md), [certificate](iteration_01/certificate.json), [verifier](iteration_01/verify.py), [timing](iteration_01/timing.json).
- **2. Affine distance bounds on trajectory rays**. End-to-end 233.28 s. Python. Full-SSE gap 5.02082e-11. [Method](iteration_02/methodology.md), [certificate](iteration_02/certificate.json), [verifier](iteration_02/verify.py), [timing](iteration_02/timing.json).
- **3. Critical-point exclusion on compact chart faces**. End-to-end 252.07 s. Python. Full-SSE gap 4.18382e-11. [Method](iteration_03/methodology.md), [certificate](iteration_03/certificate.json), [verifier](iteration_03/verify.py), [timing](iteration_03/timing.json).

Best witnessed half-SSE 0.0536178875299441 (iteration 1). a=-8.27127022756, b=-1.25670806715. Fitted z[0:10] = [0.03268581093693286, 0.27523132398805605, -0.041076522285895714, -0.34588542518911264, 0.05162119692729328, -0.007704134890186377, -0.06487277461464591, -0.546262097716313, 0.08152613919685252, -0.012167257073355043]. Exact witness fractions and counts are in each result.json. Full-SSE tolerance 6.275098385e-11. Parameter uniqueness untested.

Inputs and prior exposure: [input.md](input.md). [Structural analysis](structure.md).
