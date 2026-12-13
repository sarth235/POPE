# M2, N10_snr0: global within numerical tolerance

Attempt 6 of six established the requested global objective tolerance. The outward-rounded full-SSE interval is [0.5459480779683106, 0.5459480784633108]. The computed feasible half-SSE is 0.2729740392316553. The enclosure does not establish uniqueness.

See [timings and results](results.md), [proof](iteration_06/proof.md), [certificate boxes](iteration_06/boxes.json), [verification logs](iteration_06/stdout.log), [exact gap](iteration_06/exact_gap.json) and [verified trajectory](iteration_06/candidate_costs.json). The first three strategies remain archived at [their original report](../POPE_01_03/results.md).

Run from this campaign directory with Python, NumPy, SciPy and SymPy. Use python common.py iteration_04, python common.py iteration_05 or python common.py iteration_06. Attempt 6 regenerates its full covering from scratch. To check only the saved lower bound run python verify_boxes.py iteration_06. Run python verify.py iteration_06 to reconstruct the feasible trajectory. The full-process timings in the comparison came from successful launches and all earlier iterations of the implementation were included in elapsed agent time.
