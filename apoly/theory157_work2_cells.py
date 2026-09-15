#!/usr/bin/env python3
"""Stable-tree three-cells and full active-block hierarchy, Works 7984--8007."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from itertools import combinations, permutations

from theory157_common import ROOT, emit, load, materialize, phase_common, serial, sha256


ROWS = [
    ("active-four-blocks", "Active four-coordinate three-cells", "A four-coordinate tied block containing the unique zero exposes a three-dimensional orbit face whose vertices permute zero and its three active signs while every outside sign is fixed."),
    ("three-face-exposure", "Supporting-functional face proof", "Strictly ordered outside weights and one tied active block expose exactly the declared orbit polytope, so the proposed fillers are faces of the stable-tree multipermutohedron rather than arbitrary cycles."),
    ("tetrahedral-three-cells", "Equal-sign tetrahedral cells", "If all three active signs agree, the orbit has four vertices and four triangular facets."),
    ("mixed-three-cells", "Mixed-sign eight-facet cells", "If both signs occur, the orbit has twelve vertices and boundary four triangles plus four hexagons; its thirty-six face-edge incidences satisfy Euler's sphere equation."),
    ("q5-three-cell-count", "q=5 three-cell census", "The q=5 exchange complex has ten mixed three-cells, each with four triangular and four hexagonal facets."),
    ("q5-three-boundary-rank", "q=5 three-boundary rank", "The ten mod-two three-cell boundaries have rank nine and every boundary maps to zero under the polygon-to-edge differential."),
    ("q5-H2-filling", "q=5 H2 is filled", "The rank-nine three-boundary image equals the previous nine-dimensional H2 residual, so the augmented three-skeleton has H2 zero."),
    ("q5-H3-residual", "q=5 fundamental three-cycle", "One relation among the ten facet boundaries remains, giving H3 dimension one before the unique top four-cell is attached."),
    ("q7-three-cell-count", "q=7 three-cell census", "The q=7 complex has seventy tetrahedral and two hundred ten mixed three-cells, for two hundred eighty total."),
    ("q7-three-boundary-rank", "q=7 three-boundary rank", "The two hundred eighty three-cell boundaries have rank two hundred nine and compose to zero with the polygon boundary."),
    ("q7-H2-filling", "q=7 H2 is filled", "The three-boundary rank equals the previous two hundred nine-dimensional H2 residual, so the augmented q=7 three-skeleton has H2 zero."),
    ("q7-H3-residual", "q=7 higher three-cycle residual", "The q=7 three-skeleton retains H3 dimension seventy-one, now identified as the kernel awaiting active five-coordinate four-cells."),
    ("boundary-square-zero", "All active-block boundaries square to zero", "For every dimension through q-1 and every q=3,5,7 fixture, the mod-two incidence boundary composed with the preceding boundary is zero."),
    ("q3-full-f-vector", "q=3 full active-block complex", "The full q=3 f-vector is six,six,one and its boundary ranks are five,one."),
    ("q5-full-f-vector", "q=5 full active-block complex", "The full q=5 f-vector is thirty,sixty,forty,ten,one and its boundary ranks are twenty-nine,thirty-one,nine,one."),
    ("q7-full-f-vector", "q=7 full active-block complex", "The full q=7 f-vector is one hundred forty,four hundred twenty,four hundred ninety,two hundred eighty,eighty-four,fourteen,one."),
    ("full-boundary-ranks", "Full q=7 boundary-rank tower", "The q=7 boundary ranks are one hundred thirty-nine,two hundred eighty-one,two hundred nine,seventy-one,thirteen,one, explaining each successive residual without a guessed recurrence."),
    ("full-complex-acyclicity", "Active-block polytope acyclicity", "After all active-block cells and the top orbit cell are attached, the q=3,5,7 complexes have only one-dimensional H0 and no positive mod-two homology."),
    ("boundary-sphere", "Top-boundary sphere profiles", "Removing the unique top cell leaves one top boundary class in degree q-2 and no other positive homology for every tested fixture."),
    ("object-per-dimension", "Object-per-dimension active-block tower", "A rank-d object is an active block of d+1 coordinates, its attachment points are the rank-(d-1) block refinements, and the unique top object folds the whole exchange boundary."),
    ("relative-attachment-semantics", "Relative-dimension attachment semantics", "The active block, outside sign assignment, boundary-face identifiers, and incidence rank reconstruct where every higher history attaches; dimension alone is intentionally insufficient."),
    ("point-class-fold", "Lossless point-class history fold", "Folding the entire contractible orbit polytope to the common Chow point class retains the ranked face-poset fibre, so tree choice, exchange, coherence, and higher filler can all be unfolded."),
    ("native-Work2-comparison", "Typed comparison with frozen Work2", "Stable-tree three-cells have literal convex-face boundaries of arity four or eight over F2; the frozen Work2-50 composite packet has 157 nonliteral addressed seams and zero explicit higher fillers, so only a boundary-schema adapter is justified."),
    ("stable-tree-higher-theorem", "Theory 157 stable-tree higher-cell theorem", "The triangle--hexagon H2 residual is exactly filled by exposed active four-coordinate orbit cells for q=5,7, and the construction continues through a lossless object-per-dimension face tower whose full finite complexes are contractible, without replaying or solving the distinct native Work2 frontier."),
]
ENTRIES = {7984 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7984 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-work2-cells-panel.json"
NATIVE_AUDIT = ROOT / "evidence/Work2-composite-tail-higher-audit-v1.json"
NATIVE_PRISM = ROOT / "evidence/Work2-native-prism-incidence-v1.json"


def choose(n, k):
    if k < 0 or k > n:
        return 0
    out = 1
    for i in range(1, k + 1):
        out = out * (n - k + i) // i
    return out


def rank_bits(rows):
    pivots = {}
    for row in rows:
        while row:
            p = row.bit_length() - 1
            if p in pivots:
                row ^= pivots[p]
            else:
                pivots[p] = row
                break
    return len(pivots)


def stable_words(q):
    n = (q - 1) // 2
    words = []
    for zero in range(q):
        outside = [i for i in range(q) if i != zero]
        for plus in combinations(outside, n):
            plus = set(plus)
            words.append(tuple(0 if i == zero else 1 if i in plus else -1
                               for i in range(q)))
    return words


def active_cells(q, dimension, words, vertex_id):
    if dimension == 0:
        return [frozenset((i,)) for i in range(len(words))]
    n = (q - 1) // 2
    result = set()
    for block in combinations(range(q), dimension + 1):
        outside = [i for i in range(q) if i not in block]
        for active_plus in range(dimension + 1):
            outside_plus = n - active_plus
            if not 0 <= outside_plus <= len(outside):
                continue
            for plus in combinations(outside, outside_plus):
                plus = set(plus)
                fixed = {i: 1 if i in plus else -1 for i in outside}
                vertices = []
                multiset = (0,) + (1,) * active_plus + (-1,) * (dimension - active_plus)
                for values in set(permutations(multiset)):
                    word = [None] * q
                    for i in outside:
                        word[i] = fixed[i]
                    for i, value in zip(block, values):
                        word[i] = value
                    vertices.append(vertex_id[tuple(word)])
                result.add(frozenset(vertices))
    return sorted(result, key=lambda x: tuple(sorted(x)))


def fixture(q):
    words = stable_words(q)
    vertex_id = {word: i for i, word in enumerate(words)}
    cells = [active_cells(q, d, words, vertex_id) for d in range(q)]
    boundaries = [None]
    ranks = []
    chain_checks = []
    for d in range(1, q):
        rows = []
        for cell in cells[d]:
            facets = [i for i, face in enumerate(cells[d - 1]) if face < cell]
            rows.append(sum(1 << i for i in facets))
            if d >= 2:
                composite = 0
                for i in facets:
                    composite ^= boundaries[d - 1][i]
                chain_checks.append(composite == 0)
        boundaries.append(rows)
        ranks.append(rank_bits(rows))
    homology = [len(cells[0]) - ranks[0]]
    for d in range(1, q - 1):
        homology.append(len(cells[d]) - ranks[d - 1] - ranks[d])
    homology.append(len(cells[-1]) - ranks[-1])

    three_profile = Counter()
    if q >= 4:
        triangles = {face for face in cells[2] if len(face) == 3}
        hexagons = {face for face in cells[2] if len(face) == 6}
        for cell in cells[3]:
            facets = [face for face in cells[2] if face < cell]
            three_profile[(len(cell), len(facets), sum(face in triangles for face in facets),
                           sum(face in hexagons for face in facets))] += 1
    three_rank = ranks[2] if q >= 4 else 0
    h2_before = len(cells[2]) - ranks[1] if q >= 3 else 0
    h2_after = h2_before - three_rank if q >= 4 else h2_before
    h3_after = len(cells[3]) - three_rank if q >= 4 else 0
    boundary_homology = []
    # Remove the unique top cell; ranks below top are unchanged and the last
    # boundary map is absent.
    for d in range(q - 1):
        incoming = ranks[d - 1] if d else 0
        outgoing = ranks[d] if d < q - 2 else 0
        boundary_homology.append(len(cells[d]) - incoming - outgoing)
    formula_counts = []
    n = (q - 1) // 2
    for d in range(q):
        per_block = sum(choose(q - d - 1, n - r) for r in range(d + 1))
        formula_counts.append(choose(q, d + 1) * per_block)
    return {
        "q": q, "f_vector": [len(x) for x in cells], "formula_f_vector": formula_counts,
        "boundary_ranks": ranks, "chain_square_zero": all(chain_checks),
        "homology": homology, "boundary_homology": boundary_homology,
        "three_cells": len(cells[3]) if q >= 4 else 0,
        "three_boundary_rank": three_rank,
        "H2_before_three_cells": h2_before, "H2_after_three_cells": h2_after,
        "H3_after_three_cells": h3_after,
        "three_cell_profiles": [[list(key), count] for key, count in sorted(three_profile.items())],
    }


def compute():
    fixtures = [fixture(q) for q in (3, 5, 7)]
    native = load(NATIVE_AUDIT)
    prism = load(NATIVE_PRISM)
    return {
        "construction": {
            "carrier": "orbit of (1^n,0,(-1)^n)",
            "d_cell": "one tied active block of d+1 coordinates containing zero",
            "outside": "strictly weighted fixed sign assignment",
            "boundary": "all contained active d-coordinate blocks",
            "coefficient": "F2 incidence",
            "exposure": "rearrangement supporting functional",
        },
        "fixtures": fixtures,
        "relative_fold": {
            "base": "common rational Chow point class",
            "fiber": "full ranked active-block face poset",
            "reconstruction_fields": ("active block", "outside signs", "vertex set",
                                      "facet identifiers", "incidence boundary"),
        },
        "native_Work2": {
            "audit_path": str(NATIVE_AUDIT.relative_to(ROOT)), "audit_sha256": sha256(NATIVE_AUDIT),
            "boundary_count": native["summary"]["boundary_count"],
            "nonliteral_seam_count": native["summary"]["nonliteral_seam_boundary_count"],
            "explicit_higher_fillers": native["summary"]["explicit_higher_filler_count"],
            "strictly_pastable": native["summary"]["strictly_pastable_count"],
            "selected_integral_cycles": prism["ranks"]["packet_cycles"],
            "comparison": "boundary-schema adapter only; no filler identification",
        },
        "scope_stops": (
            "F2 incidence does not supply oriented integral cellular chains",
            "finite q=3,5,7 does not prove every multipermutohedron",
            "stable-tree orbit cells do not fill native Work2 addressed seams",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    byq = {x["q"]: x for x in data["fixtures"]}
    return {
        **phase_common(work, ENTRIES[work][0]),
        "face_counts_formula": all(x["f_vector"] == x["formula_f_vector"] for x in byq.values()),
        "q3_vector": byq[3]["f_vector"] == [6, 6, 1] and byq[3]["boundary_ranks"] == [5, 1],
        "q5_vector": byq[5]["f_vector"] == [30, 60, 40, 10, 1] and byq[5]["boundary_ranks"] == [29, 31, 9, 1],
        "q7_vector": byq[7]["f_vector"] == [140, 420, 490, 280, 84, 14, 1] and
            byq[7]["boundary_ranks"] == [139, 281, 209, 71, 13, 1],
        "all_chain_complexes": all(x["chain_square_zero"] for x in byq.values()),
        "q5_three_fill": (byq[5]["three_cells"], byq[5]["three_boundary_rank"],
                          byq[5]["H2_before_three_cells"], byq[5]["H2_after_three_cells"],
                          byq[5]["H3_after_three_cells"]) == (10, 9, 9, 0, 1),
        "q7_three_fill": (byq[7]["three_cells"], byq[7]["three_boundary_rank"],
                          byq[7]["H2_before_three_cells"], byq[7]["H2_after_three_cells"],
                          byq[7]["H3_after_three_cells"]) == (280, 209, 209, 0, 71),
        "q5_mixed_cells": byq[5]["three_cell_profiles"] == [[[12, 8, 4, 4], 10]],
        "q7_cell_types": byq[7]["three_cell_profiles"] == [[[4, 4, 4, 0], 70], [[12, 8, 4, 4], 210]],
        "full_acyclic": all(x["homology"] == [1] + [0] * (x["q"] - 1) for x in byq.values()),
        "boundary_spheres": all(x["boundary_homology"] == [1] + [0] * (x["q"] - 3) + [1]
                                for x in byq.values()),
        "fold_fields5": len(data["relative_fold"]["reconstruction_fields"]) == 5,
        "native_frozen": data["native_Work2"]["boundary_count"] == 157 and
            data["native_Work2"]["nonliteral_seam_count"] == 157,
        "native_no_fillers": data["native_Work2"]["explicit_higher_fillers"] == 0 and
            data["native_Work2"]["strictly_pastable"] == 0,
        "native_adapter_only": "adapter only" in data["native_Work2"]["comparison"],
        "scope3": len(data["scope_stops"]) == 3,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
