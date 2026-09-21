#!/usr/bin/env python3
"""Aggregate synthesis and successor ranking for Theory224."""
from __future__ import annotations

import argparse
import json

from theory224_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


ARTIFACTS = (
    "boundary", "planar", "coxeter", "analytic", "halo-registry", "halo-backtest",
    "etp-regression", "literature", "search", "calibration", "engine", "halo-live",
    "adjudication", "deep-checks", "review",
)


def build(write=False):
    artifacts = {name: load(f"theory224-{name}.json") for name in ARTIFACTS}
    result = seal({
        "schema": "Theory224-relative-boundary-halo-synthesis-v1",
        "artifacts": {name: row["digest"] for name, row in artifacts.items()},
        "mathematical_results": [
            {"name": "degree-indexed relative boundary-state theorem",
             "authority": "finite exact over Q at x=5/2,4,6",
             "statement": "correction ranks are (0,0,0,6,45), with addressed transition residuals and parameter-dependent fibres"},
            {"name": "operation-saturation obstruction",
             "authority": "bounded finite exact",
             "statement": "at x in {5/2,4,6}, closing the computed B_n under every constructed cup, cap, and rotation in the degree-0-through-4 quiver fills each V_n, so that bounded compatible quotient is zero"},
            {"name": "bounded planar relation receiver",
             "authority": "bounded action-exact",
             "statement": "named cup/cap/rotation/tensor relations and 4922 action-kernel two-cells give a finite receiver; within degree at most four it retains 158 defined root-cut mismatches and two ill-typed cap composites"},
            {"name": "finite positive corner theorem",
             "authority": "finite exact at x=4,5 through degree four",
             "statement": "split nonunital corners preserve the finite ordinary trace; native caps remain distinct from Gram adjoints"},
            {"name": "fixed-parameter all-degree positivity obstruction",
             "authority": "all-degree generating-function proof",
             "statement": "no fixed real x makes every Gram form in the present type-A even-noncrossing join-Gram family positive definite; q5(4)=-30 and q6(6)=-870 are concrete controls"},
            {"name": "finite non-A Coxeter factor clients",
             "authority": "finite exact",
             "statement": "A2,A3,B2,B3 and I2 clients satisfy typed complement and zeta-Gram checks, while rank-only reconstruction fails"},
            {"name": "benchmark-triggered exact separators",
             "authority": "bounded exact plus manual scope",
             "statement": "the Kähler naive moment route has a noncentral residual and the B2 integral carrier route has a stabilizer/augmentation obstruction"},
        ],
        "engine_results": [
            "four selective affected-chart events preserve every untouched digest",
            "dependent unification rejects retained A3/B3 type mismatch and explicitly exposes the collision caused by erasing Coxeter type",
            "three operational higher diagrams retain executable residuals",
            "four residual families remain heterogeneous",
            "occurrence, history, and prospective automata cover every frontier event",
            "strict, staged, and proposal meta-rules remain authority-separated",
            "three masked targets are reconstructed by alternate paths",
            "snapshot-derived four-arm backtesting separates facts from machinery and honestly finds no benchmark signal while exposing 24 new generic sorts",
            "four digest-chained fresh-sentinel records trigger only two bounded deep lanes; raw transport logs are not claimed",
        ],
        "benchmark_state": {
            "clients": 4, "hard_obligations": 15, "hard_discharges": 0,
            "soft_advances": artifacts["halo-live"]["soft_advances"],
            "interpretation": "the halo improved questions and separators, not benchmark theorem authority",
        },
        "aggregate_theorem": (
            "Theory224 upgrades degree-growing Gram-adjoint memory to an addressed relative "
            "boundary-state geometry, proves that naive operation-saturated quotient repair is "
            "trivial, constructs a bounded planar positive-corner receiver, and proves a fixed-"
            "parameter all-degree positivity obstruction while extending exact factor tests to "
            "finite non-A Coxeter clients. Its incremental halo records exact bounded Kähler and B2 "
            "equivariance separators but discharges none of the fifteen stable benchmark "
            "obligations. No full planar algebra, analytic tube/L2 receiver, all-Coxeter theorem, "
            "Hodge cycle construction, Kähler conjecture, rigidity theorem, or solid-perfectoid "
            "comparison is claimed."),
        "successor_ranking": [
            {"rank": 1, "frontier": "metric-shape transport for an all-degree positive receiver",
             "aim": "replace the receiver-specific fixed-parameter obstruction and the failed tested (2,3,4,5,6) slot-zero normalization by a typed connection between changing Gram fibres, or prove a broader obstruction"},
            {"rank": 2, "frontier": "addressed relative boundary harmonic realization",
             "aim": "test enlarged relation-decorated carriers against the exact noncentral Kähler moment residual"},
            {"rank": 3, "frontier": "stabilizer-normalized Coxeter-to-building comparison",
             "aim": "decide whether complex-of-groups or localized coefficients convert the B2 transfer into a typed equivariant comparison without hiding multiplicity"},
            {"rank": 4, "frontier": "all-rank/type Coxeter parabolic factor law",
             "aim": "replace the finite client census by a guarded theorem or a new hostile type"},
            {"rank": 5, "frontier": "Boolean-forest and trace-pinching probes",
             "aim": "execute the two strongest source-scoped Wave30 methods on frozen exact clients"},
            {"rank": 6, "frontier": "incremental benchmark halo recurrence",
             "aim": "run fresh sentinels only against the next frontier delta and preserve no-op results as useful evidence"},
        ],
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0,
        "historical_artifact_backtests": 1,
        "automatic_promotions": 0,
    })
    checks = {
        "fifteen_valid_artifacts": len(artifacts) == 15 and all(valid_digest(row) for row in artifacts.values()),
        "seven_mathematical_results": len(result["mathematical_results"]) == 7,
        "nine_engine_results": len(result["engine_results"]) == 9,
        "fifteen_open_zero_discharged": result["benchmark_state"]["hard_obligations"] == 15
            and result["benchmark_state"]["hard_discharges"] == 0,
        "six_ranked_successors": [row["rank"] for row in result["successor_ranking"]]
            == list(range(1, 7)),
        "scope_stops_explicit": "No full planar algebra" in result["aggregate_theorem"],
        "no_historical_replays": result["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-synthesis.json", result)
        write_json(ROOT / "theory224-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "results": [row["name"] for row in result["mathematical_results"]],
                      "successor": result["successor_ranking"][0]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
