# Table 2 · Experiments and computational evidence

[Overview and replay instructions](README.md) · [CSV](table2.csv)

[M1](#m1) · [M2](#m2) · [M3](#m3) · [M4-N10](#m4-n10) · [M4-N5](#m4-n5)

The recorded times are in seconds. Use **System** for the equations, **Solver** for the implementation and **Solutions** for the computed fit. The verifier may be shared by multiple iterations. **Record** opens the machine-readable result.

## M1

Four observations [4, 3, 2, 1]. Each iteration certified a minimum within tolerance.

[Inputs](paperExamples/M1/POPE/input.md) · [POPE results](paperExamples/M1/POPE/results.md) · [Model](paperExamples/M1/POPE/model.txt) · [Measurements](paperExamples/M1/POPE/model.json)

| Iteration | Solver (s) | Elapsed (s) | Formulation | Code | Output | Verification |
| --- | ---: | ---: | --- | --- | --- | --- |
| 1 | 0.2840 | 140.54 | [System](paperExamples/M1/POPE/iteration_01/system) · [Method](paperExamples/M1/POPE/iteration_01/methodology.md) | [Solver](paperExamples/M1/POPE/iteration_01/solve_final.py) | [Solutions](paperExamples/M1/POPE/iteration_01/solutions.md) · [Record](paperExamples/M1/POPE/iteration_01/result.json) | [Verifier](paperExamples/M1/POPE/iteration_01/verify.py) |
| 2 | 0.4084 | 102.80 | [System](paperExamples/M1/POPE/iteration_02/system) · [Method](paperExamples/M1/POPE/iteration_02/methodology.md) | [Solver](paperExamples/M1/POPE/iteration_02/solve_final.py) | [Solutions](paperExamples/M1/POPE/iteration_02/solutions.md) · [Record](paperExamples/M1/POPE/iteration_02/result.json) | [Verifier](paperExamples/M1/POPE/iteration_02/verify.py) |
| 3 | 0.2776 | 32.86 | [System](paperExamples/M1/POPE/iteration_03/system) · [Method](paperExamples/M1/POPE/iteration_03/methodology.md) | [Solver](paperExamples/M1/POPE/iteration_03/solve_final.py) | [Solutions](paperExamples/M1/POPE/iteration_03/solutions.md) · [Record](paperExamples/M1/POPE/iteration_03/result.json) | [Verifier](paperExamples/M1/POPE/iteration_03/verify.py) |

**Classical loop · 32.89 s**  
[Entry point](paperExamples/M1/classical/time_m1_homotopy.py) · [Julia equations](paperExamples/M1/classical/time_m1_homotopy.jl)

The 32.89 s value is transcribed from Table 2. A separate raw timing record was unavailable. The Python wrapper times Julia from launch to exit.

## M2

Iterations 1–3 used the first campaign. Iterations 4–6 continued with the same measurements. Only iteration 6 closed the gap within tolerance. The [box verifier](paperExamples/M2/POPE_04_06/verify_boxes.py) checks the bound in iterations 5 and 6.

[Inputs](paperExamples/M2/POPE_01_03/input.md) · [POPE 1–3](paperExamples/M2/POPE_01_03/results.md) · [POPE 4–6](paperExamples/M2/POPE_04_06/results.md) · [Model](paperExamples/M2/POPE_01_03/model.txt) · [Measurements](paperExamples/M2/POPE_01_03/datasets.mat)

| Iteration | Solver (s) | Elapsed (s) | Formulation | Code | Output | Verification |
| --- | ---: | ---: | --- | --- | --- | --- |
| 1 | 2.186 | 140.68 | [System](paperExamples/M2/POPE_01_03/iteration_01/system) · [Method](paperExamples/M2/POPE_01_03/iteration_01/methodology.md) | [Solver](paperExamples/M2/POPE_01_03/iteration_01/solve_final.py) | [Solutions](paperExamples/M2/POPE_01_03/iteration_01/solutions.md) · [Record](paperExamples/M2/POPE_01_03/iteration_01/result.json) | [Verifier](paperExamples/M2/POPE_01_03/verify.py) |
| 2 | 1.844 | 36.93 | [System](paperExamples/M2/POPE_01_03/iteration_02/system) · [Method](paperExamples/M2/POPE_01_03/iteration_02/methodology.md) | [Solver](paperExamples/M2/POPE_01_03/iteration_02/solve_final.py) | [Solutions](paperExamples/M2/POPE_01_03/iteration_02/solutions.md) · [Record](paperExamples/M2/POPE_01_03/iteration_02/result.json) | [Verifier](paperExamples/M2/POPE_01_03/verify.py) |
| 3 | 2.243 | 56.00 | [System](paperExamples/M2/POPE_01_03/iteration_03/system) · [Method](paperExamples/M2/POPE_01_03/iteration_03/methodology.md) | [Solver](paperExamples/M2/POPE_01_03/iteration_03/solve_final.py) | [Solutions](paperExamples/M2/POPE_01_03/iteration_03/solutions.md) · [Record](paperExamples/M2/POPE_01_03/iteration_03/result.json) | [Verifier](paperExamples/M2/POPE_01_03/verify.py) |
| 4 | 2.946 | 139.82 | [System](paperExamples/M2/POPE_04_06/iteration_04/system) · [Method](paperExamples/M2/POPE_04_06/iteration_04/methodology.md) | [Solver](paperExamples/M2/POPE_04_06/iteration_04/solve_final.py) | [Solutions](paperExamples/M2/POPE_04_06/iteration_04/solutions.md) · [Record](paperExamples/M2/POPE_04_06/iteration_04/result.json) | [Verifier](paperExamples/M2/POPE_04_06/verify.py) |
| 5 | 3.526 | 167.67 | [System](paperExamples/M2/POPE_04_06/iteration_05/system) · [Method](paperExamples/M2/POPE_04_06/iteration_05/methodology.md) | [Solver](paperExamples/M2/POPE_04_06/iteration_05/solve_final.py) | [Solutions](paperExamples/M2/POPE_04_06/iteration_05/solutions.md) · [Record](paperExamples/M2/POPE_04_06/iteration_05/result.json) | [Verifier](paperExamples/M2/POPE_04_06/verify.py) · [Bound](paperExamples/M2/POPE_04_06/verify_boxes.py) |
| 6 | 105.424 | 645.73 | [System](paperExamples/M2/POPE_04_06/iteration_06/system) · [Method](paperExamples/M2/POPE_04_06/iteration_06/methodology.md) | [Solver](paperExamples/M2/POPE_04_06/iteration_06/solve_final.py) | [Solutions](paperExamples/M2/POPE_04_06/iteration_06/solutions.md) · [Record](paperExamples/M2/POPE_04_06/iteration_06/result.json) | [Verifier](paperExamples/M2/POPE_04_06/verify.py) · [Bound](paperExamples/M2/POPE_04_06/verify_boxes.py) |

**Classical loop · 1148.29 s**  
[Entry point](paperExamples/M2/solve_M2_N10_snr0_single.jl) · [FONCs](paperExamples/M2/foncs_N10_snr0.txt) · [Results](paperExamples/M2/classical/candidates.csv) · [Timing](paperExamples/M2/classical/summary.toml)

The Julia solver timer covers the 68,322-path run. See the [settings](paperExamples/M2/classical/settings.toml).

## M3

Ten observations at 0 dB. All three iterations certified the same minimum within tolerance using different lower bounds.

[Inputs](paperExamples/M3/POPE/input.md) · [POPE results](paperExamples/M3/POPE/results.md) · [Model](paperExamples/M3/POPE/model.txt) · [Measurements](paperExamples/M3/POPE/datasets.mat)

| Iteration | Solver (s) | Elapsed (s) | Formulation | Code | Output | Verification |
| --- | ---: | ---: | --- | --- | --- | --- |
| 1 | 4.875 | 231.37 | [System](paperExamples/M3/POPE/iteration_01/system) · [Method](paperExamples/M3/POPE/iteration_01/methodology.md) | [Solver](paperExamples/M3/POPE/iteration_01/solve_final.py) | [Solutions](paperExamples/M3/POPE/iteration_01/solutions.md) · [Record](paperExamples/M3/POPE/iteration_01/result.json) | [Verifier](paperExamples/M3/POPE/iteration_01/verify.py) |
| 2 | 60.904 | 233.28 | [System](paperExamples/M3/POPE/iteration_02/system) · [Method](paperExamples/M3/POPE/iteration_02/methodology.md) | [Solver](paperExamples/M3/POPE/iteration_02/solve_final.py) | [Solutions](paperExamples/M3/POPE/iteration_02/solutions.md) · [Record](paperExamples/M3/POPE/iteration_02/result.json) | [Verifier](paperExamples/M3/POPE/iteration_02/verify.py) |
| 3 | 30.538 | 252.07 | [System](paperExamples/M3/POPE/iteration_03/system) · [Method](paperExamples/M3/POPE/iteration_03/methodology.md) | [Solver](paperExamples/M3/POPE/iteration_03/solve_final.py) | [Solutions](paperExamples/M3/POPE/iteration_03/solutions.md) · [Record](paperExamples/M3/POPE/iteration_03/result.json) | [Verifier](paperExamples/M3/POPE/iteration_03/verify.py) |

**Classical loop · 11099.10 s**  
[Entry point](paperExamples/M3/solve_M3_N10_snr0_single.jl) · [FONCs](paperExamples/M3/foncs_N10_snr0.txt) · [Results](paperExamples/M3/classical/candidates.csv) · [Timing](paperExamples/M3/classical/summary.toml)

The Julia solver timer covers 890,568 paths. The separate [witness search](paperExamples/M3/solve_M3_N10_snr0_nid.jl) is outside the tabulated time. Its [startup log](paperExamples/M3/classical/witness-startup.log) does not establish a duration or completion.

## M4-N10

Ten observations at 0 dB. Each iteration certified the fit within tolerance.

[Inputs](paperExamples/M4/POPE_N10/input.md) · [POPE results](paperExamples/M4/POPE_N10/results.md) · [Model](paperExamples/M4/POPE_N10/input/model.txt) · [Measurements](paperExamples/M4/POPE_N10/input/datasets.mat)

| Iteration | Solver (s) | Elapsed (s) | Formulation | Code | Output | Verification |
| --- | ---: | ---: | --- | --- | --- | --- |
| 1 | 1.906 | 81.02 | [System](paperExamples/M4/POPE_N10/iteration_01/system) · [Method](paperExamples/M4/POPE_N10/iteration_01/methodology.md) | [Solver](paperExamples/M4/POPE_N10/iteration_01/solve_final.py) | [Solutions](paperExamples/M4/POPE_N10/iteration_01/solutions.md) · [Record](paperExamples/M4/POPE_N10/iteration_01/result.json) | [Verifier](paperExamples/M4/POPE_N10/verify.py) |
| 2 | 15.497 | 96.02 | [System](paperExamples/M4/POPE_N10/iteration_02/system) · [Method](paperExamples/M4/POPE_N10/iteration_02/methodology.md) | [Solver](paperExamples/M4/POPE_N10/iteration_02/solve_final.py) | [Solutions](paperExamples/M4/POPE_N10/iteration_02/solutions.md) · [Record](paperExamples/M4/POPE_N10/iteration_02/result.json) | [Verifier](paperExamples/M4/POPE_N10/verify.py) |
| 3 | 14.234 | 56.40 | [System](paperExamples/M4/POPE_N10/iteration_03/system) · [Method](paperExamples/M4/POPE_N10/iteration_03/methodology.md) | [Solver](paperExamples/M4/POPE_N10/iteration_03/solve_final.py) | [Solutions](paperExamples/M4/POPE_N10/iteration_03/solutions.md) · [Record](paperExamples/M4/POPE_N10/iteration_03/result.json) | [Verifier](paperExamples/M4/POPE_N10/verify.py) |

**Classical loop · 60.71 s**  
[Entry point](paperExamples/M4/run_homotopy_sweep.jl) · [FONCs](paperExamples/M4/foncs_N10_snr0.txt) · [Results](paperExamples/M4/classical_N10/homotopy_N10_snr0.csv) · [Timing](paperExamples/M4/classical_N10/summary.csv)

The launcher is restricted to this dataset. Table 2 uses Run3_Seconds, the first completed repeat in the same Julia worker. The first two repeats failed. The candidate file pools repeats.

## M4-N5

Five observations at 0 dB. All three iterations obtained exact fits. The classical comparison includes the witness search.

[Inputs](paperExamples/M4/POPE_N5/input.md) · [POPE results](paperExamples/M4/POPE_N5/results.md) · [Model](paperExamples/M4/POPE_N5/model.txt) · [Measurements](paperExamples/M4/POPE_N5/datasets.mat)

| Iteration | Solver (s) | Elapsed (s) | Formulation | Code | Output | Verification |
| --- | ---: | ---: | --- | --- | --- | --- |
| 1 | 0.4684 | 172.12 | [System](paperExamples/M4/POPE_N5/iteration_01/system) · [Method](paperExamples/M4/POPE_N5/iteration_01/methodology.md) | [Solver](paperExamples/M4/POPE_N5/iteration_01/solve_final.py) | [Solutions](paperExamples/M4/POPE_N5/iteration_01/solutions.md) · [Record](paperExamples/M4/POPE_N5/iteration_01/result.json) | [Verifier](paperExamples/M4/POPE_N5/verify.py) |
| 2 | 0.6458 | 40.56 | [System](paperExamples/M4/POPE_N5/iteration_02/system) · [Method](paperExamples/M4/POPE_N5/iteration_02/methodology.md) | [Solver](paperExamples/M4/POPE_N5/iteration_02/solve_final.py) | [Solutions](paperExamples/M4/POPE_N5/iteration_02/solutions.md) · [Record](paperExamples/M4/POPE_N5/iteration_02/result.json) | [Verifier](paperExamples/M4/POPE_N5/verify.py) |
| 3 | 0.4484 | 58.65 | [System](paperExamples/M4/POPE_N5/iteration_03/system) · [Method](paperExamples/M4/POPE_N5/iteration_03/methodology.md) | [Solver](paperExamples/M4/POPE_N5/iteration_03/solve_final.py) | [Solutions](paperExamples/M4/POPE_N5/iteration_03/solutions.md) · [Record](paperExamples/M4/POPE_N5/iteration_03/result.json) | [Verifier](paperExamples/M4/POPE_N5/iteration_03/verify.py) |

**Classical loop · 149.62 s**  
[Entry point](runs/m4_n5_full_timing/time_run.py) · [FONCs](paperExamples/M4/foncs_N5_snr0.txt) · [Results](runs/m4_n5_full_timing/measured_fbti7ysi/run.log) · [Timing](runs/m4_n5_full_timing/measured_fbti7ysi/timing.txt)

The [Julia script](runs/m4_n5_full_timing/m4_full.jl) searches for isolated points and witness sets. The process time of 149.618160 s includes verification. The wrapper accepts the Julia executable as an argument.
