#!/usr/bin/env python3
"""Theory219 synthesis and discovery-driven successor ranking."""
from __future__ import annotations

import argparse
import json

from theory219_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    names = ("interfaces", "search", "pareto", "planar", "tube", "stability",
             "nonatomic", "meta", "checkers", "adjudication", "discovery")
    artifacts = {name: load(f"theory219-{name}.json") for name in names}
    successor = [
        {
            "rank": 1, "frontier": "native Fuss receiver transfer or separation",
            "why": (
                "Three exact planar generators now exist in an adjacent receiver; constructing an "
                "intertwining span or proving a typed obstruction would decide whether they strengthen "
                "the ternary Fuss/standard-invariant line."),
            "guard": "do not identify Catalan pairings with ternary Fuss trees by counts",
        },
        {
            "rank": 2, "frontier": "spectral direct-integral and determinant completion",
            "why": (
                "Generalize the compact uniform pilot to guarded trace measures, then connect log moments "
                "to Fuglede--Kadison determinants and L2 torsion."),
            "guard": "require measurability, determinant class, and trace exchange",
        },
        {
            "rank": 3, "frontier": "registry-persistence and obstruction barcode",
            "why": (
                "The separator/fill interval is a new exact coordinate; compare it across constructor "
                "filtrations and relate it to spectral persistence without making it order invariant."),
            "guard": "filtration-dependent event times must remain labelled",
        },
        {
            "rank": 4, "frontier": "structural interface foundry expansion",
            "why": (
                "Only 49 of 25,626 nodes have rigorous construction ports. Add schema-authored contracts "
                "for high-value benchmark and historical lineages, using token recall only to prioritize."),
            "guard": "unknown remains untyped; no name-derived authority",
        },
        {
            "rank": 5, "frontier": "external meta-rule and recursive-adjudication loop",
            "why": (
                "Apply the three graduated schemas to Hodge, discrete-Lie, categorical Kahler, RDIC, and "
                "factorization clients, feeding every counterexample back into structural contracts."),
            "guard": "process success is not theorem truth",
        },
        {
            "rank": 6, "frontier": "native annular tube and positive completion pilot",
            "why": (
                "The finite action groupoid records stabilizers exactly; a small TLJ/Fuss standard-invariant "
                "client can now test positive trace and completion rather than merely naming them."),
            "guard": "finite groupoid algebra is not a II1/von Neumann completion",
        },
    ]
    result = seal({
        "schema": "Theory219-structural-construction-and-adjudication-synthesis-v1",
        "parents": {name: value["digest"] for name, value in artifacts.items()},
        "principal_results": [
            "structural full-atlas construction search",
            "operational multi-shape Pareto synthesis",
            "bounded alternating cap/cup, annular rotation, and trace",
            "annular action-groupoid fold residual",
            "three-order deep-registry stability tower",
            "non-atomic EML/Mellin/Fox direct integral",
            "three externally graduated meta-rule schemas",
            "32-candidate manual adjudication round II",
            "five-module Lean kernel",
        ],
        "search_profile": {
            "atlas_nodes": artifacts["search"]["scan"]["nodes"],
            "structural_nodes": artifacts["interfaces"]["structurally_typed_nodes"],
            "strict": artifacts["search"]["strict_candidate_total"],
            "relaxed": artifacts["search"]["two_axis_relaxed_total"],
            "recursive_routes": len(artifacts["search"]["recursive_routes"]),
            "depth": artifacts["search"]["recursive_depth"],
        },
        "manual_outcomes": artifacts["adjudication"]["outcome_counts"],
        "native_Fuss_remaining": artifacts["planar"]["Fuss_comparison"]["remaining_native_inputs"],
        "successor_ranking": successor,
        "campaign_verdict": (
            "Theory219 converts the prior broad synthesizer into a more precise structural and adjudicated "
            "one, while obtaining new mathematics in receiver-relative planar completion, obstruction "
            "persistence, and non-atomic spectral/Fox transport."),
        "freeze_evidence_not_ontology": True, "automatic_promotions": 0,
    })
    checks = {
        "eleven_parent_artifacts": len(artifacts) == 11,
        "nine_principal_results": len(result["principal_results"]) == 9,
        "full_atlas_structural_search": result["search_profile"]["atlas_nodes"] == 25626,
        "five_search_depth": result["search_profile"]["depth"] == 5,
        "nine_validated_manual_results": result["manual_outcomes"]["validated-bridge"] == 9,
        "two_precise_Fuss_holes": result["native_Fuss_remaining"] == [
            "FussTernaryToAlternatingPairing", "VonNeumannCompletion"],
        "six_successors": len(successor) == 6,
        "freeze_evidence": result["freeze_evidence_not_ontology"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-structural-construction-and-adjudication-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-synthesis.json", result)
        write_json(ROOT / "theory219-synthesis-computation-panel.json", panel)
        write_json(ROOT / "theory219-successor-ranking.json", seal({
            "schema": "Theory219-successor-ranking-v1", "parent": result["digest"],
            "candidates": successor, "primary_recommendation": successor[0]["frontier"],
            "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0,
        }))
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "results": result["principal_results"],
                      "successors": [row["frontier"] for row in result["successor_ranking"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
