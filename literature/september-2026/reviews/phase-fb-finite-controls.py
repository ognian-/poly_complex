"""Exact bounded controls; not independent verification of either source theorem."""
from fractions import Fraction as Q
import json

def main():
    cases = 0
    for s in (Q(1, 2), Q(9, 16), Q(2), Q(7, 3)):
        for t in (Q(1, 4), Q(1), Q(3), Q(11, 2)):
            u = 1 / (1 + t)
            left = 1 / (s + u)
            right = 1 / s - 1 / (s*s*(t + 1 + 1/s))
            assert left == right
            assert 1 / (s + 1) < left < 1 / s
            cases += 1
    # Printed freeBFRYDensityST: alpha=1/2,beta=1,z=2,s=9/16.
    sq_s, sq_one_s = Q(3, 4), Q(5, 4)
    printed = (2 / sq_one_s - 1 / sq_s) / (sq_s - 2 * sq_one_s)
    assert printed == Q(-16, 105)
    assert printed < 0 < Q(16, 25)
    # The unequal-index theorem requires U^(1/alpha), not U^(1/sigma).
    alpha, sigma = Q(1, 2), Q(1, 4)
    assert sigma / alpha == Q(1, 2) != 1
    # Exact minimum-norm completion D W=V and W perpendicular to ker D.
    d = ((Q(1), Q(1), Q(1)), (Q(0), Q(1), Q(2)))
    w = (Q(7, 12), Q(1, 3), Q(1, 12))
    v = (Q(1), Q(1, 2))
    kernel = (Q(1), Q(-2), Q(1))
    assert tuple(sum(x*y for x, y in zip(row, w)) for row in d) == v
    assert all(sum(x*y for x, y in zip(row, kernel)) == 0 for row in d)
    assert sum(x*y for x, y in zip(w, kernel)) == 0
    for r in (Q(-2), Q(-1, 2), Q(0), Q(3, 4), Q(5)):
        alt = tuple(x+r*y for x, y in zip(w, kernel))
        assert sum(x*x for x in alt) == sum(x*x for x in w) + r*r*sum(x*x for x in kernel)
        cases += 1
    # Boundary quotient projection retains only missing directions.
    boundary = (Q(1), Q(0))
    pool = ((Q(2), Q(0)), (Q(1), Q(1)), (Q(3), Q(2)))
    projected = tuple((Q(0), y) for x, y in pool)
    assert projected[0] == (0, 0)
    assert projected[1][1] != 0
    assert boundary[0]*pool[1][1]-boundary[1]*pool[1][0] == 1
    # On one P1 interval with homogeneous boundary values, the free space is zero.
    # Thus its empty free-basis sum cannot be the constant1.
    assert sum(()) == 0 != 1
    print(json.dumps({
        "schema": "SeptemberExactFiniteControls-v1", "phase": "PhaseFB",
        "pointwise_mobius_cases": 16, "minimum_norm_perturbation_cases": 5,
        "total_parameter_cases": cases,
        "printed_bfry_value": str(printed),
        "required_positive_bounds": ["16/25", "16/9"],
        "cross_index_exponent": "sigma/alpha=1/2,not1",
        "minimum_norm_weights": list(map(str, w)),
        "boundary_quotient_control": "PASS",
        "global_H0_constant_hostile": "PASS",
        "authority": "exact-bounded-computation",
        "source_theorems_verified": False, "automatic_promotions": 0,
        "native_checker_calls": 0
    }, indent=2))

if __name__ == "__main__":
    main()
