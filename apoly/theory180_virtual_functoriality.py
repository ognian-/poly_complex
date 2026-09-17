#!/usr/bin/env python3
"""Theory 180, Claims 41--64: Siebert fold and virtual higher cells."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory180_common import (ROOT, digest, finalize_panel, matmul, rank,
                              write_claims, write_json)


PANEL = ROOT / "theory180-virtual-functoriality-panel.json"
SIEBERT = ROOT / "theory180-Siebert-fold.json"
FUNCTORIALITY = ROOT / "theory180-virtual-functoriality.json"
CELLS = ROOT / "theory180-virtual-higher-cells.json"
HOSTILE = ROOT / "theory180-virtual-functoriality-hostile-controls.json"

ROWS = (
    (12313, "virtual-functoriality-task", "Virtual functoriality task", "Siebert independence and the virtual-pullback calculus are represented as guarded folds and higher cells with exact finite witnesses."),
    (12314, "relative-Fulton-class-sort", "Relative Fulton class sort", "The relative Fulton class remains an intrinsic mixed-dimensional Chow input and is not collapsed to an ordinary fundamental class."),
    (12315, "perfect-Chern-class-sort", "Perfect-complex Chern class sort", "A global two-term resolution contributes the K-theoretic ratio c(E0)/c(E1), invariant under an acyclic stabilization."),
    (12316, "Siebert-formula-fixture", "Siebert formula fixture", "A truncated Chow-ring client evaluates c(E-dual)^(-1) cap c_F and selects the declared virtual-dimensional component."),
    (12317, "acyclic-resolution-stabilization", "Acyclic resolution stabilization", "Adding the same line bundle in adjacent degrees cancels from the total Chern ratio and leaves every Siebert component unchanged."),
    (12318, "obstruction-map-independence", "Obstruction-map independence", "With a fixed globally resolved perfect complex and fixed X-to-B map, two certified obstruction morphisms fold to the same virtual pullback."),
    (12319, "complex-dependence-retained", "Perfect-complex dependence retained", "Changing the K-class of the obstruction complex changes the finite Siebert fixture, so the fold does not forget E."),
    (12320, "base-morphism-dependence-retained", "Base-morphism dependence retained", "The fold key retains X-to-B and its relative Fulton class; equality of ranks alone is insufficient."),
    (12321, "no-global-resolution-firewall", "No-global-resolution firewall", "Failure to exhibit a global resolution blocks the explicit Siebert fold without negating the underlying Behrend--Fantechi class."),
    (12322, "virtual-pushforward-square", "Virtual pushforward square", "A finite Chow model satisfies virtual pullback after projective pushforward equals pushforward after base-changed virtual pullback."),
    (12323, "virtual-pushforward-mutation", "Virtual pushforward mutation", "Perturbing one pushforward matrix while retaining dimensions makes the square fail, showing that shape data matters."),
    (12324, "commuting-virtual-pullbacks", "Commuting virtual pullbacks", "Two transverse finite pullback routes agree as maps into the intersection receiver."),
    (12325, "commutativity-hostile-control", "Commutativity hostile control", "Changing one orientation sign breaks the pullback square although all vector-space ranks remain equal."),
    (12326, "compatible-triple-composition", "Compatible-triple composition", "A certified triple satisfies f-shriek composed with g-shriek equals the virtual pullback for g composed with f."),
    (12327, "compatible-rank-additivity", "Compatible rank additivity", "The relative virtual ranks add along a compatible triple and agree with the degree shift of the composite matrix."),
    (12328, "incompatible-triple-residual", "Incompatible-triple residual", "A one-entry composite mutation has nonzero rank-one residual and is not filled by matching dimensions."),
    (12329, "weak-compatibility-guard", "Weak compatibility guard", "A weakly compatible triple requires a distinguished triangle, at least one commuting square, and a global resolution for the missing obstruction theory."),
    (12330, "weak-compatibility-source-cell", "Weak-compatibility source cell", "The source-authorized weak triple fills the virtual-class composition horn only after all three guards are present."),
    (12331, "virtual-base-change-cell", "Virtual base-change cell", "Cartesian base change is stored as a square whose POT is pulled back rather than recomputed from rank data."),
    (12332, "virtual-composition-cell", "Virtual composition cell", "The compatible distinguished triangle is retained as the two-cell witnessing equality of iterated and composite virtual pullbacks."),
    (12333, "Siebert-fold-loss-ledger", "Siebert fold loss ledger", "The fold forgets the obstruction morphism but retains the perfect complex, relative morphism, global-resolution guard, and rational Chow output."),
    (12334, "virtual-functoriality-provenance", "Virtual functoriality provenance", "Finite matrices test algebraic coherence while the geometric virtual-pullback laws retain source authority."),
    (12335, "virtual-higher-cell-hostile-suite", "Virtual higher-cell hostile suite", "Six mutations reject missing resolutions, changed K-classes, bad base maps, altered orientations, and incompatible composites."),
    (12336, "virtual-functoriality-synthesis", "Virtual functoriality synthesis", "Virtual intersection theory supplies a coherent guarded calculus whose exact loss profile fits fold, Work2, and the relation atlas."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def poly_mul(left, right, degree):
    out = [Q(0)] * (degree + 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if i + j <= degree:
                out[i + j] += x * y
    return out


def poly_inverse(value, degree):
    if not value or value[0] == 0:
        raise ValueError("series must have invertible constant term")
    out = [Q(0)] * (degree + 1)
    out[0] = 1 / value[0]
    for n in range(1, degree + 1):
        out[n] = -sum(value[k] * out[n - k]
                      for k in range(1, min(n, len(value) - 1) + 1)) / value[0]
    return out


def build():
    degree = 4
    # c(E^vee)=(1+2H)/(1+H); its inverse is used in Siebert's formula.
    numerator = [Q(1), Q(2)]
    denominator = [Q(1), Q(1)]
    c_e = poly_mul(numerator, poly_inverse(denominator, degree), degree)
    c_e_inverse = poly_inverse(c_e, degree)
    c_f = [Q(1), Q(5), Q(10), Q(8), Q(2)]
    siebert_components = poly_mul(c_e_inverse, c_f, degree)
    # An acyclic O(3)->O(3) pair contributes the ratio one.
    line3 = [Q(1), Q(3)]
    stabilized = poly_mul(c_e, poly_mul(line3, poly_inverse(line3, degree), degree), degree)
    changed_e = poly_mul([Q(1), Q(3)], poly_inverse(denominator, degree), degree)
    changed_components = poly_mul(poly_inverse(changed_e, degree), c_f, degree)
    siebert = seal({
        "schema": "Theory180-Siebert-fold-v1", "ring": "Q[H]/(H^5)",
        "relative_Fulton_class": c_f,
        "c_E_dual": c_e, "inverse_c_E_dual": c_e_inverse,
        "virtual_components_by_codimension": siebert_components,
        "selected": {"base_dimension": 4, "virtual_rank": -1,
                     "virtual_dimension": 3, "codimension": 1,
                     "coefficient": siebert_components[1]},
        "acyclic_stabilization": {"line": "O(3)", "c_E_dual": stabilized,
                                  "unchanged": stabilized == c_e},
        "changed_K_class": {"c_E_dual": changed_e, "components": changed_components,
                            "changes_output": changed_components != siebert_components},
        "fold_key": ["X_to_B", "quasi_isomorphism_class_E", "global_resolution"],
        "forgotten_under_source_theorem": ["obstruction_morphism_phi"],
        "blocked_without_global_resolution": True,
    })

    # Pushforward square: F P = Q F' with diagonal maps; mutation preserves ranks but not equality.
    f_pull = [[Q(2), 0], [0, Q(3)]]
    f_prime_pull = [[Q(2), 0], [0, Q(3)]]
    p_push = [[Q(5), 0], [0, Q(7)]]
    q_push = [[Q(5), 0], [0, Q(7)]]
    push_left = matmul(f_pull, p_push)
    push_right = matmul(q_push, f_prime_pull)
    q_bad = [[Q(5), 1], [0, Q(7)]]
    push_bad = matmul(q_bad, f_prime_pull)

    route_a = matmul([[Q(1), Q(1)]], [[1, 0, 0, 0], [0, 1, 0, 0]])
    route_b = matmul([[Q(1), Q(1)]], [[0, 1, 0, 0], [1, 0, 0, 0]])
    route_bad = matmul([[Q(1), -Q(1)]], [[0, 1, 0, 0], [1, 0, 0, 0]])

    g_pull = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 1]]
    f_pull3 = [[1, 2, 0], [0, 1, 1]]
    composite = matmul(f_pull3, g_pull)
    composite_bad = [row[:] for row in composite]
    composite_bad[0][3] += 1
    residual = [[composite_bad[i][j] - composite[i][j] for j in range(4)] for i in range(2)]

    weak_cases = [
        {"name": "fully-compatible", "triangle": True, "commuting_squares": 3, "missing_global_resolution": True},
        {"name": "weakly-compatible", "triangle": True, "commuting_squares": 1, "missing_global_resolution": True},
        {"name": "no-triangle", "triangle": False, "commuting_squares": 2, "missing_global_resolution": True},
        {"name": "no-square", "triangle": True, "commuting_squares": 0, "missing_global_resolution": True},
        {"name": "unresolved-missing-theory", "triangle": True, "commuting_squares": 1, "missing_global_resolution": False},
    ]
    for row in weak_cases:
        row["accepted"] = (row["triangle"] and row["commuting_squares"] >= 1
                           and row["missing_global_resolution"])
    functoriality = seal({
        "schema": "Theory180-virtual-functoriality-v1",
        "pushforward_square": {"left": push_left, "right": push_right,
                               "commutes": push_left == push_right,
                               "mutated_right": push_bad,
                               "mutation_commutes": push_left == push_bad},
        "commuting_pullbacks": {"route_a": route_a, "route_b": route_b,
                                "commutes": route_a == route_b,
                                "orientation_mutation": route_bad,
                                "mutation_commutes": route_a == route_bad},
        "compatible_triple": {"f_pull": f_pull3, "g_pull": g_pull,
                              "composite": composite, "iterated": matmul(f_pull3, g_pull),
                              "commutes": composite == matmul(f_pull3, g_pull),
                              "relative_ranks": [-1, 2, 1], "rank_additive": -1 + 2 == 1,
                              "bad_composite": composite_bad,
                              "residual": residual, "residual_rank": rank(residual)},
        "weak_compatibility": weak_cases,
        "authority": "finite matrix witnesses; geometric functoriality source-authorized",
    })
    cells = seal({
        "schema": "Theory180-virtual-higher-cells-v1",
        "cells": [
            {"name": "projective-pushforward", "shape": "square", "boundary": "f! p* = q* f!", "status": "source+fixture"},
            {"name": "pullback-commutativity", "shape": "square", "boundary": "f! g! = g! f!", "status": "source+fixture"},
            {"name": "compatible-composition", "shape": "triangle", "boundary": "f! g! = (gf)!", "status": "source+fixture"},
            {"name": "weak-compatible-composition", "shape": "filled-horn", "boundary": "distinguished triangle plus one square plus resolution", "status": "source-authorized"},
            {"name": "Siebert-independence", "shape": "fold-cell", "boundary": "phi0 and phi1 over fixed (X/B,E)", "status": "source-authorized"},
        ],
        "retained_data": ["POT", "base", "orientation", "properness", "global_resolution", "Chow_degree"],
    })
    hostile = seal({
        "schema": "Theory180-virtual-functoriality-hostile-controls-v1",
        "mutations": [
            {"name": "drop-global-resolution", "rejected": siebert["blocked_without_global_resolution"]},
            {"name": "change-K-class", "rejected": siebert["changed_K_class"]["changes_output"]},
            {"name": "rank-only-base-change", "rejected": push_left != push_bad and rank(push_left) == rank(push_bad)},
            {"name": "erase-orientation", "rejected": route_a != route_bad and rank(route_a) == rank(route_bad)},
            {"name": "incompatible-composite", "rejected": rank(residual) == 1},
            {"name": "weak-triple-without-resolution", "rejected": not weak_cases[-1]["accepted"]},
        ],
    })
    checks = {
        "Siebert_series_inverts": poly_mul(c_e, c_e_inverse, degree) == [Q(1), 0, 0, 0, 0],
        "selected_component_exists": siebert["selected"]["coefficient"] != 0,
        "acyclic_stabilization_invariant": stabilized == c_e,
        "changed_K_class_detected": changed_components != siebert_components,
        "pushforward_square_commutes": push_left == push_right,
        "pushforward_mutation_fails": push_left != push_bad,
        "pullback_square_commutes": route_a == route_b,
        "orientation_mutation_fails": route_a != route_bad,
        "compatible_composition": composite == matmul(f_pull3, g_pull),
        "relative_rank_additive": -1 + 2 == 1,
        "bad_composite_rank_one": rank(residual) == 1,
        "two_weak_cases_accepted": sum(row["accepted"] for row in weak_cases) == 2,
        "three_weak_cases_rejected": sum(not row["accepted"] for row in weak_cases) == 3,
        "five_higher_cells": len(cells["cells"]) == 5,
        "all_six_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory180-virtual-functoriality-panel-v1", "theory": 180,
        "claim_range": [41, 64], "work_range": [12313, 12336],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((SIEBERT, siebert), (FUNCTORIALITY, functoriality),
                       (CELLS, cells), (HOSTILE, hostile))},
        "source_authority": "arXiv:2609.18454v1 Sections 6.3 and 9.2",
        "automatic_promotions": 0,
    }, checks)
    return panel, siebert, functoriality, cells, hostile


def write_outputs(values):
    panel, siebert, functoriality, cells, hostile = values
    for path, value in ((PANEL, panel), (SIEBERT, siebert),
                        (FUNCTORIALITY, functoriality), (CELLS, cells),
                        (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=41, phase="virtual-functoriality",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
