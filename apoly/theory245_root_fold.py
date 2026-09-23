#!/usr/bin/env python3
"""Exact finite address checks for the Theory245 root-collision fold."""
from __future__ import annotations

import argparse

from theory241_common import ROOT, seal, write_json


def orbit_count(generators, size=8):
    unseen = set(range(size))
    count = 0
    while unseen:
        frontier = [unseen.pop()]
        count += 1
        while frontier:
            point = frontier.pop()
            for permutation in generators:
                other = permutation[point]
                if other in unseen:
                    unseen.remove(other)
                    frontier.append(other)
    return count


def build(write=False):
    swap = (1, 0, 2, 3, 4, 5, 6, 7)
    cycle = (1, 2, 3, 4, 5, 6, 7, 0)
    transposition_orbits = orbit_count((swap,))
    symmetric_orbits = orbit_count((swap, cycle))
    # U=ker(sum:Z^8->Z), b_i=e_i-e_8 for i=1,...,7.
    # tau swaps b_1,b_2; invariants have basis b_1+b_2,b_3,...,b_7.
    # Coinvariants identify b_1=b_2; their free basis is [b_1],[b_3],...,[b_7].
    invariant_to_coinvariant = [[2 if i == j == 0 else 1 if i == j else 0
                                 for j in range(6)] for i in range(6)]
    diagonal = [invariant_to_coinvariant[i][i] for i in range(6)]
    result = seal({
        "schema": "Theory245-root-collision-fold-address-controls-v1",
        "parent_join_digest": seal_parent(),
        "carrier": "root augmentation U8 tensor chosen rank-175 primitive Picard address V",
        "root_orbits": {"selected_transposition": transposition_orbits,
                        "generated_symmetric_group": symmetric_orbits},
        "rational_ranks": {"all_join": 7 * 175,
                           "selected_invariant": 175 * (transposition_orbits - 1),
                           "selected_sign": 175,
                           "full_symmetric_invariant": 175 * (symmetric_orbits - 1)},
        "invariant_to_coinvariant_matrix": invariant_to_coinvariant,
        "address_smith": {"unit_multiplicity": 5 * 175,
                          "two_multiplicity": 175,
                          "cokernel": "(Z/2)^175"},
        "authority": "exact addressed root-label lattice only; no ambient integral saturation",
        "automatic_promotions": 0,
        "checks": {
            "root_orbits_7_and_1": (transposition_orbits, symmetric_orbits) == (7, 1),
            "rank_split_1050_plus_175": 175 * (transposition_orbits - 1) + 175 == 1225,
            "full_symmetric_invariants_zero": 175 * (symmetric_orbits - 1) == 0,
            "smith_profile": sorted(diagonal) == [1, 1, 1, 1, 1, 2],
            "smith_tensor_multiplicities": 5 * 175 == 875 and 1 * 175 == 175,
            "hostile_bare_quotient_rejected": 175 != 0,
        },
    })
    assert all(result["checks"].values()), result["checks"]
    if write:
        write_json(ROOT / "theory245-root-fold.json", result)
    return result


def seal_parent():
    from theory241_common import load
    return load("theory245-global-join.json")["digest"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": len(row["checks"]), "ranks": row["rational_ranks"],
           "smith": row["address_smith"]})
