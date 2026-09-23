#!/usr/bin/env python3
"""Exact q-IVHS screen on Theory247's 45 explicit rational orbit packets.

This is a first-order necessary test only. It constructs no nonsplit cycle or
flat Hodge continuation. Its research question was frozen and proposed in
theory250-preprobe.json before this enumeration was implemented.
"""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import permutations, product

from theory241_common import ROOT, file_digest, load, seal, valid_digest, write_json


UNITS = (1, 3, 5, 7)
MULTISET = (1, 1, 5, 5, 6, 6)
Q = (3, 1, 1, 1, 1, 1)


def unit_times(address, unit):
    return tuple((unit * value) % 8 for value in address)


def q_product(address):
    """Return the exponent in R_26 or None if z_i^7 kills the product."""
    exponent = tuple(q + a - 1 for q, a in zip(Q, address))
    return exponent if all(value <= 6 for value in exponent) else None


def rational_orbits():
    # Units 1 and 5 preserve the displayed multiset; 3 and 7 give its
    # conjugate multiset. Quotienting the 90 permutations by unit 5 yields
    # exactly the 45 rational packets of Theory247.
    addresses = set(permutations(MULTISET))
    result = {}
    for address in addresses:
        representative = min(address, unit_times(address, 5))
        result[representative] = tuple(unit_times(representative, unit)
                                       for unit in UNITS)
    return sorted(result.items())


def full_hodge_census():
    """Reconstruct Ran's all-unit target, then screen complete rational orbits."""
    addresses = [address for address in product(range(1, 8), repeat=6)
                 if all(sum(unit_times(address, unit)) == 24 for unit in UNITS)]
    orbits = {}
    for address in addresses:
        orbit = tuple(sorted({unit_times(address, unit) for unit in UNITS}))
        orbits[orbit[0]] = orbit
    size_profile = Counter(len(orbit) for orbit in orbits.values())
    live_profile = Counter(sum(q_product(address) is not None for address in orbit)
                           for orbit in orbits.values())
    dead = [orbit for orbit in orbits.values()
            if all(q_product(address) is None for address in orbit)]
    dead_size_profile = Counter(len(orbit) for orbit in dead)
    residual_multisets = {tuple(sorted(MULTISET)), tuple(sorted(unit_times(MULTISET, 3)))}
    residual_dead = [orbit for orbit in dead
                     if tuple(sorted(orbit[0])) in residual_multisets]
    return {
        "source_hodge_addresses": len(addresses),
        "rational_orbit_count": len(orbits),
        "orbit_size_profile": {str(key): value for key, value in sorted(size_profile.items())},
        "live_character_profile_per_orbit": {str(key): value for key, value in sorted(live_profile.items())},
        "fully_killed_orbit_count": len(dead),
        "fully_killed_orbit_size_profile": {str(key): value for key, value in sorted(dead_size_profile.items())},
        "fully_killed_primitive_character_count": sum(map(len, dead)),
        "fully_killed_residual_orbit_count": len(residual_dead),
        "fully_killed_inherited_pair_orbit_count": len(dead)-len(residual_dead),
        "fully_killed_orbit_representatives": [list(orbit[0]) for orbit in sorted(dead)],
        "hyperplane_square_additional_dimension": 1,
        "first_order_rational_hodge_kernel_with_hyperplane_square": sum(map(len, dead))+1,
    }


