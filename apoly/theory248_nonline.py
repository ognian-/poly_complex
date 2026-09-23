#!/usr/bin/env python3
"""Exact character census for the proposed nonline Fermat-octic surface curve.

The geometric graph transfer is proved separately in theory248-nonline.md;
this checker only handles finite character arithmetic and hostile line span.
"""
from __future__ import annotations

import argparse
from itertools import permutations, product

from theory241_common import ROOT, load, seal, write_json

UNITS = (1, 3, 5, 7)
SELECTED = (1, 4, 5, 6)


def hodge(a):
    return sum(a) == 16 and all(sum((u*x) % 8 for x in a) == 16 for u in UNITS)


def line(a):
    return any(a[i]+a[j] == 8 and a[k]+a[l] == 8
               for i, j, k, l in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)))


def orbit(a):
    return frozenset(tuple((u*x) % 8 for x in a) for u in UNITS)


def build(write=False):
    parent = load("theory246-fermat-characters.json")
    all_hodge = [a for a in product(range(1, 8), repeat=4) if hodge(a)]
    lines = [a for a in all_hodge if line(a)]
    missing = [a for a in all_hodge if not line(a)]
    permed = {p for p in permutations(SELECTED)}
    closure = set().union(*(orbit(p) for p in permed))
    seen, orbits = set(), []
    for a in sorted(closure):
        if a not in seen:
            o = orbit(a)
            seen.update(o)
            orbits.append(sorted(o))
    # The character from the graph integral: first curve dx/y^4 is
    # (1,4,3), second curve c^3 u^2 du/v^6 is (3,2,3), whose conjugate
    # has affine pair (5,6), hence the surface tuple (1,4,5,6).
    graph_left = (1, 4, 3)
    graph_right = (3, 2, 3)
    graph_dual_right = tuple((-x) % 8 for x in graph_right)
    # G stabilizer of C_+ satisfies 2 k3=k0+k2 and k0,k1,k2 same parity.
    stabilizer = [
        k for k in product(range(8), repeat=4)
        if (2*k[3]-k[0]-k[2]) % 8 == 0
        and (k[0]-k[1]) % 2 == 0
        and (k[2]-k[1]) % 2 == 0
    ]
    invariant_hodge = [
        a for a in all_hodge
        if all(sum(x*y for x, y in zip(a, k)) % 8 == 0 for k in stabilizer)
    ]
    checks = {
        "parent_surface_rank": parent["surface_primitive_Hodge_characters"] == 175
            if "surface_primitive_Hodge_characters" in parent else
            parent["checks"]["surface_175_and_line_127"],
        "rational_surface_175": len(all_hodge) == 175,
        "line_support_127": len(lines) == 127,
        "missing_48": len(missing) == 48,
        "selected_hodge_nonline": hodge(SELECTED) and not line(SELECTED),
        "graph_character_exact": graph_left[:2] + graph_dual_right[:2] == SELECTED,
        "permuted_closure_all_missing": closure == set(missing),
        "twelve_four_orbits": len(orbits) == 12 and all(len(o) == 4 for o in orbits),
        "stabilizer_selected_invariant": all(sum(x*y for x, y in zip(SELECTED, k)) % 8 == 0
                                             for k in stabilizer),
        "stabilizer_hodge_six": len(invariant_hodge) == 6,
        "exceptional_pair_sum_excluded": (SELECTED[0]+SELECTED[1]) % 8 != 0
                                         and (SELECTED[2]+SELECTED[3]) % 8 != 0,
    }
    if not all(checks.values()):
        raise AssertionError([k for k, v in checks.items() if not v])
    result = seal({
        "schema": "Theory248-nonline-Fermat-surface-character-v1",
        "parent_character_digest": parent["digest"],
        "selected_character": list(SELECTED),
        "graph_source_characters": {"left": list(graph_left), "right": list(graph_right),
                                    "right_antiholomorphic_dual": list(graph_dual_right)},
        "primitive_rational_hodge_characters": len(all_hodge),
        "line_supported_characters": len(lines),
        "missing_nonline_characters": len(missing),
        "missing_multiset_counts": {
            "(1,4,5,6)": sum(tuple(sorted(a)) == (1,4,5,6) for a in missing),
            "(2,3,4,7)": sum(tuple(sorted(a)) == (2,3,4,7) for a in missing),
        },
        "permutation_count": len(permed),
        "rational_orbit_count": len(orbits),
        "orbit_representatives": [list(o[0]) for o in orbits],
        "selected_curve_stabilizer_order": len(stabilizer),
        "stabilizer_invariant_hodge_characters": [list(a) for a in invariant_hodge],
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": 0, "automatic_promotions": 0,
        "authority_boundary": "finite character calculation only; quotient graph, curve transfer and nonzero pairing require receiver-local algebraic proof",
    })
    if write:
        write_json(ROOT / "theory248-nonline.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "missing": row["missing_nonline_characters"],
           "orbits": row["rational_orbit_count"]})
