#!/usr/bin/env python3
"""Guarded synthesis of the Theory232 explicit-realization campaign."""
from __future__ import annotations

import argparse
import json

from theory232_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


INPUTS = (
    "theory232-fermat-cycles.json", "theory232-db-path.json",
    "theory232-parahoric-shadow.json", "theory232-schober-category.json",
    "theory232-nuclear-exchange.json", "theory232-search.json",
    "theory232-adjudication.json", "theory232-halo.json",
    "theory232-corpus.json", "theory232-independent-reconstruction.json",
    "theory232-lean-build-receipt.json", "theory232-review.json",
)


def build(write=False):
    inputs = {path: load(path) for path in INPUTS}
    discoveries = [
        {"id": "T232-D1", "name": "Fermat plane intersection kernel", "authority": "finite-exact algebraic geometry", "statement": "the 512 paired-coordinate planes on the Fermat octic have intersection numbers 0,1,-6,43 according to zero, one, two, or three matching coordinate pairs"},
        {"id": "T232-D2", "name": "explicit rank-343 primitive cycle lattice", "authority": "finite-exact", "statement": "343 signed eight-plane cycles are primitive and have nondegenerate Hodge intersection matrix 64(I+J) tensor cubed"},
        {"id": "T232-D3", "name": "cycle--Euler--Hodge comparison diagram", "authority": "mixed exact/source", "statement": "the 512x343 cycle matrix C gives H=C^TQC, its normalized Hodge matrix is the Theory231 tensor Gram, and both root-invariant exceptional Euler rows annihilate C"},
        {"id": "T232-D4", "name": "special-fibre transport separator", "authority": "exact negative boundary", "statement": "a native Fermat cycle theorem does not supply a flat spread, very-general cycle, or boundary-bulk class identification"},
        {"id": "T232-D5", "name": "finite DB interval contraction", "authority": "finite-exact", "statement": "evaluation, affine section, and polynomial integration homotopy give an exact contraction with side conditions through the audited polynomial window"},
        {"id": "T232-D6", "name": "native cyclic companion in the DB source", "authority": "finite-exact", "statement": "the six Theory231 generators occur as normalized cyclic chains in the finite Tate path algebra and satisfy the b/B mixed identity"},
        {"id": "T232-D7", "name": "relative/ambient cyclic separator", "authority": "finite-exact negative", "statement": "r and 1|r are relative to A to A/(r), while alpha|beta and beta|alpha are ambient chains and cannot be individually coerced into the relative complex"},
        {"id": "T232-D8", "name": "finite parahoric groupoid realization", "authority": "finite-exact", "statement": "the rank-128 receiver is the action-groupoid algebra M8(Q) plus M8(Q), Morita equivalent to Rep_Q(C2)"},
        {"id": "T232-D9", "name": "isotropy trace separator", "authority": "finite-exact", "statement": "trivial and sign local systems have the same object ranks but opposite nontrivial isotropy traces, proving that the bare fold loses functional data"},
        {"id": "T232-D10", "name": "Hecke--Weil--Newton finite shadow", "authority": "finite-exact guarded", "statement": "the eight-dimensional Hecke corner and external tame-Weil/Newton extension are associative and typed, while five geometric interfaces remain named"},
        {"id": "T232-D11", "name": "categorified four-cut square", "authority": "finite categorical exact", "statement": "24 semisimple categories carry explicit rotation, contravariant duality, bidual, and cut natural transformations"},
        {"id": "T232-D12", "name": "dicyclic coherence obstruction", "authority": "finite categorical exact plus kernel", "statement": "a nontrivial rational two-cocycle satisfies all 110592 pentagons, while a local sign edit fails and rational trivialization is obstructed"},
        {"id": "T232-D13", "name": "decategorification separator", "authority": "finite-exact", "statement": "trivial and dicyclic coherences have identical objects and K0 action but different categorical data"},
        {"id": "T232-D14", "name": "native nuclear category exchange", "authority": "source-scoped theorem plus standard categorical proof", "statement": "the almost solid category of a perfectoid affinoid is a dualizable D_nuc-linear category, so tensoring by it preserves every small inverse limit"},
        {"id": "T232-D15", "name": "duality-level separator", "authority": "source-scoped negative guard", "statement": "category dualizability, object dualizability, finite Tor amplitude, nuclearity, perfectoidness, and Sen-map surjectivity are distinct"},
        {"id": "T232-D16", "name": "witness-complete realization schema", "authority": "manually adjudicated schema", "statement": "a source, carrier, finite witness matrix, hostile quotient, and named native debt form a reusable realization pattern across all five clients"},
        {"id": "T232-D17", "name": "recursive foundry expansion", "authority": "checked proposal plus manual adjudication", "statement": "303 rules retain 41 candidates, recover six masked routes, reject ten hostile erasures, and place every candidate in an authority tier"},
        {"id": "T232-D18", "name": "kernel and reconstruction envelope", "authority": "kernel-checked plus independent review", "statement": "38 Lean theorems, five exact rebuilds, twelve green panels, and corpus/halo guards make every finite advance independently recoverable"},
    ]
    consequences = [
        "The Hodge benchmark gains the first honest rank-343 algebraic-cycle realization in this lineage, but only on the Fermat special fibre.",
        "The previously symbolic matrix-factorization Gram now has a geometric Hodge-intersection counterpart, making the missing boundary-bulk identification sharply testable.",
        "The DB line advances from a finite cyclic companion to a native interval-path source; the remaining gap is geometric and all-degree, not merely algebraic bookkeeping.",
        "The Work2 observer/free/native distinction is visible in all five clients: finite vanishing, formal attachment, and native geometric realization remain separate.",
        "The Langlands/discrete-Lie line gains an actual equivariant sheaf/function and Hecke realization of the minimal receiver, with isotropy as an indispensable fold residual.",
        "Categorical Kahler search gains a genuine coherence class invisible to objects and K0, showing exactly why set-level address actions were insufficient.",
        "The condensed-perfectoid line closes the category-level nuclear tensor/limit exchange while making the object-level question more precise.",
        "Factorization, fold, ETP, and object-per-dimension meet in the cycle matrix C, intersection kernel Q, Euler annihilator, and typed residuals without carrier collapse.",
        "Search gains witness matrices and hostile projections as first-class construction criteria rather than relying on semantic resemblance.",
        "The benchmark halo improves in structural resolution but correctly records zero hard discharges.",
    ]
    successors = [
        {"rank": 1, "name": "boundary--bulk plane identification", "scope": "compute one labelled matrix-factorization Chern/boundary-bulk class against the explicit plane basis and test equivariant propagation"},
        {"rank": 2, "name": "flat-spread or correspondence transport", "scope": "construct a guarded family or correspondence carrying a nontrivial portion of the 343-cycle lattice beyond the Fermat fibre"},
        {"rank": 3, "name": "geometric DB comparison", "scope": "replace the finite Tate algebra by the benchmark mixed-Hodge diagram and extend the multiplicative Guccione retract beyond the audited window"},
        {"rank": 4, "name": "finite-link to parahoric functor", "scope": "construct the first geometric restriction into the motivic Hecke category before composing Weil, Satake, and Newton interfaces"},
        {"rank": 5, "name": "source schober attachment", "scope": "attach one periodic SOD or spherical monad to the dicyclic categorical shadow and compare its coherence class"},
        {"rank": 6, "name": "object-level solid duality", "scope": "identify a compact dualizable nuclear object and prove its completed tensor/tower exchange without upgrading arbitrary objects"},
        {"rank": 7, "name": "witness-foundry recursion", "scope": "search for explicit C^TQC, trace-character, cocycle, or contraction witnesses in underconnected atlas charts and adjudicate every proposal"},
        {"rank": 8, "name": "blind halo and broad corpus continuation", "scope": "retain fresh blind benchmark attacks and read-only 2026 corpus intake as orthogonal sources of surprise"},
    ]
    formal = inputs["theory232-lean-build-receipt.json"]
    result = seal({
        "schema": "Theory232-guarded-synthesis-v1",
        "input_digests": {path: value["digest"] for path, value in inputs.items()},
        "campaign_thesis": "a symbolic comparison becomes mathematically useful when it is realized by an explicit carrier and witness matrix, challenged by a destructive quotient, and published together with the exact native interface still missing",
        "discoveries": discoveries, "cross_lineage_consequences": consequences,
        "search_summary": inputs["theory232-adjudication.json"]["summary"],
        "benchmark_summary": inputs["theory232-halo.json"]["summary"],
        "formal_summary": {"declarations": formal["declaration_count"],
                           "theorems": formal["theorem_count"],
                           "unexpected_axioms": formal["unexpected_axioms"]},
        "ranked_successors": successors,
        "not_claimed": [
            "a flat spread of the 343 cycles or the classical Hodge conjecture for a very-general octic",
            "an identification of each plane cycle with its matrix-factorization boundary-bulk class",
            "a full geometric Deligne--Beilinson comparison or all-degree filtered Guccione theorem",
            "a geometric parahoric restriction, normalized Satake map, or stabilized Newton trace formula",
            "a geometric perverse schober, spherical-monad realization, or categorical Kahler conjecture",
            "arbitrary object-level tensor/inverse-limit exchange in the nuclear solid category",
            "a standing benchmark hard discharge or automatic ontology promotion",
        ],
        "verdict": "major explicit-realization advance: one new rank-343 special-fibre cycle theorem and four native comparison clients, with every geometric promotion boundary retained",
        "automatic_promotions": 0,
    })
    checks = {
        "all_inputs_valid": all(valid_digest(value) for value in inputs.values()),
        "eighteen_discoveries": len(discoveries) == 18,
        "ten_consequences": len(consequences) == 10,
        "eight_ranked_successors": [row["rank"] for row in successors] == list(range(1, 9)),
        "forty_one_adjudicated": result["search_summary"]["search_candidates"] == 41,
        "fifteen_benchmarks_open": result["benchmark_summary"]["hard_obligations"] == 15 and result["benchmark_summary"]["hard_discharges"] == 0,
        "thirty_eight_Lean_theorems": result["formal_summary"]["theorems"] == 38 and not result["formal_summary"]["unexpected_axioms"],
        "seven_claims_withheld": len(result["not_claimed"]) == 7,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-synthesis.json", result)
        write_json(ROOT / "theory232-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": len(result["discoveries"]),
                      "successors": [row["name"] for row in result["ranked_successors"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
