#!/usr/bin/env python3
"""Finite and algebraic checks for the explicit genus-three residual bridge.

The differential and graph/Hodge interpretation is proved in the companion
mathematical note, not inferred from these finite checks.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import permutations

from theory241_common import ROOT, load, seal, write_json
from theory247_hodge_response import UNITS, EXCEPTIONAL_MULTISET, orbit


SEED = (1, 1, 6, 5, 5, 6)


def build(write=False):
    prior = load("theory247-hodge-response.json")
    permuted = set(permutations(SEED))
    closure = {tuple((u * a) % 8 for a in row) for row in permuted for u in UNITS}
    rational_orbits = {orbit(row) for row in closure}
    # The earlier checker retains counts, not the full orbit list, so compare
    # the defining exceptional multisets instead of inventing a missing field.
    checks = {
        "quotient_equation": all(4*u*(1-u)+(2*u-1)**2 == 1 for u in range(-8, 9)),
        "j_preserves_equation": all(
            Fraction(1, t**8) - Fraction(1-t**8, t**8) == 1
            for t in range(1, 10)),
        "degree_eight_antidiagonal_group": 8 == len({(k, (-k) % 8) for k in range(8)}),
        "curve_character_pair": (1, 1, 6) == SEED[:3] and
                                (5, 5, 6) == tuple(8-a for a in (3, 3, 2)),
        "permutation_addresses_90": len(permuted) == 90,
        "Galois_permutation_closure_180": len(closure) == 180 and
                                            all(tuple(sorted(a)) in EXCEPTIONAL_MULTISET for a in closure),
        "rational_orbits_45": len(rational_orbits) == 45 and
                               all(len(row) == 4 for row in rational_orbits),
        "prior_residual_count_matches": prior["address_counts"]["residual_curve_join"] == len(closure),
        "greedy_orbits_are_in_explicit_family": all(
            tuple(row) in closure for row in
            prior["greedy_residual_orbit_cover"]["orbit_representatives"]),
    }
    if not all(checks.values()):
        raise AssertionError([key for key, okay in checks.items() if not okay])
    result = seal({
        "schema": "Theory247-explicit-residual-correspondence-finite-audit-v1",
        "curve_C": "x^8+y^8=1",
        "quotient_D": "X^8+Y^2=1",
        "quotient_map": "X=2^(1/4)*x*y; Y=2*x^8-1",
        "D_automorphism": "j(X,Y)=(1/X,i*Y/X^4)",
        "differential_swap": "j*(X^(k-1)dX/Y)=i*X^(3-k)dX/Y for k=1,2,3",
        "source_character": [1, 1, 6], "dual_target_character": [5, 5, 6],
        "permutation_address_count": len(permuted),
        "Galois_permutation_closure_count": len(closure),
        "rational_orbit_count": len(rational_orbits),
        "rational_orbit_representatives": [list(row[0]) for row in sorted(rational_orbits)],
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": 0,
        "authority_boundary": "finite orbit and polynomial identities; graph-cycle nonvanishing and Ran join need companion proof",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory247-explicit-residual.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "orbits": row["rational_orbit_count"]})
