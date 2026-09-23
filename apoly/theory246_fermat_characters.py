#!/usr/bin/env python3
"""Exact addressed character census for the degree-eight Fermat fourfold.

This computes support/rank data. The geometric assertion that join cycles
realize each supported eigenspace is argued separately in Theory246 prose.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from itertools import combinations, product

from theory241_common import ROOT, load, seal, write_json


DEGREE = 8
UNITS = (1, 3, 5, 7)
PAIRS = tuple(combinations(range(6), 2))
TRIPLE_SPLITS = tuple(triple for triple in combinations(range(6), 3) if 0 in triple)


def residue_sum(address: tuple[int, ...], unit: int = 1) -> int:
    return sum((unit * a) % DEGREE for a in address)


def balanced(address: tuple[int, ...], level: int) -> bool:
    return all(residue_sum(address, unit) == DEGREE * level for unit in UNITS)


def character_orbit(address: tuple[int, ...]) -> frozenset[tuple[int, ...]]:
    return frozenset(tuple((unit * a) % DEGREE for a in address) for unit in UNITS)


def pair_joins(address: tuple[int, ...], pair: tuple[int, int]) -> bool:
    i, j = pair
    rest = tuple(address[k] for k in range(6) if k not in pair)
    return address[i] + address[j] == DEGREE and balanced(rest, 2)


def curve_joins(address: tuple[int, ...], triple: tuple[int, int, int]) -> bool:
    """A rational (1,1) character in H1(C) tensor H1(C') for a 3+3 split.

    Each triple sum is 8 or 16 in every Galois conjugate; the full tuple is
    already restricted to the rational Hodge character set by the caller.
    """
    return all(residue_sum(tuple(address[i] for i in triple), unit) % DEGREE == 0
               for unit in UNITS)


def linear_plane_support(address: tuple[int, ...]) -> bool:
    """There exists a partition into three complementary coordinate pairs."""
    counts = Counter(address)
    return (counts[1] == counts[7] and counts[2] == counts[6]
            and counts[3] == counts[5] and counts[4] % 2 == 0)


def coefficient_dp(n: int, target_x: int, target_y: int | None = None) -> int:
    states = {(0, 0): 1}
    for _ in range(n):
        nxt: dict[tuple[int, int], int] = defaultdict(int)
        for (x, y), count in states.items():
            for a in range(1, DEGREE):
                xx, yy = x + a, y + ((3 * a) % DEGREE)
                if xx <= target_x and (target_y is None or yy <= target_y):
                    nxt[(xx, yy)] += count
        states = nxt
    if target_y is None:
        return sum(count for (x, _), count in states.items() if x == target_x)
    return states.get((target_x, target_y), 0)


def build(write: bool = False) -> dict:
    primitive = []
    hodge_profile = Counter()
    hodge = []
    for address in product(range(1, DEGREE), repeat=6):
        if residue_sum(address) % DEGREE:
            continue
        primitive.append(address)
        hodge_profile[residue_sum(address) // DEGREE] += 1
        if balanced(address, 3):
            hodge.append(address)

    surface = [a for a in product(range(1, DEGREE), repeat=4)
               if balanced(a, 2)]
    surface_linear = [a for a in surface if linear_plane_support(a)]

    pair_supports = {pair: {a for a in hodge if pair_joins(a, pair)}
                     for pair in PAIRS}
    curve_supports = {triple: {a for a in hodge if curve_joins(a, triple)}
                      for triple in TRIPLE_SPLITS}
    all_join_support = set().union(*pair_supports.values())
    selected = pair_supports[(0, 1)]
    selected_line = {a for a in selected
                     if linear_plane_support(tuple(a[k] for k in range(2, 6)))}
    full_linear = {a for a in hodge if linear_plane_support(a)}
    exceptional = set(hodge) - all_join_support
    exceptional_multisets = Counter(tuple(sorted(a)) for a in exceptional)
    curve_join_support = set().union(*curve_supports.values())
    exceptional_curve_support = exceptional & curve_join_support
    exceptional_split_incidence = Counter(
        sum(address in support for support in curve_supports.values())
        for address in exceptional)

    seen = set()
    all_orbit_sizes = Counter()
    hodge_orbit_sizes = Counter()
    for address in primitive:
        if address in seen:
            continue
        orbit = character_orbit(address)
        seen.update(orbit)
        all_orbit_sizes[len(orbit)] += 1
        if balanced(address, 3):
            hodge_orbit_sizes[len(orbit)] += 1

    checks = {
        "primitive_character_count": len(primitive) == 14707,
        "hodge_profile_independent_coefficient": hodge_profile[3] == coefficient_dp(6, 24),
        "rational_hodge_independent_bivariate_coefficient": len(hodge) == coefficient_dp(6, 24, 24),
        "rational_hodge_5881": len(hodge) == 5881,
        "Galois_orbits_reconstruct": sum(s * n for s, n in all_orbit_sizes.items()) == len(primitive),
        "Hodge_orbits_reconstruct": sum(s * n for s, n in hodge_orbit_sizes.items()) == len(hodge),
        "surface_175_and_line_127": len(surface) == 175 and len(surface_linear) == 127,
        "each_pair_1225": len(pair_supports) == 15 and all(len(v) == 1225 for v in pair_supports.values()),
        "selected_line_889": len(selected_line) == 7 * 127,
        "join_union_5701": len(all_join_support) == 5701,
        "join_union_contains_linear": full_linear <= all_join_support and len(full_linear) == 3301,
        "exceptional_180_two_patterns": exceptional_multisets == {
            (1, 1, 5, 5, 6, 6): 90, (2, 2, 3, 3, 7, 7): 90},
        "all_Hodge_partitioned": len(all_join_support) + len(exceptional) == len(hodge),
        "all_180_exceptional_curve_join_supported": exceptional_curve_support == exceptional,
        "pair_and_curve_joins_span_Hodge": all_join_support | curve_join_support == set(hodge),
        "exceptional_split_incidence_twice": exceptional_split_incidence == {2: 180},
        "each_split_has_36_exceptional": all(len(exceptional & support) == 36
                                            for support in curve_supports.values()),
        "selected_residual_4656": len(hodge) - len(selected) == 4656,
    }
    if not all(checks.values()):
        raise AssertionError([name for name, okay in checks.items() if not okay])

    result = seal({
        "schema": "Theory246-Fermat8-fourfold-character-census-v1",
        "parent_synthesis_digest": load("theory245-synthesis.json")["digest"],
        "carrier": "Fermat octic fourfold in P5, rational primitive H4",
        "coefficient": "Q; finite character calculations use residues modulo 8",
        "hodge_profile_primitive": {str(k): hodge_profile[k] for k in sorted(hodge_profile)},
        "Galois_orbit_profile_all": {str(k): all_orbit_sizes[k] for k in sorted(all_orbit_sizes)},
        "Galois_orbit_profile_Hodge": {str(k): hodge_orbit_sizes[k] for k in sorted(hodge_orbit_sizes)},
        "primitive_rational_Hodge_rank": len(hodge),
        "total_rational_Hodge_rank_with_hyperplane_square": len(hodge) + 1,
        "selected_coordinate_pair_join_support": len(selected),
        "selected_pair_line_divisor_support": len(selected_line),
        "all_15_pair_join_support_union": len(all_join_support),
        "all_15_pair_join_residual": len(exceptional),
        "three_plus_three_split_count": len(curve_supports),
        "three_plus_three_join_support_union": len(curve_join_support),
        "exceptional_supported_by_curve_joins": len(exceptional_curve_support),
        "exceptional_split_incidence": {str(k): v for k, v in exceptional_split_incidence.items()},
        "linear_plane_character_support": len(full_linear),
        "exceptional_multisets": [
            {"residues": list(k), "address_count": v}
            for k, v in sorted(exceptional_multisets.items())],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not v for v in checks.values()),
        "authority_boundary": (
            "finite character census; geometric cycle-class support and "
            "filtered period comparison require separate receiver-local proof"),
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory246-fermat-characters.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"],
           "Hdg_primitive": row["primitive_rational_Hodge_rank"],
           "all_pair_join": row["all_15_pair_join_support_union"],
           "residual": row["all_15_pair_join_residual"]})
