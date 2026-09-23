#!/usr/bin/env python3
"""Exact Fermat-octic character/IVHS support, including the dual-join residual.

Only finite Jacobian-ring statements are computed here.  Ran's character
criterion, the algebraicity of the joined residual orbit and Griffiths IVHS
are separate receiver-local/source-scoped mathematical inputs.
"""
from __future__ import annotations

import argparse
from functools import reduce
from itertools import product

from theory241_common import ROOT, load, seal, write_json


UNITS = (1, 3, 5, 7)
EXCEPTIONAL_MULTISET = {(1, 1, 5, 5, 6, 6), (2, 2, 3, 3, 7, 7)}
SELECTED_ADDRESS = (1, 1, 6, 5, 5, 6)
SELECTED_Q = (3, 1, 1, 1, 1, 1)


def hodge(address):
    return sum(address) == 24 and all(
        sum((u * a) % 8 for a in address) == 24 for u in UNITS)


def plane(address):
    """Pair-complementary character, equivalent to a plane-character support."""
    remaining = list(address)
    while remaining:
        a = remaining.pop()
        if 8 - a not in remaining:
            return False
        remaining.remove(8 - a)
    return True


def orbit(address):
    return tuple(sorted({tuple((u * a) % 8 for a in address) for u in UNITS}))


def product_survives(q, address):
    return all(qi + ai - 1 <= 6 for qi, ai in zip(q, address))


def coverage(q_monomials, addresses):
    counts = [sum(product_survives(q, a) for a in addresses) for q in q_monomials]
    return {"covered": sum(c > 0 for c in counts),
            "uncovered": sum(c == 0 for c in counts),
            "min_witnesses": min(counts), "max_witnesses": max(counts)}


def orbit_masks(q_monomials, orbits):
    return [sum(1 << i for i, q in enumerate(q_monomials)
                if any(product_survives(q, a) for a in addresses))
            for addresses in orbits]


def greedy_orbit_cover(masks, target_count):
    full = (1 << target_count) - 1
    chosen, covered = [], 0
    while covered != full:
        index = max((i for i in range(len(masks)) if i not in chosen),
                    key=lambda i: ((masks[i] & ~covered).bit_count(), -i))
        gain = (masks[index] & ~covered).bit_count()
        if gain == 0:
            raise AssertionError("residual orbit cover failed")
        chosen.append(index)
        covered |= masks[index]
    return chosen, covered.bit_count()


def build(write=False):
    prior = load("theory246-fermat-characters.json")
    hodge_addresses = [a for a in product(range(1, 8), repeat=6) if hodge(a)]
    plane_addresses = [a for a in hodge_addresses if plane(a)]
    residual = [a for a in hodge_addresses
                if tuple(sorted(a)) in EXCEPTIONAL_MULTISET]
    pair_addresses = [a for a in hodge_addresses
                      if tuple(sorted(a)) not in EXCEPTIONAL_MULTISET]
    q_monomials = [q for q in product(range(7), repeat=6) if sum(q) == 8]
    profiles = {"plane": coverage(q_monomials, plane_addresses),
                "pair_join": coverage(q_monomials, pair_addresses),
                "residual_curve_join": coverage(q_monomials, residual),
                "all_Hodge": coverage(q_monomials, hodge_addresses)}

    seen, residual_orbits = set(), []
    for address in residual:
        if address not in seen:
            addresses = orbit(address)
            seen.update(addresses)
            residual_orbits.append(addresses)
    masks = orbit_masks(q_monomials, residual_orbits)
    chosen, covered = greedy_orbit_cover(masks, len(q_monomials))
    selected_orbit = orbit(SELECTED_ADDRESS)
    selected_products = [{"character": list(a),
                          "survives": product_survives(SELECTED_Q, a),
                          "target_exponents": ([qi + ai - 1 for qi, ai in zip(SELECTED_Q, a)]
                                               if product_survives(SELECTED_Q, a) else None)}
                         for a in selected_orbit]
    split_left, split_right = SELECTED_ADDRESS[:3], SELECTED_ADDRESS[3:]
    graph_match = sorted(split_left) == sorted(8 - b for b in split_right)

    checks = {
        "parent_character_rank": len(hodge_addresses) == prior["primitive_rational_Hodge_rank"] == 5881,
        "degree8_Jacobian_tangent_rank": len(q_monomials) == 1251,
        "plane_pair_residual_ranks": (len(plane_addresses), len(pair_addresses), len(residual)) ==
                                      (3301, 5701, 180),
        "all_orbit_addresses_accounted": len(residual_orbits) == 45 and len(seen) == 180 and
                                         all(len(o) == 4 for o in residual_orbits),
        "plane_detects_all_tangents": profiles["plane"]["uncovered"] == 0,
        "residual_detects_all_tangents": profiles["residual_curve_join"]["uncovered"] == 0,
        "nine_orbit_greedy_certificate": len(chosen) == 9 and covered == 1251,
        "selected_orbit_one_survivor": sum(row["survives"] for row in selected_products) == 1 and
                                        next(row["target_exponents"] for row in selected_products
                                             if row["survives"]) == [3, 1, 6, 5, 5, 6],
        "selected_q_genuinely_mixed": sum(SELECTED_Q) == 8 and all(x > 0 for x in SELECTED_Q),
        "elementary_graph_character_mismatch": not graph_match,
    }
    if not all(checks.values()):
        raise AssertionError([name for name, okay in checks.items() if not okay])
    result = seal({
        "schema": "Theory247-Fermat-dual-join-IVHS-support-v1",
        "parent_character_digest": prior["digest"],
        "carrier": "fixed degree-eight Fermat fourfold; R=C[z0..z5]/(z_i^7)",
        "coefficient": "Q for flat Hodge classes, complexified for eigenmonomial checking",
        "rational_hodge_character_count": len(hodge_addresses),
        "degree8_Jacobian_monomial_count": len(q_monomials),
        "address_counts": {"plane": len(plane_addresses), "pair_join": len(pair_addresses),
                           "residual_curve_join": len(residual)},
        "annihilator_profiles": profiles,
        "greedy_residual_orbit_cover": {
            "orbit_count": len(chosen), "covered_q_monomials": covered,
            "not_claimed_minimal": True,
            "orbit_representatives": [list(residual_orbits[i][0]) for i in chosen],
            "coverage_after_each": [int((reduce(
                int.__or__, (masks[i] for i in chosen[:k]), 0)).bit_count())
                                    for k in range(1, len(chosen) + 1)],
        },
        "selected_residual_orbit_witness": {
            "address": list(SELECTED_ADDRESS), "q_exponents": list(SELECTED_Q),
            "orbit_products": selected_products,
            "elementary_graph_character_match": graph_match,
        },
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": 0,
        "authority_boundary": (
            "finite monomial support and explicit one-orbit IVHS product; "
            "geometric algebraicity, rational character decomposition and IVHS interpretation "
            "require the separate Theory246/Ran/Griffiths arguments"),
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory247-hodge-response.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"],
           "tangents": row["degree8_Jacobian_monomial_count"],
           "greedy_orbits": row["greedy_residual_orbit_cover"]["orbit_count"]})
