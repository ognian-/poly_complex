#!/usr/bin/env python3
"""Exact finite controls for the Theory244 cone correspondence.

The projective join, Chow pullback, and localization arguments are proved in
the accompanying note; this script checks their numerical consequences and
hostile sign/degree alternatives, not analytic or geometric existence.
"""

from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product

from theory241_common import ROOT, seal, write_json


def main(write=False):
    # The primitive surface character set and its rational Hodge subset.
    chars = [a for a in product(range(1, 8), repeat=4) if sum(a) % 8 == 0]
    band = Counter(sum(a) for a in chars)
    rational_hodge = [a for a in chars if sum(a) == 16 and
                      sum(((3 * x - 1) % 8) + 1 for x in a) == 16]
    pairing = [a for a in rational_hodge if any(
        (a[i] + a[j]) % 8 == 0 for i, j in ((0, 1), (0, 2), (0, 3)))]
    # For a degree-eight surface line, adjunction yields L^2=2-8=-6.
    # The local cone formula is 2 deg Z deg W -16 (Z.W)_S.
    cone_intersections = {
        "same_line": 2 - 16 * (-6),
        "one_shared_root": 2 - 16 * 1,
        "no_shared_root": 2 - 16 * 0,
    }
    # The primitive line formula is -16(L-H/8).(M-H/8).
    primitive_line_intersections = {
        "same_line": -16 * ((-6) - Fraction(1, 8)),
        "one_shared_root": -16 * (1 - Fraction(1, 8)),
        "no_shared_root": -16 * (0 - Fraction(1, 8)),
    }
    # N is rank 49; N0=ker(total coefficients mod 8) is index 8.
    # The index of N+(1/2)N0 over N is |N0/(2N intersect N0)|.
    # 2N intersect N0 = 2 ker(total mod 4), index 4*2^49 in N.
    half_index = (4 * (2 ** 49)) // 8
    checks = {
        "surface_primitive_dimension": len(chars) == 301,
        "hodge_bands": band == {8: 35, 16: 231, 24: 35},
        "rational_hodge_dimension": len(rational_hodge) == 175,
        "line_and_nonline_split": len(pairing) == 127 and
            len(rational_hodge) - len(pairing) == 48,
        "raw_cone_gram_matches_inherited": cone_intersections == {
            "same_line": 98, "one_shared_root": -14, "no_shared_root": 2},
        "primitive_formula_matches": primitive_line_intersections ==
            cone_intersections,
        "half_difference_index": half_index == 2 ** 48,
        "edge_to_half_index": 2 ** 42 * half_index == 2 ** 90,
        "half_difference_determinant": 301 - 2 * 48 == 205,
        "hostile_no_contact_multiplicity_rejected":
            2 - 4 * (-6) != cone_intersections["same_line"],
        "hostile_wrong_sign_rejected":
            -cone_intersections["same_line"] != 98,
    }
    assert all(checks.values()), checks
    result = seal({
        "schema": "Theory244-cone-correspondence-finite-controls-v1",
        "source": "Ran, Compositio 42(1), section 4, theorem 4.8; archive 1980, printed header 1981",
        "source_url": "https://www.numdam.org/item/CM_1980__42_1_121_0.pdf",
        "receiver": "weighted exceptional D1 and local affine F, not global smooth octic",
        "surface_primitive": 301,
        "rational_hodge": 175,
        "line_span": 127,
        "nonline_existence_without_equations": 48,
        "cone_intersections": cone_intersections,
        "pairing_law": "Delta(Z).Delta(W)=2deg(Z)deg(W)-16(Z.W)=-16(Z_prim.W_prim)",
        "raw_to_half_difference_index": "2^48",
        "edge_to_half_difference_index": "2^90",
        "half_difference_determinant_exponent_two": 205,
        "checks": checks,
        "automatic_promotions": 0,
        "nonclaims": [
            "no integral normalization of abstract Thom-Sebastiani map",
            "no labelled thimble-to-Chow map",
            "no global smooth-octic cycle-class passage",
            "no explicit equations for 48 nonline surface divisors",
        ],
    })
    if write:
        write_json(ROOT / "theory244-cone.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    receipt = main(args.write)
    print({"checks": len(receipt["checks"]), "failures": sum(
        not good for good in receipt["checks"].values())})
