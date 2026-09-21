#!/usr/bin/env python3
"""Guarded synthesis of the Theory231 observer-minimal realization campaign."""
from __future__ import annotations

import argparse
import json

from theory231_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


INPUTS = (
    "theory231-db-companion.json", "theory231-orlov-symmetry.json",
    "theory231-hecke-receiver.json", "theory231-tower-exchange.json",
    "theory231-schober-coherence.json", "theory231-search.json",
    "theory231-adjudication.json", "theory231-halo.json",
    "theory231-corpus.json",
    "theory231-independent-reconstruction.json", "theory231-lean-build-receipt.json",
    "theory231-review.json",
)


def build(write=False):
    inputs = {path: load(path) for path in INPUTS}
    discoveries = [
        {"id": "T231-D1", "name": "minimal DB companion necessity", "authority": "finite-exact-and-kernel-checked",
         "statement": "a nonzero Connes image forces a degree-one source generator; the two-term r-to-eta companion is minimal"},
        {"id": "T231-D2", "name": "finite product-closed DB companion", "authority": "finite-exact",
         "statement": "six generators close the even normalized product homotopy under b and B, with mixed identities exact in degrees zero through two"},
        {"id": "T231-D3", "name": "Koszul parity separator", "authority": "finite-exact-negative",
         "statement": "the even closure cannot be extended by forgetting grading because the odd-line cyclic projector changes rank"},
        {"id": "T231-D4", "name": "root-symmetry Euler theorem", "authority": "source-scoped-plus-formal",
         "statement": "canonical residue-field exceptionals have root-invariant Euler rows, hence constant rows on all 512 root-labelled factorizations"},
        {"id": "T231-D5", "name": "rank-343 augmentation annihilation", "authority": "finite-exact",
         "statement": "constant Euler rows annihilate every signed augmentation tensor, eliminating the apparent 1024-entry Euler calculation"},
        {"id": "T231-D6", "name": "identity Orlov projection on primitives", "authority": "mixed-exact-source",
         "statement": "the two-exceptional Orlov correction is zero on the primitive lattice, so all 343 generators survive unchanged numerically"},
        {"id": "T231-D7", "name": "same-object symbolic CH2 producer", "authority": "source-scoped",
         "statement": "projected perfect K-classes and primitive Chern-two subtraction give a rank-343 symbolic family on the same octic fourfold"},
        {"id": "T231-D8", "name": "native minimal convolution receiver", "authority": "finite-exact",
         "statement": "the order-16 H1-minimal quotient gives a rank-128 action-groupoid algebra between the rank-256 full and rank-64 bare receivers"},
        {"id": "T231-D9", "name": "inflation ideal and coefficient wall", "authority": "finite-exact",
         "statement": "full-to-minimal arrows have fibre two and kernel ideal z-1; the split idempotents appear only after inverting two"},
        {"id": "T231-D10", "name": "typed Weil/Newton extension", "authority": "finite-exact-control",
         "statement": "the tame semidirect law and external Newton pointwise algebra extend the receiver without identifying isotropy, inertia, or Newton sorts"},
        {"id": "T231-D11", "name": "dualizable tensor-limit exchange", "authority": "standard-categorical-plus-exact-controls",
         "statement": "tensoring by a dualizable object preserves every tower limit because it is also a right adjoint; every perfect complex is an instance"},
        {"id": "T231-D12", "name": "finite-Tor boundary", "authority": "source-scoped-plus-negative-control",
         "statement": "finite Tor amplitude preserves the pinned completed-base-change conclusion but does not imply arbitrary inverse-limit exchange"},
        {"id": "T231-D13", "name": "24-address contragredient coherence", "authority": "finite-exact",
         "statement": "on 3120 addressed Grassmannian objects, duality and cut rotation satisfy D squared equals one and DTD equals T inverse"},
        {"id": "T231-D14", "name": "four-cut lift residual", "authority": "finite-exact",
         "statement": "the 24 addresses form four cut classes with six lifts each, quantifying exactly what the four-cut quotient forgets"},
        {"id": "T231-D15", "name": "observer-minimal realization schema", "authority": "manually-adjudicated-schema",
         "statement": "source companions, symmetry annihilators, action-kernel quotients, dualizable exchange, and addressed variance anti-unify without carrier collapse"},
        {"id": "T231-D16", "name": "recursive foundry and formal shadow", "authority": "checked-proposal-plus-kernel",
         "statement": "35 candidates, six masked recoveries, eight hostile erasures, complete adjudication, and 27 Lean theorems make the new schema executable and auditable"},
    ]
    consequences = [
        "The DB line advances from a necessary hole to a minimal native finite source and a product-closed even model; only the geometric filtered comparison remains.",
        "The Hodge line no longer needs brute-force exceptional Euler tables on the rank-343 primitive lattice; symmetry is the stronger invariant.",
        "The factorization line gains a useful rule: canonical exceptional observers factor through root orbits and therefore vanish on augmentation tensors.",
        "Object-per-dimension gains an exact example where Tate weight two coexists with chain degrees zero, one, and two without conflation.",
        "The fold line gains two quantified residuals: a central two-sheeted inflation fibre and a six-lift cut fibre.",
        "The Work2 distinction remains decisive: observer-annihilation or finite coherence does not manufacture a geometric DB comparison, parahoric functor, or schober lift.",
        "The discrete-Lie/Langlands line now has a genuinely convolutional finite coefficient receiver, while six geometric interfaces remain named.",
        "The condensed-perfectoid line gains the correct positive tensor-limit theorem at the dualizable boundary and a sharper finite-Tor nonimplication.",
        "The categorical Kähler line gains a native 24-address dihedral target, shrinking but not solving its pseudonaturality and nonlinear-moment debts.",
        "Reflective search improves because observer kernels can be sought on either side: quotient the acting symmetry or restrict to an augmentation subobject annihilated by invariant observers.",
    ]
    successors = [
        {"rank": 1, "name": "explicit primitive cycle pilot",
         "scope": "materialize a small symmetry-complete subset of the symbolic rank-343 K-classes as algebraic subvarieties and independently compute their CH2-to-Hodge matrix"},
        {"rank": 2, "name": "geometric DB comparison",
         "scope": "map the filtered Tate-graded path cdga into the finite source companion and construct the multiplicative Koszul--Guccione retract"},
        {"rank": 3, "name": "link-to-parahoric realization",
         "scope": "lift the rank-128 convolution receiver to the parahoric motivic category before adding Weil descent, sheaf-function, Satake, and Newton trace"},
        {"rank": 4, "name": "first schober braid square",
         "scope": "attach categories and natural transformations to one four-cut square, compute its two-cocycle, then extend across all 24 addresses"},
        {"rank": 5, "name": "nuclear-solid object duality",
         "scope": "identify a native dualizable tensor factor in the perfectoid benchmark and prove its completed tensor/tower comparison"},
        {"rank": 6, "name": "observer-kernel foundry recursion",
         "scope": "search the global atlas for invariant observers annihilating augmentation-like subobjects and for action kernels producing smaller faithful receivers"},
        {"rank": 7, "name": "broad-corpus challenge",
         "scope": "continue blind benchmark halo and read-only 2026 mirror intake, using new microlocal, parahoric, and nuclear vocabulary without automatic promotion"},
    ]
    formal = inputs["theory231-lean-build-receipt.json"]
    result = seal({
        "schema": "Theory231-guarded-synthesis-v1",
        "input_digests": {path: value["digest"] for path, value in inputs.items()},
        "campaign_thesis": "a comparison becomes native when the smallest source companion, invariant-annihilator subobject, observer-kernel quotient, dualizable guard, or addressed variance datum required by its observer is retained",
        "discoveries": discoveries, "cross_lineage_consequences": consequences,
        "search_summary": inputs["theory231-adjudication.json"]["summary"],
        "benchmark_summary": inputs["theory231-halo.json"]["summary"],
        "formal_summary": {"declarations": formal["declaration_count"], "theorems": formal["theorem_count"],
                           "unexpected_axioms": formal["unexpected_axioms"]},
        "ranked_successors": successors,
        "not_claimed": [
            "a full geometric Deligne--Beilinson chain comparison",
            "explicit rank-343 algebraic subvarieties or the unrestricted Hodge conjecture",
            "a geometric link-to-parahoric or local-global Newton theorem",
            "schober pseudonaturality or braid-cocycle closure",
            "finite-Tor-only arbitrary tensor/inverse-limit exchange",
            "a standing benchmark hard discharge",
            "a universal ontology of observer-minimal objects",
        ],
        "verdict": "major theorem-level finite advance and frontier compression with zero benchmark hard discharges",
        "automatic_promotions": 0,
    })
    checks = {
        "all_inputs_valid": all(valid_digest(value) for value in inputs.values()),
        "sixteen_discoveries": len(discoveries) == 16,
        "ten_consequences": len(consequences) == 10,
        "seven_ranked_successors": [row["rank"] for row in successors] == list(range(1, 8)),
        "thirty_five_adjudicated": result["search_summary"]["search_candidates"] == 35,
        "fifteen_benchmarks_open": result["benchmark_summary"]["hard_obligations"] == 15 and result["benchmark_summary"]["hard_discharges"] == 0,
        "twenty_seven_Lean_theorems": result["formal_summary"]["theorems"] == 27 and not result["formal_summary"]["unexpected_axioms"],
        "seven_claims_withheld": len(result["not_claimed"]) == 7,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-synthesis.json", result)
        write_json(ROOT / "theory231-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "discoveries": len(result["discoveries"]),
                      "successors": [row["name"] for row in result["ranked_successors"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
