# M2 / N10_snr0 | Follow-up attempts 4 to 6

[Original three attempts](../POPE_01_03/results.md). Shared preparation and final PDF publication excluded. All process times include verification.

| it | number of equations | number of variables | maximum degree of the equations in system | time taken by solve_final (s) | globally optimum/best 1/2 SSE | global optimum guaranteed (Yes/No) |
|---|---|---|---|---|---|---|
| 4 | 1 | 1 | 4 | 2.946 | 0.272974039231658 | No |
| 5 | 10 | 66 | 1 | 3.526 | 0.272974039231657 | No |
| 6 | 17 | 66 | 1 | 105.424 | 0.272974039231655 | Yes |

4. [Structured data perturbation and distance to rank loss](iteration_04/report.md). Python; 139.82 s end to end. Exact Gram tests bracket the strongest full-SSE lower bound from this inequality below 0.031365. The feasible SSE exceeds 0.54594. Next test a quadratic moment relaxation at fixed parameters.

5. [Projective quadratic moment relaxation](iteration_05/report.md). Python; 167.67 s end to end. 354 certified boxes give full-SSE lower bound 0.0625. A positive-semidefinite feasible relaxed witness has SSE below 0.5459452635720554; even an exact solution of this relaxation misses the required tolerance. Next add independent quadratic consequences and subdivide the parameter space.

6. [Augmented quadratic identities and projective box certification](iteration_06/report.md). Python; 645.73 s end to end. Certified globally within tolerance. The separate verifier covered all four projective charts with 84,599 boxes, checking 676,792 corner matrices (289 by exact integer fallback). The full-SSE gap is below 4.951e-10.

[Certificate and reproduction details](report.md) | [Global proof](iteration_06/proof.md) | [Separate lower-bound verifier](verify_boxes.py) | [Fitted trajectory](iteration_06/candidate_costs.json). The comparison counts the primary bounding formulation: attempt 4 uses the scalar spectral equation; attempts 5 and 6 count fixed-chart-point SDPs. See each system for auxiliary candidate searches and chart variables.
