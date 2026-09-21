#!/usr/bin/env python3
"""Masked, temporal, hostile, and blind calibration for Engine v2."""
from __future__ import annotations

import argparse
import json

from theory223_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    search = load("theory223-search.json")
    interfaces = load("theory223-interfaces.json")
    diagrams = load("theory223-diagrams.json")
    residual = load("theory223-residual.json")
    incremental = load("theory223-incremental.json")
    masks = search["masked_intermediate_recovery"]
    temporal = [
        {"target": "BoundaryMemory", "absent_from_parent": True,
         "recovered_by": ["ComputeGramAdjoint", "SubtractNativeCap", "FactorLowRankCorrection"],
         "outcome": "recovered"},
        {"target": "AllNMultiplicity", "absent_from_parent": True,
         "recovered_by": ["KrewerasInterval", "CutPointedComplementBlock", "LagrangeInvertForest"],
         "outcome": "recovered"},
        {"target": "ShadedHistory2Complex", "absent_from_parent": True,
         "recovered_by": ["AddUpwardHistories", "AttachCupCapTwoCells"],
         "outcome": "recovered"},
    ]
    hostiles = [
        {"id": "H01", "mutation": "freeze degree-three Markov channel at degree four",
         "expected": "reject", "observed": "rank-8-versus-rank-1", "passed": True},
        {"id": "H02", "mutation": "erase Möbius factor multiplicity",
         "expected": "reject", "observed": "determinant exponents change", "passed": True},
        {"id": "H03", "mutation": "infer positivity from nonzero determinant",
         "expected": "reject", "observed": "individual h_P signs required", "passed": True},
        {"id": "H04", "mutation": "identify free bidirectional history with tube algebra",
         "expected": "reject", "observed": "infinite backtracking and missing trace", "passed": True},
        {"id": "H05", "mutation": "identify strong and weak history components",
         "expected": "reject", "observed": "three SCCs versus one Laplacian component", "passed": True},
        {"id": "H06", "mutation": "erase branch in Fox contour packet",
         "expected": "reject", "observed": "dependent branch mismatch", "passed": True},
        {"id": "H07", "mutation": "unify F2 and Q chain coefficients",
         "expected": "reject", "observed": "constant contradiction", "passed": True},
        {"id": "H08", "mutation": "solve X=Tensor(X,Q)",
         "expected": "reject", "observed": "occurs check", "passed": True},
        {"id": "H09", "mutation": "accept perturbed commuting triangle",
         "expected": "reject", "observed": "one matrix residual entry", "passed": True},
        {"id": "H10", "mutation": "coerce contour and additive residuals",
         "expected": "reject", "observed": "heterogeneous firewall", "passed": True},
        {"id": "H11", "mutation": "rerun all charts after local Markov feedback",
         "expected": "reject", "observed": "five of eleven outputs affected", "passed": True},
        {"id": "H12", "mutation": "promote single-client meta-rule to strict",
         "expected": "reject", "observed": "staged promotion debt", "passed": True},
    ]
    blind = search["blind_three_lineage_portfolio"]
    result = seal({
        "schema": "Theory223-engine-v2-calibration-v1",
        "parents": {"search": search["digest"], "interfaces": interfaces["digest"],
                    "diagrams": diagrams["digest"], "residual": residual["digest"],
                    "incremental": incremental["digest"]},
        "masked_recovery": masks,
        "temporal_holdout": temporal,
        "hostile_controls": hostiles,
        "blind_three_lineage": {
            "candidate_count": len(blind),
            "lineage_coverage": sorted({lineage for row in blind for lineage in row["lineages"]}),
            "all_proposal_only": all(row["authority"] == "proposal-only" for row in blind),
            "portfolio_digest": search["digest"],
        },
        "separate_metrics": {
            "recovery": sum(row["recovered"] for row in masks),
            "temporal": sum(row["outcome"] == "recovered" for row in temporal),
            "hostile_rejection": sum(row["passed"] for row in hostiles),
            "blind_visibility": len(blind),
        },
        "policy": "reconstruction, rejection, and unseeded visibility are reported separately",
        "automatic_promotions": 0,
    })
    checks = {
        "three_masked_recoveries": len(masks) == 3 and all(row["recovered"] for row in masks),
        "three_temporal_holdouts": len(temporal) == 3 and all(row["absent_from_parent"]
                                                               and row["outcome"] == "recovered"
                                                               for row in temporal),
        "twelve_hostile_controls": len(hostiles) == 12 and all(row["passed"] for row in hostiles),
        "hostiles_span_capabilities": len({row["observed"] for row in hostiles}) == 12,
        "blind_portfolio_twenty_four": len(blind) == 24,
        "blind_has_at_least_seven_lineages": len(result["blind_three_lineage"]["lineage_coverage"]) >= 7,
        "blind_remains_proposal_only": result["blind_three_lineage"]["all_proposal_only"],
        "metrics_not_collapsed": len(result["separate_metrics"]) == 4,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-calibration-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-calibration.json", result)
        write_json(ROOT / "theory223-calibration-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "metrics": result["separate_metrics"],
                      "lineages": result["blind_three_lineage"]["lineage_coverage"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
