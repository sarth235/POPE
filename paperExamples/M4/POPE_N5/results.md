# Experiment C | M4, N5_snr0

| it | number of equations | number of variables | maximum degree of the equations in system | time taken by solve_final (s) | globally optimum/best 1/2 SSE | global optimum guaranteed (Yes/No) |
|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0.4684 | 0 | Yes |
| 2 | 1 | 4 | rational 2/2 | 0.6458 | 0 | Yes |
| 3 | 1 | 1 | 3 | 0.4484 | 0 | Yes |

## Approach timing

Start is before approach-specific investigation. End is after execution, independent verification, and per-approach reporting. Wall time includes agent work and tool latency. Attempt 1 also includes freezing inputs, locating Python and preparing shared reporting code. Tracker publication is excluded. All final executables use Python with exact rational arithmetic (plus any algebraic representation documented below). No solver deadlines.

| Approach | End-to-end wall time (s) | Final process (s) | Evidence |
|---|---:|---:|---|
| Coordinate-pivot elimination | 172.12 | 0.4684 | [Report](iteration_01/report.md) |
| Trajectory projection and Rayleigh quotient | 40.56 | 0.6458 | [Report](iteration_02/report.md) |
| Real-root isolation on a cubic section | 58.65 | 0.4484 | [Report](iteration_03/report.md) |

The fitted trajectory equals the five measurements. One recurrence constrains four unrestricted coefficients, giving an affine family of dimension three. Each approach returns one representative. Incumbent first attained by iteration 1. The frozen FONCs were unused. See [structure](structure.md), [frozen input](input.md), and [journal](journal.md).
