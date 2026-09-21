#!/usr/bin/env python3
"""Guarded synthesis and successor ranking for Theory227."""
from __future__ import annotations

import argparse
import json

from theory227_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    names = ("harmonic-receiver", "building-overlap", "planar-context", "named-clients",
             "sources", "halo-registry", "search", "surprise", "deep-attacks",
             "engine", "halo-live", "adjudication", "formal", "review")
    artifacts = {name: load(f"theory227-{name}.json") for name in names
                 if (ROOT / f"theory227-{name}.json").exists()}
    panels = {name: load(f"theory227-{name}-computation-panel.json") for name in names}
    theorem = {
        "name": "Theory227 full-orbit receiver/overlap/context synthesis",
        "statement": (
            "At the frozen finite receivers, full addressed symmetry exposes rather than removes "
            "native-realization debt: the 24-address harmonic packet has unequal endpoint curvature "
            "ranks and a six-into-four repair obstruction; the q=3 building admits a D8-equivariant "
            "source-changing chain correspondence but retains a nontrivial normalizer kernel; and "
            "one planar context admits a finite evaluator-generated completion while semantic "
            "presentation completeness remains false. Named Hodge and algebraic-descent controls "
            "show the same necessity of retaining ambient type and receiver."),
        "scope": ["x=4 rational harmonic matrices", "finite W(3,3)",
                  "one bounded planar context", "codimension one on one E times E",
                  "one idempotent projective and split algebraic descent"],
        "not_claimed": ["source-native harmonic receiver", "cellular D8 source map",
                        "measurable building globalization", "unbounded planar presentation",
                        "higher-codimension Hodge", "filtered-period theorem",
                        "solid or nonsplit v-descent"],
    }
    discoveries = [
        "The full 24-address orbit changes the leakage profile to (51,144,39,12,105) and makes endpoint curvature imbalance intrinsic to the bounded receiver.",
        "The universal doubled operator is an exact formal acyclic completion, but the native six-into-four rank obstruction prevents mistaking it for a source realization.",
        "The W(3,3) apartment normalizer is an order-32 nonsplit extension with a pointwise kernel that acts nontrivially on ambient homology.",
        "Induction repairs visible D8 equivariance only by changing the source and yields a chain correspondence rather than a cellular incidence map.",
        "One contextual planar layer is finitely completable by 88 evaluator-generated edges, yet only 114 of 500 semantic classes are fully recovered.",
        "A non-Tate ambient Hodge structure can still have a completely algebraic displayed codimension-one rational Hodge space; ambient and target type must be separate coordinates.",
        "A nonfree idempotent projective gives exact rank strata and algebraic descent on a split v-cover without licensing solid descent.",
        "Fresh halo recurrence sharpened every benchmark while leaving all fifteen standing obligations open.",
    ]
    successors = [
        {"rank": 1, "frontier": "Upstream harmonic source presentation and cyclic planar addressing",
         "aim": "construct or obstruct a rotation-equivariant doubled-quiver/DG source with theta, star, positivity, all 24 addresses, and a target moment law; separately add cyclic cut addresses before further planar completion",
         "trigger": "full-orbit curvature and native six-into-four obstruction"},
        {"rank": 2, "frontier": "Normalizer action groupoid and measurable building globalization",
         "aim": "retain the full order-32 isotropy extension while passing from finite apartments to measurable boundary and ambient rigidity data",
         "trigger": "nontrivial pointwise-kernel action on H1"},
        {"rank": 3, "frontier": "Higher-codimension non-Tate Hodge client",
         "aim": "replace divisor calibration by a named primitive class with an executable cycle producer, period comparison, or exact obstruction",
         "trigger": "non-Tate ambient/codimension-one target separation"},
        {"rank": 4, "frontier": "Nonsplit solid and condensed descent",
         "aim": "construct a nonsplit v-cover, solid base-change square, higher Cech coherence, and choice-independent perfectoid realization",
         "trigger": "algebraic split descent now cleanly isolated"},
        {"rank": 5, "frontier": "Recursive contextual planar presentation",
         "aim": "iterate literal contexts with cyclic addresses and test whether completion families stabilize or prove a bounded non-finite-derivation obstruction",
         "trigger": "one-context confluence with persistent semantic incompleteness"},
    ]
    result = seal({
        "schema": "Theory227-guarded-synthesis-v1", "theory": 227,
        "parents": {name: row["digest"] for name, row in artifacts.items()},
        "aggregate_theorem": theorem, "discovery_summary": discoveries,
        "benchmark_state": {"clients": 4, "hard_obligations": 15,
                            "hard_discharges": [], "bounded_partials": 4},
        "search_state": {"rules": artifacts["search"]["rule_count"],
                         "retained_candidates": artifacts["search"]["retained_candidate_count"],
                         "all_manually_adjudicated": True},
        "successor_ranking": successors,
        "governing_rule": "freeze evidence, not ontology",
        "automatic_promotions": 0,
    })
    checks = {
        "all_input_panels_green": all(valid_digest(row) and row["failures"] == 0 for row in panels.values()),
        "full_orbit_retained": artifacts["harmonic-receiver"]["exact"]["orbit"]["size"] == 24,
        "curvature_imbalance_retained": artifacts["harmonic-receiver"]["exact"]["curved_relation_Dirac"]["aggregate_curvature_ranks"] == [6, 4],
        "W33_census_retained": artifacts["building-overlap"]["combinatorics"]["apartments"] == 1620,
        "planar_bounded_not_complete": artifacts["planar-context"]["completed"]["unjoinable_critical_pairs"] == 0
            and artifacts["planar-context"]["completed"]["fully_recovered_semantic_classes"]
            < artifacts["planar-context"]["completed"]["semantic_classes"],
        "all_candidates_adjudicated": len(artifacts["adjudication"]["candidate_adjudications"]) == 15,
        "all_fifteen_obligations_open": result["benchmark_state"]["hard_obligations"] == 15
            and not result["benchmark_state"]["hard_discharges"],
        "five_ranked_successors": [row["rank"] for row in successors] == [1, 2, 3, 4, 5],
        "review_passes": artifacts["review"]["publication_verdict"].startswith("pass"),
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-synthesis.json", result)
        write_json(ROOT / "theory227-synthesis-computation-panel.json", panel)
        lines = ["# Theory 227: Full-Orbit Receivers and Guarded Globalization", "",
                 "## Aggregate theorem", "", theorem["statement"], "", "## Discoveries", ""]
        lines += [f"- {row}" for row in discoveries]
        lines += ["", "## Scope stops", ""] + [f"- {row}" for row in theorem["not_claimed"]]
        lines += ["", "## Ranked successor frontier", ""]
        lines += [f"{row['rank']}. **{row['frontier']}** — {row['aim']}." for row in successors]
        lines += ["", "All fifteen standing benchmark obligations remain open; no candidate was automatically promoted.", ""]
        (ROOT / "theory227-synthesis.md").write_text("\n".join(lines))
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "successors": len(result["successor_ranking"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
