---
name: pope
description: Use POPE for globally optimal least-squares parameter estimation in polynomial difference equations. Certify the fit or report the gap.
---

# POPE

- Follow the [POPE workflow](agent/POPE.md). If the project agent is unavailable, work in the current chat.
- Resolve bundled files from this skill directory. Write results to a fresh folder in the caller's workspace.
- Freeze the supplied inputs and [tolerances](agent/numerical_tolerances.json). Leave archived solutions unopened.
- By default, run [three distinct strategies](agent/SERIAL_SEARCH.md) in sequence without a time limit.
- Never solve first-order necessary conditions by homotopy continuation.
- Save each formulation, solver, verifier and result. Apply the [certification rules](agent/NUMERICAL_OPTIMALITY.md) to full SSE.
- Report half-SSE, bounds, timing and certification status for each attempt.
