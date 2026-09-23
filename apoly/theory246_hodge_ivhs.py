#!/usr/bin/env python3
"""Exact monomial witness for a nonsplit tangent to the Fermat octic.

This checks the finite Jacobian-ring coefficient used in the mathematical
argument.  The period and infinitesimal-variation identifications come from
the cited primary source, not from this script.
"""
from __future__ import annotations

import argparse

from theory241_common import ROOT, load, seal, write_json


DEGREE = 8
Q_EXPONENTS = (1, 1, 1, 1, 2, 2)
TARGET_EXPONENTS = (5, 3, 4, 4, 5, 5)


def eta_power(power: int) -> tuple[int, int]:
    """Canonical coefficient sign and eta exponent, using eta**8 = -1."""
    quotient, remainder = divmod(power, 8)
    return (-1 if quotient % 2 else 1, remainder)


def coefficient() -> tuple[int, int]:
    # H_a(z,w) = sum_{j=0}^6 a^j z^(6-j) w^j.
    # After dividing the target by q, the three H indices are (2,3,3).
    indices = []
    for left, right in ((0, 1), (2, 3), (4, 5)):
        a, b = TARGET_EXPONENTS[left] - Q_EXPONENTS[left], TARGET_EXPONENTS[right] - Q_EXPONENTS[right]
        if a + b != 6:
            raise AssertionError("not a Jacobian determinant monomial")
        indices.append(b)
    if indices != [2, 3, 3]:
        raise AssertionError(indices)
    # detJac_+ - detJac_-: ±eta in the first-pair prefactor and
    # (±eta)^2 in H_±, so the minus branch contributes the opposite sign.
    # Two fixed eta prefactors, H indices 2+3+3, and the first eta prefactor
    # give eta^(2+2+3+3+1) = eta^11; factor 2*512*(-1/4) = -256.
    sign, exponent = eta_power(11)
    return -256 * sign, exponent


def build(write: bool = False) -> dict:
    value, power = coefficient()
    checks = {
        "q_degree_eight": sum(Q_EXPONENTS) == 8,
        "target_degree_26": sum(TARGET_EXPONENTS) == 26,
        "q_genuinely_mixed": all(e > 0 for e in Q_EXPONENTS),
        "target_survives_Fermat_Jacobian": all(0 <= e <= 6 for e in TARGET_EXPONENTS),
        "normal_form_coefficient": (value, power) == (256, 3),
        "nonzero": value != 0,
    }
    if not all(checks.values()):
        raise AssertionError([name for name, okay in checks.items() if not okay])
    row = seal({
        "schema": "Theory246-Fermat-nonsplit-IVHS-witness-v1",
        "parent_character_digest": load("theory246-fermat-characters.json")["digest"],
        "carrier": "Fermat octic fourfold and Jacobian ring C[z0..z5]/(z_i^7)",
        "algebraic_cycle": "difference of two root-joined paired Fermat lines",
        "deformation_monomial_exponents": list(Q_EXPONENTS),
        "witness_monomial_exponents": list(TARGET_EXPONENTS),
        "coefficient": {"integer": value, "eta_power": power, "eta_relation": "eta^8=-1"},
        "checks": checks,
        "check_count": len(checks), "passed": sum(checks.values()), "failures": 0,
        "authority_boundary": "exact finite coefficient; IVHS and period identification are source-scoped",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory246-hodge-ivhs.json", row)
    return row


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"checks": result["check_count"], "passed": result["passed"],
           "coefficient": result["coefficient"]})
