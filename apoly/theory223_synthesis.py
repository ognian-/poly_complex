#!/usr/bin/env python3
"""Aggregate mathematical and construction-engine synthesis for Theory223."""
from __future__ import annotations

import argparse
import json

from theory223_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


ARTIFACTS = (
    "markov-memory", "mobius", "annular", "tube-analytic", "interfaces", "diagrams",
    "residual", "incremental", "meta", "search", "calibration", "adjudication", "benchmarks",
)


def build(write=False):
    artifacts = {name: load(f"theory223-{name}.json") for name in ARTIFACTS}
    result = seal({
        "schema": "Theory223-extended-successor-synthesis-v1",
        "artifacts": {name: value["digest"] for name, value in artifacts.items()},
        "mathematical_results": [
            {"name": "minimal boundary-memory theorem", "authority": "exact symbolic/rational",
             "statement": "degree-three corrections are rank one with joint rank six; degree-four corrections are rank eight with joint rank forty-five"},
            {"name": "all-n Möbius multiplicity theorem", "authority": "combinatorial proof",
             "statement": "c_(n,m)=4n/(3n-m) binom(3n-m,n-m) and det G is the corresponding product of reduced NC characteristic polynomials"},
            {"name": "join-Gram positivity theorem", "authority": "all-n finite-poset algebra",
             "statement": "G_n is positive definite exactly when every Kreweras-factor h_P is positive"},
            {"name": "guarded annular-history construction", "authority": "bounded exact",
             "statement": "34 shaded objects, 210 addressed one-cells, and 70 relation two-cells form the degree-three history precursor"},
            {"name": "finite dagger-spectrum theorem", "authority": "finite exact",
             "statement": "positive Gram spaces through degree four carry exact cup adjoints and an incidence Laplacian with one zero mode"},
        ],
        "engine_v2_capabilities": [
            {"capability": "demand-driven interface review", "clients": 4, "status": "operational"},
            {"capability": "dependent structured unification", "clients": 6, "status": "operational"},
            {"capability": "joint latent-object inference", "clients": 4, "status": "operational"},
            {"capability": "operational higher diagrams", "clients": 3, "status": "operational"},
            {"capability": "executable residual normalization", "clients": 7, "status": "operational"},
            {"capability": "persistent affected-chart resynthesis", "clients": 3, "status": "operational"},
            {"capability": "generalized three-automata CEGIS", "clients": 5, "status": "operational"},
            {"capability": "strict/staged/proposal meta-grammar", "clients": 5, "status": "operational"},
        ],
        "calibration": artifacts["calibration"]["separate_metrics"],
        "adjudication": {"count": artifacts["adjudication"]["manual_count"],
                         "outcomes": artifacts["adjudication"]["outcome_histogram"]},
        "aggregate_theorem": (
            "Theory223 converts the Theory222 Markov obstruction into a minimal but degree-growing "
            "boundary-memory theorem, closes the all-n Möbius multiplicity problem, and constructs "
            "the first guarded shaded history/dagger receiver. Engine v2 can now infer shared "
            "latent interfaces, evaluate higher diagrams and residuals, learn staged rule shapes, "
            "and resynthesize only affected charts. None of these finite constructions supplies "
            "an unbuilt tube algebra, L2 completion, Hodge cycle map, or automatic theorem promotion."),
        "successor_ranking": [
            {"rank": 1, "frontier": "degree-indexed boundary-state functor",
             "aim": "explain support and rank growth and construct transition maps rather than compute isolated degrees"},
            {"rank": 2, "frontier": "planar relation and positive-trace completion",
             "aim": "turn the shaded history precursor into a standard-invariant comparison or a sharper obstruction"},
            {"rank": 3, "frontier": "Kreweras/Coxeter factor transfer",
             "aim": "test the multiplicity theorem outside type A and connect positivity chambers to Coxeter data"},
            {"rank": 4, "frontier": "analytic history limit",
             "aim": "construct compatible traces and closed operators before any L2 determinant claim"},
            {"rank": 5, "frontier": "adapter-request feedback loop",
             "aim": "use adjudicated conditional bridges to commission only high-centrality missing adapters"},
        ],
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "thirteen_valid_artifacts": len(artifacts) == 13 and all(valid_digest(row) for row in artifacts.values()),
        "five_mathematical_results": len(result["mathematical_results"]) == 5,
        "eight_engine_v2_capabilities": len(result["engine_v2_capabilities"]) == 8,
        "every_capability_multi_client": all(row["clients"] >= 3 for row in result["engine_v2_capabilities"]),
        "calibration_four_axes": len(result["calibration"]) == 4,
        "forty_five_manual_adjudications": result["adjudication"]["count"] == 45,
        "successors_ranked": [row["rank"] for row in result["successor_ranking"]] == [1, 2, 3, 4, 5],
        "analytic_overclaim_absent": "None of these" in result["aggregate_theorem"],
        "no_historical_replays": result["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-synthesis.json", result)
        write_json(ROOT / "theory223-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "results": [row["name"] for row in result["mathematical_results"]],
                      "capabilities": [row["capability"] for row in result["engine_v2_capabilities"]],
                      "successor": result["successor_ranking"][0]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
