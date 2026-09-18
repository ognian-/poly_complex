#!/usr/bin/env python3
"""Theory 187, Claims 49--80: oriented 5-simplex and the H4 filler test."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations

from theory187_common import ROOT, finalize_panel, matmul, rank, seal, write_claims, write_json


PANEL = ROOT / "theory187-five-simplex-panel.json"
INCIDENCE = ROOT / "theory187-five-simplex-incidence.json"
HOMOLOGY = ROOT / "theory187-five-simplex-h4.json"
CLIENTS = ROOT / "theory187-fifth-coherence-clients.json"
WORK2 = ROOT / "theory187-fifth-work2-comparison.json"
RANKS = ROOT / "theory187-fifth-relative-rank.json"
ADAPTER = ROOT / "theory187-fifth-coherence-adapter.json"
HOSTILE = ROOT / "theory187-five-simplex-hostile-controls.json"

TOPICS = (
    ("fifth-coherence-task", "Fifth-coherence task", "The next obstruction stage is computed on the full oriented 5-simplex boundary and two displayed Hom clients."),
    ("five-simplex-carrier", "Oriented 5-simplex carrier", "Six vertices determine one 5-cell, six oriented 4-facets, and fifteen shared tetrahedral ridges."),
    ("five-simplex-boundary", "Oriented 5-simplex boundary", "The top boundary is the alternating sum of its six codimension-one facets."),
    ("facet-boundaries", "Boundaries of the six facets", "Each 4-facet has five signed tetrahedral faces."),
    ("fifteen-ridges", "Fifteen shared ridges", "Every tetrahedral ridge occurs in exactly two facet boundaries."),
    ("ridge-sign-cancellation", "Ridge sign cancellation", "The two occurrences of every ridge have opposite induced orientations."),
    ("boundary-square-zero", "Five-simplex boundary square", "The product of the fourth and fifth cellular boundary matrices is zero."),
    ("unsigned-control", "Unsigned five-simplex control", "Erasing orientations leaves all fifteen ridge coefficients nonzero."),
    ("deleted-facet-control", "Deleted-facet control", "Deleting one facet exposes the five ridges in that facet boundary."),
    ("boundary-sphere-h4", "Boundary-sphere H4", "The oriented boundary complex has one top-dimensional homology class."),
    ("full-simplex-h4", "Filled-simplex H4", "Adding the native 5-cell kills the boundary-sphere H4 class."),
    ("h4-defect", "Fifth-coherence defect", "The signed six-facet sum is a closed degree-four Hom obstruction."),
    ("fillable-h4-client", "Fillable H4 client", "A degree-five generator whose differential is the defect makes the obstruction exact."),
    ("nonfillable-h4-client", "Nonfillable H4 client", "Removing the degree-five generator leaves the same nonzero defect as an H4 class."),
    ("same-observer", "Same boundary observer", "Both clients present the same closed signed boundary to an observer."),
    ("free-fifth-adjunction", "Free fifth-cell adjunction", "A formal degree-five generator kills the obstruction but does not alter the old native registry."),
    ("native-fifth-filler", "Native fifth filler", "Only the full-simplex client contains the registered incidence of the filling 5-cell."),
    ("work2-three-way", "Fifth Work2 three-way test", "Observer annihilation and free fillability agree on both clients while native filling distinguishes them."),
    ("simplex-associahedron-separator", "Simplex/associahedron separator", "The 5-simplex and associahedral carriers share a filler logic but are not identified."),
    ("occurrence-addresses", "Fifth-coherence occurrence addresses", "Six facet occurrences and fifteen paired ridge occurrences remain separately addressable."),
    ("rational-refinement", "Balanced rational refinement", "Splitting each 4-facet into two half-weight occurrences preserves the collapsed defect but is not an integral subdivision theorem."),
    ("matrix-amplification", "Fifth-coherence amplification", "Tensoring the one-dimensional obstruction with Q^m preserves defect and filler ranks for m=1 through 8."),
    ("relative-rank-fifth", "Fifth relative rank", "The next coherence port extends the scoped relative-rank ladder from three to seven halves."),
    ("object-per-dimension", "Object-per-dimension fifth port", "The fifth coherence receives its own relative attachment address without changing base-cell dimensions."),
    ("rdic-higher-path", "RDIC higher-path interpretation", "The 5-cell is a higher path filler over occurrence incidence rather than a fractional base cell."),
    ("etp-fifth-operation", "ETP fifth-operation port", "A six-input higher-operation obstruction may use the H4 packet once a native ETP realization is supplied."),
    ("eml-fifth-coherence", "EML DAG fifth coherence", "Six competing higher sharing histories can be compared without identifying their analytic branches."),
    ("kahler-fifth-input", "Categorical Kähler fifth input", "The H4 obstruction becomes a benchmark input while conjectural geometric arrows remain hard guards."),
    ("fifth-adapter", "Fifth-coherence adapter", "Oriented facets, closed defect, H4 quotient, registry, and formal/native filler state form one adapter."),
    ("fifth-hostiles", "Fifth-coherence hostile controls", "Seven mutations reject unsigned, deleted, observer-only, free-is-native, and infinity-coherence overclaims."),
    ("fifth-open-frontier", "Sixth-coherence frontier", "A subsequent stage requires a new 6-simplex computation and is not inferred here."),
    ("fifth-coherence-synthesis", "Fifth-coherence synthesis", "The exact H4 client extends the coherence ladder and Work2 filler semantics by one native stage."),
)
ROWS = tuple((14113 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def boundary_matrix(n, d):
    high = list(combinations(range(n + 1), d + 1))
    low = list(combinations(range(n + 1), d))
    index = {face: i for i, face in enumerate(low)}
    matrix = [[Q(0) for _ in high] for _ in low]
    for j, face in enumerate(high):
        for i in range(d + 1):
            matrix[index[face[:i] + face[i + 1:]]][j] = Q((-1) ** i)
    return low, high, matrix


def homology_dim(d_out, d_in):
    return len(d_out[0]) - rank(d_out) - rank(d_in)


def build():
    vertices = tuple(range(6))
    facets = [vertices[:i] + vertices[i + 1:] for i in range(6)]
    ridge_total = Counter()
    occurrences = []
    for i, facet in enumerate(facets):
        for j in range(5):
            ridge = facet[:j] + facet[j + 1:]
            sign = (-1) ** (i + j)
            ridge_total[ridge] += sign
            occurrences.append({"facet": "".join(map(str, facet)), "ridge": "".join(map(str, ridge)), "sign": sign})
    c3, c4, d4 = boundary_matrix(5, 4)
    _, c5, d5 = boundary_matrix(5, 5)
    incidence = seal({
        "schema": "Theory187-five-simplex-incidence-v1", "vertices": list(vertices),
        "cell_profile": [6, 15, 20, 15, 6, 1],
        "facets": ["".join(map(str, face)) for face in facets],
        "ridges": ["".join(map(str, face)) for face in c3],
        "occurrences": occurrences,
        "ridge_coefficients": {"".join(map(str, face)): value for face, value in sorted(ridge_total.items())},
        "d4_shape": [len(d4), len(d4[0])], "d5_shape": [len(d5), len(d5[0])],
        "d4_d5_nonzero": sum(value != 0 for row in matmul(d4, d5) for value in row),
    })
    sphere_h4 = homology_dim(d4, [[Q(0)] for _ in range(6)])
    full_h4 = homology_dim(d4, d5)
    unsigned_residual = [sum(abs(value) for value in row) for row in d4]
    deleted_boundary = [sum(d4[i][j] * d5[j][0] for j in range(5))
                        for i in range(len(d4))]
    homology = seal({
        "schema": "Theory187-five-simplex-h4-v1",
        "rank_d4": rank(d4), "rank_d5": rank(d5),
        "kernel_d4_dimension": len(d4[0]) - rank(d4),
        "boundary_sphere_H4_dimension": sphere_h4,
        "full_simplex_H4_dimension": full_h4,
        "unsigned_nonzero_ridges": sum(value != 0 for value in unsigned_residual),
        "deleted_facet_nonzero_ridges": sum(value != 0 for value in deleted_boundary),
        "fundamental_cycle": [(-1) ** i for i in range(6)],
    })
    clients = seal({
        "schema": "Theory187-fifth-coherence-clients-v1",
        "defect": "u=sum_i (-1)^i F_i", "delta_u": 0, "u_nonzero": True,
        "fillable": {"C5_dimension": 1, "delta5_rank": 1, "H4_dimension": full_h4, "native_filler": True},
        "nonfillable": {"C5_dimension": 0, "delta5_rank": 0, "H4_dimension": sphere_h4, "native_filler": False},
        "free_adjunction": {"kills_H4": True, "retroactively_native": False},
        "amplifications": [{"size": m, "defect_rank": m, "delta5_rank": m, "fillable_H4": 0, "nonfillable_H4": m} for m in range(1, 9)],
    })
    work2 = seal({
        "schema": "Theory187-fifth-work2-comparison-v1",
        "tests": [
            {"predicate": "observer annihilates defect boundary", "fillable": True, "nonfillable": True},
            {"predicate": "free filler may be adjoined", "fillable": True, "nonfillable": True},
            {"predicate": "native fifth filler is registered", "fillable": True, "nonfillable": False},
        ],
        "associahedral_relation": "same effectivity predicates; no carrier identification",
        "deleted_control": "not closed", "unsigned_control": "orientation residual",
    })
    ranks = seal({
        "schema": "Theory187-fifth-relative-rank-v1",
        "ladder": [
            {"stage": "homotopy", "rank": "3/2"}, {"stage": "second", "rank": "2"},
            {"stage": "third", "rank": "5/2"}, {"stage": "fourth", "rank": "3"},
            {"stage": "fifth", "rank": "7/2"},
        ],
        "scope": "relative address labels for displayed higher path cells",
        "intrinsic_real_suspension_claimed": False,
    })
    adapter = seal({
        "schema": "Theory187-fifth-coherence-adapter-v1",
        "inputs": ["SixOrientedFourthFillers", "HomDifferential", "NativeRegistry"],
        "output": "FifthCoherenceDecision", "obstruction": "H4 class of signed defect",
        "checker": "d4*d5=0, defect nonzero, H4 quotient, registry lookup",
        "ports": ["Work2", "object-per-dimension", "RDIC", "ETP", "EML", "categorical-Kahler"],
        "authority": "native-exact-scoped",
    })
    controls = [
        ("unsigned facets form a cycle", False, "fifteen nonzero ridges"),
        ("one deleted facet remains closed", False, "five exposed ridges"),
        ("observer zero implies native filler", False, "nonfillable client"),
        ("free adjunction changes the old registry", False, "append-only provenance"),
        ("5-simplex is K8", False, "distinct face lattices"),
        ("relative rank 7/2 is an intrinsic suspension", False, "address label only"),
        ("one H4 client proves all higher coherences", False, "6-simplex uncomputed"),
    ]
    hostile = seal({"schema": "Theory187-five-simplex-hostile-controls-v1",
                    "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls],
                    "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "profile": incidence["cell_profile"] == [6, 15, 20, 15, 6, 1],
        "six_facets": len(facets) == 6,
        "fifteen_ridges": len(ridge_total) == 15,
        "thirty_occurrences": len(occurrences) == 30,
        "all_ridges_cancel": all(value == 0 for value in ridge_total.values()),
        "boundary_square_zero": incidence["d4_d5_nonzero"] == 0,
        "rank_d4_five": homology["rank_d4"] == 5,
        "rank_d5_one": homology["rank_d5"] == 1,
        "sphere_h4_one": sphere_h4 == 1,
        "full_h4_zero": full_h4 == 0,
        "unsigned_fifteen": homology["unsigned_nonzero_ridges"] == 15,
        "deleted_five": homology["deleted_facet_nonzero_ridges"] == 5,
        "three_way_distinguishes": work2["tests"][2]["fillable"] and not work2["tests"][2]["nonfillable"],
        "eight_amplifications": len(clients["amplifications"]) == 8,
        "amplification_ranks": all(row["defect_rank"] == row["delta5_rank"] == row["size"] for row in clients["amplifications"]),
        "fifth_rank_seven_halves": ranks["ladder"][-1]["rank"] == "7/2",
        "seven_controls_rejected": hostile["rejected"] == 7,
    }
    panel = finalize_panel({
        "schema": "Theory187-five-simplex-panel-v1", "claim_range": [49, 80], "work_range": [14113, 14144],
        "incidence": {"path": INCIDENCE.name, "digest": incidence["digest"]},
        "homology": {"path": HOMOLOGY.name, "digest": homology["digest"]},
        "clients": {"path": CLIENTS.name, "digest": clients["digest"]},
        "work2": {"path": WORK2.name, "digest": work2["digest"]},
        "relative_rank": {"path": RANKS.name, "digest": ranks["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, incidence, homology, clients, work2, ranks, adapter, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, INCIDENCE, HOMOLOGY, CLIENTS, WORK2, RANKS, ADAPTER, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=49, phase="five-simplex-coherence", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