def build(write=False):
    pre = load("theory250-preprobe.json")
    assert valid_digest(pre)
    hodge = next(row for row in pre["results"]
                 if row["problem_id"] == "T250-HODGE-NEW-ORBIT")
    assert any(candidate["contract_id"] == "obstruction.kernel-reformulation.v1"
               for candidate in hodge["strict"]["portfolio"])
    parent = load("theory249-hodge-agent.json")
    assert valid_digest(parent) and parent["mixed_tangent"] == list(Q)
    character_source = load("theory246-fermat-characters.json")
    assert valid_digest(character_source)
    rows = []
    for representative, orbit in rational_orbits():
        products = [q_product(address) for address in orbit]
        survivors = [unit for unit, product in zip(UNITS, products)
                     if product is not None]
        rows.append({
            "representative": list(representative),
            "unit_orbit": [list(address) for address in orbit],
            "q_products": [list(value) if value is not None else None
                           for value in products],
            "surviving_units": survivors,
            "first_order_kernel": not survivors,
            "first_coordinate_is_six": representative[0] == 6,
        })
    kernel = [row for row in rows if row["first_order_kernel"]]
    obstructed = [row for row in rows if not row["first_order_kernel"]]
    sample = kernel[0]
    obstructed_sample = obstructed[0]
    surviving_target = next(value for value in obstructed_sample["q_products"]
                            if value is not None)
    dual = [6 - value for value in surviving_target]
    # Independent combinatorial reconstruction: fix the first coordinate to
    # 6, permute {1,1,5,5,6} in 30 ways, divide by the free unit-5 pairing.
    from math import factorial
    combinatorial_kernel = (factorial(5) // (factorial(2) * factorial(2))) // 2
    checks = {
        "90_multiset_permutations": len(set(permutations(MULTISET))) == 90,
        "45_rational_orbits": len(rows) == 45,
        "each_unit_orbit_has_four_distinct_members": all(
            len({tuple(item) for item in row["unit_orbit"]}) == 4 for row in rows),
        "kernel_iff_first_coordinate_six": all(
            row["first_order_kernel"] == row["first_coordinate_is_six"] for row in rows),
        "15_first_order_kernel_orbits": len(kernel) == combinatorial_kernel == 15,
        "30_single-survivor_orbits": len(obstructed) == 30 and all(
            len(row["surviving_units"]) == 1 for row in obstructed),
        "dual_test_degree_ten": sum(dual) == 10 and all(
            x + y == 6 for x, y in zip(dual, surviving_target)),
        "parent_selected_orbit_obstructed": any(
            row["unit_orbit"] == parent["selected_addresses"] and
            row["surviving_units"] == [1] for row in rows),
        "sample_all_four_products_zero": sample["q_products"] == [None] * 4,
    }
    full = full_hodge_census()
    checks.update({
        "full_census_matches_parent_5881": full["source_hodge_addresses"] ==
            character_source["primitive_rational_Hodge_rank"] == 5881,
        "full_orbit_profile_matches_parent": full["orbit_size_profile"] ==
            character_source["Galois_orbit_profile_Hodge"],
        "625_full_orbits_killed": full["fully_killed_orbit_count"] == 625 and
            full["fully_killed_primitive_character_count"] == 2500,
        "15_residual_and_610_inherited_killed": full["fully_killed_residual_orbit_count"] == 15 and
            full["fully_killed_inherited_pair_orbit_count"] == 610,
        "no_short_orbit_fully_killed": full["fully_killed_orbit_size_profile"] == {"4": 625},
        "total_including_hyperplane_square": full["first_order_rational_hodge_kernel_with_hyperplane_square"] == 2501,
    })
    if not all(checks.values()):
        raise AssertionError([name for name, passed in checks.items() if not passed])
    result = seal({
        "schema": "Theory250-Fermat-orbit-q-IVHS-screen-v1",
        "preprobe_digest": pre["digest"],
        "parent_hodge_digest": parent["digest"],
        "character_source_digest": character_source["digest"],
        "explicit_cycle_source_sha256": file_digest("theory247-explicit-correspondence.md"),
        "mixed_direction": list(Q),
        "rational_orbit_count": len(rows),
        "first_order_kernel_count": len(kernel),
        "first_order_obstructed_count": len(obstructed),
        "independent_combinatorial_kernel_count": combinatorial_kernel,
        "sample_new_kernel_orbit": sample,
        "sample_obstructed_orbit": obstructed_sample,
        "sample_obstructed_dual_test": dual,
        "orbits": rows,
        "full_hodge_character_q_screen": full,
        "checks": checks,
        "check_count": len(checks), "passed": sum(checks.values()), "failures": 0,
        "authority": "exact finite Jacobian-ring IVHS screen on explicit fixed-fibre algebraic orbit packets",
        "nonclaims": [
            "first-order IVHS kernel does not prove full Hodge persistence",
            "no native relative algebraic cycle on the nonsplit family is constructed",
            "no rational or integral saturation or unrestricted Hodge gate is discharged",
        ],
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory250-hodge-orbit-kernel.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    receipt = build(args.write)
    print({"orbit_count": receipt["rational_orbit_count"],
           "first_order_kernel": receipt["first_order_kernel_count"],
           "first_order_obstructed": receipt["first_order_obstructed_count"],
           "checks": receipt["check_count"]})
