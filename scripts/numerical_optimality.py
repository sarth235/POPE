"""Shared reporting decision; does not infer certificates from solver status."""
import json
from fractions import Fraction
from pathlib import Path

DEFAULT_POLICY = Path(__file__).resolve().parents[1] / 'agent' / 'numerical_tolerances.json'

def assess(*, data_energy, lower_bound, upper_bound, residuals, constraint_scales,
           domains_verified, bounds_verified, policy_path=DEFAULT_POLICY):
    policy = json.loads(Path(policy_path).read_text())
    def q(value):
        return value if isinstance(value, Fraction) else Fraction(str(value))
    energy, lower, upper = map(q, (data_energy, lower_bound, upper_bound))
    rs, scales = list(map(q, residuals)), list(map(q, constraint_scales))
    if energy < 0 or upper < lower or len(rs) != len(scales) or any(s < 0 for s in scales):
        raise ValueError('Invalid energy, bound ordering, or constraint scales')
    threshold = q(policy['objective_gap_atol']) + q(policy['objective_gap_rtol']) * energy
    limits = [q(policy['feasibility_atol']) + q(policy['feasibility_rtol']) * s for s in scales]
    feasible = domains_verified is True and all(abs(r) <= t for r, t in zip(rs, limits))
    accepted = feasible and bounds_verified is True and upper - lower <= threshold
    return dict(policy_id=policy['policy_id'], tolerances=policy,
                certainty='Global within numerical tolerance' if accepted else 'Not certain',
                benchmark_status='Global' if accepted else 'Not certain',
                numerical_global=accepted, feasibility_passed=feasible,
                bounds_verified=bounds_verified is True,
                data_energy_exact=str(energy), lower_bound_exact=str(lower),
                upper_bound_exact=str(upper), gap_exact=str(upper-lower),
                objective_tolerance_exact=str(threshold), objective_tolerance=float(threshold),
                gap=float(upper-lower), residuals_exact=list(map(str,rs)),
                constraint_scales_exact=list(map(str,scales)),
                feasibility_thresholds_exact=list(map(str,limits)))
