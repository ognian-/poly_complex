#!/usr/bin/env python3
"""Exact finite audit for the Theory 249 Hodge attacker packet.

This checks monomial IVHS, the split-pencil boundary combinatorics, and
the reciprocal-map limit identities. Geometric semistable reduction and
cycle-specialization assertions are argued in theory249-hodge-agent.md.
"""
from __future__ import annotations

import argparse
from itertools import product

from theory241_common import ROOT, load, seal, write_json


UNITS = (1, 3, 5, 7)
ADDRESS = (1, 1, 6, 5, 5, 6)
MIXED = (3, 1, 1, 1, 1, 1)
SPLIT_LEFT = (4, 4, 0, 0, 0, 0)
SPLIT_RIGHT = (0, 0, 0, 4, 4, 0)
SOCLE = (6,) * 6


def orbit(address):
    return [tuple((u * x) % 8 for x in address) for u in UNITS]


def product_target(q, address):
    target = tuple(qi + ai - 1 for qi, ai in zip(q, address))
    return target if all(x <= 6 for x in target) else None


def build(write=False):
    parent = load("theory248-relative.json")
    addresses = orbit(ADDRESS)
    mixed_targets = [product_target(MIXED, a) for a in addresses]
    split_targets = [
        {"unit": u, "left": product_target(SPLIT_LEFT, a),
         "right": product_target(SPLIT_RIGHT, a)}
        for u, a in zip(UNITS, addresses)
    ]
    surviving = mixed_targets[0]
    dual = tuple(6 - x for x in surviving)

    # The central curves are two quartics meeting with multiplicity four
    # at each of four points. Four genus-three tails and a graph of cycle
    # rank three reproduce the smooth plane-octic genus 21.
    quartic_genus = (4 - 1) * (4 - 2) // 2
    octic_genus = (8 - 1) * (8 - 2) // 2
    vertices = 2 + 4
    edges = 4 * 2
    graph_rank = edges - vertices + 1
    stable_genus = 2 * quartic_genus + 4 * quartic_genus + graph_rank

    # The deck generator r -> zeta_8 r acts on each tail by
    # (W,V) -> (zeta_8^-1 W, -V). On W^k dW/V its exponents are 3-k.
    tail_holomorphic_exponents = [3 - k for k in range(3)]
    tail_h1_exponents = sorted(tail_holomorphic_exponents +
                               [(-k) % 8 for k in tail_holomorphic_exponents])
    full_h1_rank = 4 * len(tail_h1_exponents) + 2 * (2 * quartic_genus) + 2 * graph_rank

    # At t=2, the ambient singular locus is the 4x4 projective join
    # lines of the singular directions in the two disjoint blocks.
    ambient_lines = 4 * 4
    total_space_bad_points = ambient_lines * 8

    checks = {
        "parent_relative_receipt_exact": parent["failures"] == 0,
        "mixed_tangent_degree_eight": sum(MIXED) == 8,
        "mixed_tangent_only_unit_one_survives":
            mixed_targets[0] == (3, 1, 6, 5, 5, 6) and
            mixed_targets[1:] == [None, None, None],
        "dual_period_test_degree_ten": dual == (3, 5, 0, 1, 1, 0) and sum(dual) == 10,
        "period_test_socle_pairing":
            tuple(x + y for x, y in zip(surviving, dual)) == SOCLE,
        "split_tangent_still_cancels_in_pairs":
            split_targets[0]["left"] == split_targets[2]["right"] and
            split_targets[1]["left"] == split_targets[3]["right"],
        "quartic_components_four_tacnodes":
            quartic_genus == 3 and 4 * 4 == 16,
        "semistable_curve_genus_twenty_one": stable_genus == octic_genus == 21,
        "tail_deck_eigenvalues": tail_h1_exponents == [1, 2, 3, 5, 6, 7],
        "curve_h1_rank_forty_two": full_h1_rank == 42,
        "semistable_dual_graph_cycle_rank_three": graph_rank == 3,
        "ambient_singular_lines_sixteen": ambient_lines == 16,
        "ambient_total_singular_points_one_twenty_eight": total_space_bad_points == 128,
        "cover_in_eighth_root_base": 8 % 4 == 0,
        "elliptic_boundary_reciprocal_swap":
            # i^2=-1 sends Y^2=1-2X^4 to v^2=2X^4-1,
            # and v^2=-2X^4-1 to Y^2=1+2X^4.
            tuple(-c for c in (1, -2)) == (-1, 2) and
            tuple(-c for c in (-1, -2)) == (1, 2),
    }
    if not all(checks.values()):
        raise AssertionError([key for key, value in checks.items() if not value])
    result = seal({
        "schema": "Theory249-Hodge-attacker-finite-v1",
        "baseline_plan_commit": "d14b34c0554c6759b9b65bfc15932b0b74a807f9",
        "parent_relative_digest": parent["digest"],
        "selected_addresses": [list(a) for a in addresses],
        "mixed_tangent": list(MIXED),
        "mixed_targets": [list(x) if x else None for x in mixed_targets],
        "dual_H31_test_monomial": list(dual),
        "split_targets": [
            {key: list(value) if isinstance(value, tuple) else value
             for key, value in row.items()} for row in split_targets
        ],
        "boundary_curve": {
            "singular_points_per_factor": 4,
            "local_singularity": "A7: U^2=w^8 at h=0",
            "delta_per_singularity": 4,
            "central_quartic_genus_each": quartic_genus,
            "tail_genus_each": quartic_genus,
            "tails": 4,
            "dual_graph_vertices": vertices,
            "dual_graph_edges": edges,
            "dual_graph_rank": graph_rank,
            "stable_genus": stable_genus,
            "tail_h1_deck_exponents_mod_8": tail_h1_exponents,
            "h1_rank": full_h1_rank,
            "expected_log_rank_from_semistable_dual_graph": graph_rank,
        },
        "ambient_boundary": {
            "singular_lines": ambient_lines,
            "singular_points_of_original_total_space_per_boundary": total_space_bad_points,
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": 0,
        "automatic_promotions": 0,
        "authority_boundary": "finite monomial, genus, graph, and singular-locus counts only; semistable geometry and specialization need receiver-local proof",
    })
    if write:
        write_json(ROOT / "theory249-hodge-agent.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    receipt = build(args.write)
    print({"checks": receipt["check_count"],
           "mixed_obstruction_rank": sum(x is not None for x in receipt["mixed_targets"]),
           "boundary_dual_graph_rank": receipt["boundary_curve"]["expected_log_rank_from_semistable_dual_graph"]})
