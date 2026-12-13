# POPE · Problem-Oriented Parameter Estimation

Companion code and results for **Globally Optimal Parameter Estimation for Polynomial Difference Equations**, by Sarthak De and Bart De Moor.

[Download the POPE skill](downloads/pope-skill.zip) · [Download the project agent](downloads/pope-agent.zip) · [Browse all 23 rows of Table 2](EXPERIMENTS.md) · [Machine-readable table](table2.csv)

## Find an experiment

The archive covers the five numerical experiments in Section 3. Each row links to the formulations, solvers, verification code, solutions and recorded timings used in the paper.

| Section | Model | Measurements | POPE iterations | Best reported half-SSE |
| --- | --- | ---: | ---: | ---: |
| 3.1 | [M1 · Linear first order](EXPERIMENTS.md#m1) | 4 | 3 | 0.0743 |
| 3.2 | [M2 · Quadratic second order](EXPERIMENTS.md#m2) | 10 | 6 | 0.2730 |
| 3.3 | [M3 · Implicit quadratic first order](EXPERIMENTS.md#m3) | 10 | 3 | 0.0536 |
| 3.4 | [M4 · Linear fourth order](EXPERIMENTS.md#m4-n10) | 10 | 3 | 0.3437 |
| 3.4 | [M4 · Linear fourth order](EXPERIMENTS.md#m4-n5) | 5 | 3 | 0 |

For example, M2 iteration 6 has a [system](paperExamples/M2/POPE_04_06/iteration_06/system), [solver](paperExamples/M2/POPE_04_06/iteration_06/solve_final.py), [solutions](paperExamples/M2/POPE_04_06/iteration_06/solutions.md), [feasibility verifier](paperExamples/M2/POPE_04_06/verify.py), [bound verifier](paperExamples/M2/POPE_04_06/verify_boxes.py) and [proof](paperExamples/M2/POPE_04_06/iteration_06/proof.md). The file named `system` is plain text.

## Use POPE on a new problem

Choose one package. Both include the workflow and numerical policy without the archived experiments. On GitHub, use **Download raw file** on the ZIP page.

- **Skill** · Extract [pope-skill.zip](downloads/pope-skill.zip) into your project's `.agents/skills/` directory so that `.agents/skills/pope/SKILL.md` exists.
- **Project agent** · Extract [pope-agent.zip](downloads/pope-agent.zip) at the root of your project, including the hidden `.codex` directory. The [agent definition](.codex/agents/POPE.toml) and [workflow](agent/POPE.md) are also in this repository.

### Run POPE in Codex

Open the project in Codex and start a fresh chat. With the project agent installed, paste this prompt for M1 from Section 3.1.

```text
Use POPE with data y = [4, 3, 2, 1] and model z[k+1] = a*z[k] for k = 0, 1, 2.
Estimate a and z[0] over the reals by minimizing the sum of squared errors between y and z over all four measurements.
```

If you installed the skill, replace `Use POPE` with `$pope`. For your own problem, substitute your data and model, specify which parameters and initial outputs to fit, and include any constraints or weights.

### Supply the model and data as files

For M2 from Section 3.2, open the repository root in Codex and paste the following prompt. The paths point to the three inputs saved for the first three iterations. If you downloaded only the agent or skill, copy the [model](paperExamples/M2/POPE_01_03/model.txt), [measurements](paperExamples/M2/POPE_01_03/datasets.mat) and [first-order necessary conditions](paperExamples/M2/POPE_01_03/foncs_N10_snr0.txt) into the same relative paths in your project.

```text
Use POPE to solve M2 for the N10_snr0 dataset.
Model: paperExamples/M2/POPE_01_03/model.txt
Data: paperExamples/M2/POPE_01_03/datasets.mat, field N10_snr0
Supplied FONCs: paperExamples/M2/POPE_01_03/foncs_N10_snr0.txt
Fit all three coefficients and all ten outputs, including both initial outputs, by least squares. Treat the generating values as metadata only. Use only these inputs and the POPE workflow. Save the results in a fresh run directory.
```

The [default protocol](agent/SERIAL_SEARCH.md) runs three distinct strategies in sequence. For M2, the authors requested three more attempts after the first three left a gap between the lower and upper bounds.

## Check a stored result

Use Python 3.11 or newer with assertions enabled. Run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python replay.py M1 1
python replay.py M4-N5 3
```

The first command below checks the M2 iteration 6 candidate and the saved bound. The second runs the M1 iteration 1 solver and saves its working copy in a new directory.

```sh
python replay.py M2 6
python replay.py M1 1 --solve --output my-m1-result
```

The case names are `M1`, `M2`, `M3`, `M4-N10` and `M4-N5`. The [replay helper](replay.py) works in a temporary copy by default because several original scripts write results during verification. Read the recorded status for each attempt. In particular, M2 iterations 1–5 left a gap. Some checks, including M2's box verification and M3's polynomial bounds, can take appreciable time.

The [classical comparisons](EXPERIMENTS.md) use Julia and HomotopyContinuation.jl separately from the POPE workflow. The M2, M3 and five-measurement M4 records identify Julia 1.13.3 and HomotopyContinuation.jl 2.22.4. Timings are those of the recorded runs. The solver and elapsed columns have different scopes.

## Archive scope

All 18 POPE final solvers and their verification code are preserved. Each MAT file contains just the measurement vector for its case, with the original binary64 values. Input checksums cover these packaged files. Absolute machine paths in command records have been made portable. Large console traces, intermediate search trees and unrelated experiments are omitted. The M2 box certificates remain available. The [experiment index](EXPERIMENTS.md) identifies which timing records are available and which results were certified.
