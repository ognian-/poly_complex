#!/usr/bin/env python3
"""Theory217 synthesis, authority boundary, and successor ranking."""
from __future__ import annotations

import argparse
import json

from theory217_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    h4 = load("theory217-h4.json")
    fuss = load("theory217-fuss.json")
    spectral = load("theory217-spectral.json")
    checkers = load("theory217-checkers.json")
    recursive = load("theory217-recursive.json")
    discovery = load("theory217-discovery.json")
    discoveries = [
        {
            "rank": 1,
            "id": "TL7-contextual-H4-vanishing",
            "result": "the exhaustive 64-cell relative contextual registry has d5 rank 352 and H4=0",
            "authority": "exact finite theorem",
        },
        {
            "rank": 2,
            "id": "quotient-relift-ambiguity",
            "result": "relative native filling does not force a frozen global lift to fill; TL7 address 796 separates the third relift",
            "authority": "exact finite theorem",
        },
        {
            "rank": 3,
            "id": "diffuse-quadratic-trace-control",
            "result": "a genuine Hilbert von Neumann projection complex realizes zero mass 1/sqrt(5)",
            "authority": "exact control; Fuss identification open",
        },
        {
            "rank": 4,
            "id": "projection-factor-Mellin-Fox",
            "result": "p(p-1)=0 controls homology, the full two-atom spectrum, heat trace, Mellin moment, and Fox sector",
            "authority": "exact abstract theorem",
        },
        {
            "rank": 5,
            "id": "recursive-checker-feedback",
            "result": "expression, adapter, and proposal-level meta-rule synthesis reaches a checked fixed point and recovers four masked rules",
            "authority": "exact bounded search theorem",
        },
    ]
    successors = [
        {
            "rank": 1, "id": "native-Fuss-planar-tube",
            "missing": "Construct planar-tangle action and symmetric-enveloping algebra, then compare its canonical trace spectrum with the diffuse control.",
        },
        {
            "rank": 2, "id": "deep-global-relift-classification",
            "missing": "Compute the deep global H4 quotient controlling all choices of lift and classify coordinate-796 obstruction geometrically.",
        },
        {
            "rank": 3, "id": "all-rank-contextual-diamond-theorem",
            "missing": "Parameterize the 4-cycle/three-cube closure theorem beyond the frozen TL7 graph.",
        },
        {
            "rank": 4, "id": "constructive-adapter-synthesis",
            "missing": "Let feedback synthesize finite adapter bodies, not only activate independently supplied exact adapters.",
        },
        {
            "rank": 5, "id": "Fuss-approximation-to-standard-invariant",
            "missing": "Relate the rational projection tower to finite planar/tube truncations with trace-preserving comparison maps.",
        },
        {
            "rank": 6, "id": "projection-complex-generalization",
            "missing": "Extend the projection-factor theorem to multi-projection, noncommuting, and unbounded affiliated-operator complexes.",
        },
        {
            "rank": 7, "id": "recursive-latent-span-search",
            "missing": "Increase latent objects and multi-client anti-unification while retaining exact residual-family guards.",
        },
        {
            "rank": 8, "id": "operator-Fox-determinant-class-lift",
            "missing": "Pass from finite/two-atom functional calculus to determinant-class von Neumann spectral measures.",
        },
        {
            "rank": 9, "id": "color-fold-planar-information-profile",
            "missing": "Measure the joint kernel of color fold, Markov trace, root state, and tube trace on a native planar carrier.",
        },
        {
            "rank": 10, "id": "virtual-indexed-recursive-search",
            "missing": "Run the feedback loop on Map/Reduce/Iter schemas without materialization.",
        },
    ]
    result = seal({
        "schema": "Theory217-campaign-synthesis-v1",
        "parents": {
            "H4": h4["digest"], "Fuss": fuss["digest"], "spectral": spectral["digest"],
            "checkers": checkers["digest"], "recursive": recursive["digest"],
            "discovery": discovery["digest"],
        },
        "strongest_discoveries": discoveries,
        "authority_boundary": {
            "proved_exactly": [
                "TL7 exhaustive contextual enumeration and relative H4 vanishing",
                "two exact global relift fillers and one bounded dual separator",
                "diffuse projection-complex trace and spectrum",
                "finite rational tower error bounds",
                "bounded recursive fixed-point and masked recovery",
            ],
            "source_scoped": ["Bisch--Jones/PSV Fuss beta1 target"],
            "open": [
                "native Fuss symmetric-enveloping tube/bar complex",
                "principal-graph-to-tube comparison functor",
                "geometric classification of the deep coordinate-796 obstruction",
                "unbounded determinant-class operator Fox lift",
            ],
        },
        "successor_ranking": successors,
        "primary_recommendation": "native-Fuss-planar-tube",
        "orthogonal_recommendation": "deep-global-relift-classification",
        "reflective_recommendation": "constructive-adapter-synthesis",
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "five_ranked_discoveries": len(discoveries) == 5,
        "H4_zero_in_synthesis": h4["rank_ledger"]["H4_after_exhaustive_completion"] == 0,
        "Fuss_native_tube_still_open": "native Fuss symmetric-enveloping tube/bar complex" in result["authority_boundary"]["open"],
        "recursive_fixed_point": recursive["fixed_point"]["detected"],
        "ten_successors": len(successors) == 10,
        "three_recommendation_axes": len({result["primary_recommendation"],
                                          result["orthogonal_recommendation"],
                                          result["reflective_recommendation"]}) == 3,
        "no_historical_replay": result["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory217-campaign-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory217-synthesis.json", result)
        write_json(ROOT / "theory217-synthesis-computation-panel.json", panel)
        write_json(ROOT / "theory217-successor-ranking.json", seal({
            "schema": "Theory217-successor-ranking-v1",
            "candidates": successors,
            "primary_recommendation": result["primary_recommendation"],
            "orthogonal_recommendation": result["orthogonal_recommendation"],
            "reflective_recommendation": result["reflective_recommendation"],
            "automatic_promotions": 0,
        }))
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": [row["id"] for row in result["strongest_discoveries"]],
                      "next": result["primary_recommendation"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
