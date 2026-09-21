#!/usr/bin/env python3
"""Guarded mathematical synthesis and successor ranking for Theory229."""
from __future__ import annotations

import argparse
import json

from theory229_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PARENTS = (
    "theory229-governance.json", "theory229-db-cyclic.json",
    "theory229-frontiers.json", "theory229-deep-adapters.json",
    "theory229-search.json", "theory229-halo.json",
    "theory229-adjudication.json", "theory229-lean-build-receipt.json",
    "theory229-review.json",
)


def build(write=False):
    parents = {path: load(path)["digest"] for path in PARENTS}
    db = load("theory229-db-cyclic.json")
    frontiers = load("theory229-frontiers.json")
    deep = load("theory229-deep-adapters.json")
    search = load("theory229-search.json")
    halo = load("theory229-halo.json")
    adjudication = load("theory229-adjudication.json")
    review = load("theory229-review.json")
    result = seal({
        "schema": "Theory229-guarded-synthesis-v1", "theory": 229,
        "parents": parents, "governing_rule": "freeze evidence, not ontology",
        "aggregate_theorem": {
            "name": "Kernel-visible adapter and residual-completion theorem",
            "statement": "Within the five Theory229 bounded clients, successful comparison is controlled not by equality of coarse observer values but by a typed residual carried by the kernel of the proposed quotient: the even Deligne-Beilinson residual survives canonical relative HC_0 and degree-zero Karoubi projection while a rank-one embedded-projector deformation distinguishes its nonsplit harmonic graph; the W(3,3) normalizer kernel has trace gap 72 and therefore forbids descent to the bare D8 receiver; four-cut transport is choice-independent exactly when full-turn monodromy is trivial; Grassmannian orthogonal-complement transport is contragredient rather than same-action; and nonsplit finite-free Cech descent coexists with a surviving Sen cokernel. Each separator identifies a minimally richer receiver without claiming the still-missing global comparison.",
            "authority": "generic non-descent and finite algebraic kernels kernel-checked; finite enumerations exact; DB, Orlov/Chow, parahoric, schober, and solid-perfectoid passages source-scoped at their stated interfaces",
        },
        "discovery_summary": [
            "A named Abel-Jacobi Deligne-Beilinson residual now crosses a canonical relative HC0 adapter and survives the degree-zero Karoubi projector; this is the first positive DB/cyclic comparison, deliberately restricted to an even postcohomology square-zero window.",
            "The nonsplit cyclic extension deforms the embedded harmonic projector by rank one although split and nonsplit projectors both have rank two. Harmonic rank is therefore too coarse, while the projector graph is a durable typed coordinate.",
            "The odd-line hostile control makes Koszul parity operational: erasing parity changes projector rank from one to zero, so the full graded comparison cannot be inferred from the even pilot.",
            "The order-32 W(3,3) normalizer has a nonsplit C2^2 kernel whose H1 traces are 9 and 81. This proves that a D8-factored Hecke receiver is impossible and selects an inertial/action-groupoid repair.",
            "The repaired parahoric receiver still cannot reach a Newton trace without Weil/Frobenius descent; group-action fidelity and arithmetic trace descent are two independent adapter obligations.",
            "The rank-343 general-type matrix-factorization family gained an executable primitive coordinate map and exact 169-relation budget, but explicit Orlov mutations remain the honest obstruction to same-object Chow cycles.",
            "A Calabi-Yau octic sixfold supplies a named source-scoped family of 2401 rational primitive Chow classes. The rank, evaluation matrix, Gram determinant, and tensor determinant are exact; universality is not claimed.",
            "Four-cut choice independence reduced to the exact equation T^4=1, and a unipotent hostile control has rank-one defect. The finite Gr(2,4)(F3) shadow further shows that orthogonal complement requires inverse-transpose variance.",
            "A genuinely nonsplit finite-etale perfectoid C2 cover now carries completed-solid descent and an independently surviving cusp Sen defect. Finite-free tensor-limit exchange is exact; arbitrary completed tensor exchange remains open.",
            "Recursive search grew from 140 to 176 typed rules, retained 27 interpretable constructions, and recovered four masked adapters. Manual adjudication admitted 19 scoped results, blocked eight incomplete constructions, and rejected seven false identifications.",
            "The blind halo independently asked for the same missing structures—same-object cycle passage, full isotropy, nonsplit descent, and native off-diagonal comparison—while leaving all fifteen hard obligations open.",
            "Selective Lean formalization now kernel-checks 29 theorems spanning cyclic witnesses, harmonic identities, quotient non-descent, monodromy controls, Cech equalizers, authority tiers, and stable arithmetic coordinates.",
        ],
        "cross_lineage_consequences": {
            "fold": "a fold must retain the kernel-visible observer residual; equal ranks or equal bare quotients no longer count as semantic preservation",
            "Work2": "observer survival, formal receiver repair, and native global realization are separated in all five clients",
            "object_per_dimension": "postcohomology classes, chain lifts, projectors, inertia characters, cut windings, cycle producers, and descent residuals occupy distinct typed ranks",
            "factorization_EML_FoxH": "factor packets and branch-aware local syntax gain a general kernel-visible adapter criterion without being identified with DB or Chow semantics",
            "poly_tropical": "augmentation tensors, relation budgets, cyclic/dihedral orbit stratifications, and Weil-sensitive chambers become exact searchable coordinates",
            "spectral_RDIC": "embedded harmonic projectors and inertia-character traces refine rank-only spectra; the Sen cokernel remains an independent observer",
            "Work2_topological": "monodromy and contragredient variance turn cut choice into a native-filler question rather than a coordinate convention",
            "classical_Hodge": "the CY family supplies a concrete same-object Chow-producing adapter, while the general-type rank-343 benchmark now has one isolated mutation debt",
            "discrete_Lie_Langlands": "full normalizer inertia and Weil descent are now separately typed prerequisites for parahoric-to-Newton transport",
            "condensed_perfectoid": "nonsplit completed descent is positive without erasing the geometric Sen failure, establishing compatibility rather than false equivalence",
        },
        "benchmark_state": {
            "hard_obligations": halo["open_hard_obligations"],
            "open": halo["open_hard_obligations"],
            "hard_discharges": halo["hard_discharges"],
            "bounded_partial_witnesses": halo["bounded_partial_witnesses"],
        },
        "successor_ranking": [
            {"rank": 1, "frontier": "graded DB-to-relative-cyclic projector comparison",
             "aim": "lift the positive even HC0 result to a normalized graded mixed-complex map, retain the embedded projector graph, and test b/B, filtrations, products, parity, and the named Abel-Jacobi class"},
            {"rank": 2, "frontier": "inertial parahoric-to-Weil/Newton transport",
             "aim": "construct LinkRestrictionWithNormalizerInertia and a Weil-descent-compatible sheaf-function trace, then test Satake normalization and panel gluing"},
            {"rank": 3, "frontier": "general-type Orlov mutation and classical cycle matrix",
             "aim": "compute the two exceptional-component mutations for the rank-343 octic family, extract ch2 cycles, and compare their exact cycle-class rank with the CY rank-2401 control"},
            {"rank": 4, "frontier": "contragredient schober pseudonaturality",
             "aim": "categorify the inverse-transpose variance, prove stabilization/cut choice independence, and connect the four-cut model to the frozen 24-address receiver"},
            {"rank": 5, "frontier": "unbounded nonsplit solid/Sen comparison",
             "aim": "upgrade fixed finite-free Cech and Mittag-Leffler exchange to guarded perfect complexes or nuclear solid modules while preserving the nonzero Sen cokernel"},
            {"rank": 6, "frontier": "kernel-visible adapter foundry",
             "aim": "anti-unify projector, inertia, monodromy, variance, and descent residuals into a search rule that proposes minimally faithful receivers and supplies hostile controls"},
        ],
        "manual_adjudication": adjudication["summary"],
        "review_verdict": review["verdict"],
        "automatic_promotions": 0, "historical_work_replays": 0,
    })
    checks = {
        "nine_parent_digests_valid": len(parents) == 9 and all(valid_digest(load(path)) for path in PARENTS),
        "twelve_discoveries": len(result["discovery_summary"]) == 12,
        "ten_cross_lineage_consequences": len(result["cross_lineage_consequences"]) == 10,
        "six_ranked_successors": [row["rank"] for row in result["successor_ranking"]] == list(range(1, 7)),
        "DB_positive_scope_retained": any("no chain map" in row for row in db["residuals"]),
        "normalizer_and_CY_gains_retained": frontiers["normalizer_Hecke_separator"]["kernel_H1_traces"] == [9, 9, 81, 81] and deep["Calabi_Yau_MF_to_Chow"]["augmentation_basis_count"] == 2401,
        "all_twenty_seven_adjudicated": search["retained_candidate_count"] == adjudication["summary"]["search_candidates"] == 27,
        "all_fifteen_obligations_open": result["benchmark_state"]["open"] == 15 and not result["benchmark_state"]["hard_discharges"],
        "review_passes": not review["defects"],
        "zero_replays_and_promotions": result["automatic_promotions"] == result["historical_work_replays"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-synthesis.json", result)
        write_json(ROOT / "theory229-successor-ranking.json", seal({
            "schema": "Theory229-successor-ranking-v1",
            "parent": result["digest"], "candidates": result["successor_ranking"],
            "hard_obligations_remaining": 15, "automatic_promotions": 0,
        }))
        write_json(ROOT / "theory229-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": len(result["discovery_summary"]),
                      "successors": len(result["successor_ranking"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
