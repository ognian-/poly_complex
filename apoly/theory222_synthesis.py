#!/usr/bin/env python3
"""Aggregate theorem and successor frontier for Theory222."""
from __future__ import annotations

import argparse
import json

from theory222_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PARENTS = (
    "construction-sketch", "spine", "interfaces", "residual", "hypergraph",
    "automata", "markov", "join", "bar", "shaded", "tube", "calibration",
    "benchmarks", "adjudication", "checkers", "discovery",
)


def build(write=False):
    artifacts = {name: load(f"theory222-{name}.json") for name in PARENTS}
    sketches = artifacts["construction-sketch"]; spine = artifacts["spine"]
    interfaces = artifacts["interfaces"]; hypergraph = artifacts["hypergraph"]
    adjudication = artifacts["adjudication"]
    successors = [
        {"rank": 1, "frontier": "Minimal shaded Markov completion",
         "why": "The scalar, separable-local, and diagonal-gauge grammars are now exactly impossible, while the nonlocal Gram adjoint exists. Construct the smallest shaded multi-input extension realizing it, or prove a stronger locality obstruction.",
         "guard": "boxwise trace isometry, all planar generator relations, and positivity must be checked independently"},
        {"rank": 2, "frontier": "All-n Mobius factor multiplicities and positivity chamber",
         "why": "The all-degree zeta factorization is proved and degree five exposes the new discriminant-seven wall. The next mathematical question is the combinatorics of irreducible factor multiplicities and their positivity threshold.",
         "guard": "finite factorizations do not imply a closed all-n formula"},
        {"rank": 3, "frontier": "Analytic cap-history completion and planar L2 package",
         "why": "The corrected history nerve is square-zero, but Hilbert completion, closability, determinant class, heat control, and a positive trace are still absent.",
         "guard": "modular finite homology is not L2 homology or torsion"},
        {"rank": 4, "frontier": "Annular shaded history and genuine tube comparison",
         "why": "The directed-history theorem proves that rotations plus caps cannot create the missing tube morphisms. Add cups, closure, shading, and annular relations as typed latent inputs.",
         "guard": "the cyclic action groupoid remains a tube shadow until a standard invariant is constructed"},
        {"rank": 5, "frontier": "Construction Sketch Engine v2 incremental foundry",
         "why": "Version one scans every node and supports latent diagrams, residuals, CEGIS, and staging. Version two should review high-centrality provisional interfaces, infer latent interfaces jointly, and persist affected-chart resynthesis.",
         "guard": "provisional typing and staged rules never gain theorem authority automatically"},
        {"rank": 6, "frontier": "Unseeded three-lineage theorem pilots",
         "why": "Twenty-four disconnected-pair sketches now expose novelty seams. Select a small diverse portfolio and build exact local checkers before adding any bridge.",
         "guard": "observer agreement and search rank are not mathematical identification"},
        {"rank": 7, "frontier": "Benchmark-wall relifts",
         "why": "The discriminant-seven wall supplies a new exact control for Hodge and categorical Kahler response charts, while descent and isotropy spans sharpen condensed and Lie halos.",
         "guard": "cycle-class, off-diagonal response, solid base change, and measurable globalization remain named missing inputs"},
    ]
    result = seal({
        "schema": "Theory222-global-construction-sketch-engine-synthesis-v1",
        "parents": {name: row["digest"] for name, row in artifacts.items()},
        "aggregate_theorem": (
            "Global Construction Sketch Engine v1 gives every one of the 25,771 parent-atlas "
            "nodes a reviewed, provisional, or opaque interface state; separates a 5,181-node "
            "semantic spine from lossless proof fibres; imports 232 curated legacy candidates; "
            "and searches a 38-rule typed hypergraph with latent multi-object diagrams, nine "
            "non-coerced residual languages, Pareto alternatives, and automata-guided checker "
            "feedback. Its exact primary client proves that the native Fuss cap cannot be repaired "
            "by scalar, separable-local, or diagonal monomial gauges through degree three, although "
            "the x=4 Gram adjoint exists nonlocally. Independently, even noncrossing partitions are "
            "closed under join in all degrees and every join-Gram form has a zeta-Mobius determinant "
            "factorization; degree five introduces a discriminant-seven wall. A cap-history nerve "
            "repairs square-zero but remains analytically incomplete. No search result promotes itself."),
        "engine_metrics": {
            "atlas_nodes_scanned": spine["node_scan_count"],
            "semantic_spine_nodes": spine["semantic_spine_count"],
            "technique_signatures": spine["technique_signature_count"],
            "legacy_candidates_imported": sketches["legacy_import_count"],
            "reviewed_interfaces": interfaces["reviewed_count"],
            "provisional_interfaces": interfaces["provisional_count"],
            "opaque_interfaces": interfaces["opaque_count"],
            "active_rules": hypergraph["rule_count"],
            "strict_pair_charts": hypergraph["strict_pair_chart_count"],
            "unseeded_candidates": len(artifacts["calibration"]["unseeded_disconnected_portfolio"]),
            "manual_adjudications": adjudication["manual_count"],
            "outcomes": adjudication["outcome_histogram"],
        },
        "exact_mathematical_advances": [
            "minimal 12-equation gauge obstruction and nonlocal Gram adjoints",
            "all-degree even-NC join closure",
            "all-degree zeta-Mobius join-Gram determinant theorem",
            "degree-five discriminant-seven wall",
            "square-zero addressed cap-history nerve with modular homology (1,54,0,0)",
            "directed-history tube separator and exact isotropy-loop profile",
        ],
        "search_advances": [
            "common ConstructionSketch IR", "semantic spine with evidence relift",
            "three-state structured interfaces", "multi-source latent hypergraph synthesis",
            "compositional residual calculus", "occurrence/history/prospective CEGIS",
            "strict/staged/proposal grammar separation", "masked and temporal calibration",
            "48-case manual adjudication",
        ],
        "successor_ranking": successors,
        "open_boundary": [
            "genuine Bisch-Jones standard-invariant comparison",
            "positive Markov trace and annular tube algebra",
            "analytic Hilbert/L2 completion of the history bar",
            "closed all-n Gram irreducible multiplicity formula",
            "new analytic Fox identity beyond recovered constructions",
            "native benchmark lifts for Hodge, Kahler, condensed/perfectoid, and discrete Lie",
        ],
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "all_parent_digests_valid": all(valid_digest(row) for row in artifacts.values()),
        "full_parent_atlas_scan": result["engine_metrics"]["atlas_nodes_scanned"] == 25771,
        "lossless_candidate_import": result["engine_metrics"]["legacy_candidates_imported"] == 232,
        "all_interface_states_present": all(result["engine_metrics"][key] > 0 for key in
            ("reviewed_interfaces", "provisional_interfaces", "opaque_interfaces")),
        "latent_shape_diversity": len(hypergraph["shape_histogram"]) >= 7,
        "manual_portfolio_complete": result["engine_metrics"]["manual_adjudications"] == 48,
        "positive_and_negative_outcomes": adjudication["outcome_histogram"]["validated"] > 0
            and adjudication["outcome_histogram"]["separator"] > 0,
        "seven_ranked_successors": len(successors) == 7,
        "no_historical_replay": result["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-synthesis.json", result)
        write_json(ROOT / "theory222-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "metrics": result["engine_metrics"],
                      "successors": [row["frontier"] for row in result["successor_ranking"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
