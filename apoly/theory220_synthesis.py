#!/usr/bin/env python3
"""Theory220 synthesis and discovery-led successor frontier."""
from __future__ import annotations

import argparse
import json

from theory220_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    artifacts = {name: load(f"theory220-{name}.json") for name in
                 ("interfaces","calibration","fuss-fold","completion","barcode","determinant",
                  "benchmarks","search","adjudication","checkers","discovery")}
    ranking = [
        {"rank":1,"frontier":"Native Fuss standard-invariant comparison",
         "why":"The residual-complete fold and finite positive completion now isolate the missing full planar action and symmetric envelope.",
         "guard":"Do not identify the alternating receiver with the Bisch--Jones standard invariant."},
        {"rank":2,"frontier":"Degreewise determinant and L2-torsion pilot",
         "why":"The non-atomic log determinant is exact; closed Hilbert-chain Laplacians are now the precise missing carrier.",
         "guard":"A single reduced determinant is not torsion."},
        {"rank":3,"frontier":"Adapter foundry for zero-support meta-patterns",
         "why":"StandardInvariantCompletion and BuildingNativeLift are absent at the recursive fixed point.",
         "guard":"Add structural contracts only from reviewed mathematics."},
        {"rank":4,"frontier":"Higher-codimension classical-Hodge native lift",
         "why":"The divisor client is a positive native control but does not reach the remaining Chow/Hodge gap.",
         "guard":"Keep selected classes distinct from general surjectivity."},
        {"rank":5,"frontier":"Discrete-Lie measurable building globalization",
         "why":"The native-receiver ladder identifies measurable boundary and apartment overlap as the missing fillers.",
         "guard":"Local A2 incidence is not superrigidity."},
        {"rank":6,"frontier":"Categorical-Kahler off-diagonal response",
         "why":"Same-object comparison is typed while nonlinear/off-diagonal native realization stays open.",
         "guard":"Observer agreement is not categorical equivalence."},
    ]
    result = seal({
        "schema":"Theory220-calibrated-native-receiver-synthesis-v1",
        "parents":{name:row["digest"] for name,row in artifacts.items()},
        "aggregate_theorem":(
            "A ternary Fuss carrier admits an exact Catalan skeleton fold only after addressed middle "
            "residuals are retained; the middle-frozen section preserves the restricted graft action. "
            "The adjacent finite annular receiver independently admits a faithful positive normal trace "
            "and finite von Neumann completion, but these facts do not construct a Fuss standard invariant. "
            "Deep registry obstruction and certificate lifetimes form distinct filtration-labelled bars, "
            "and a non-atomic spectral client admits a certified determinant tower while a no-zero-atom "
            "hostile fails determinant class. Calibrated structural search preserves these distinctions."),
        "search_summary":{
            "typed_nodes":artifacts["search"]["typed_nodes_including_live_clients"],
            "strict_total":artifacts["search"]["strict_total"],
            "one_axis_total":artifacts["search"]["one_axis_relaxed_total"],
            "two_axis_total":artifacts["search"]["two_axis_relaxed_total"],
            "recursive_fixed_point_depth":artifacts["search"]["recursive_depth"],
            "adjudicated_findings":len(artifacts["adjudication"]["findings"]),
        },
        "successor_ranking":ranking,
        "authority":"exact finite, analytic bound, hostile counterexample, manual adjudication, and proposal remain distinct",
        "automatic_promotions":0,
    })
    checks={
        "eleven_parents":len(result["parents"])==11,
        "six_ranked_frontiers":[row["rank"] for row in ranking]==list(range(1,7)),
        "all_guards_named":all(row["guard"] for row in ranking),
        "exact_and_open_separated":"do not construct" in result["aggregate_theorem"],
        "all_adjudications_counted":result["search_summary"]["adjudicated_findings"]==137,
        "fixed_point_recorded":result["search_summary"]["recursive_fixed_point_depth"]==4,
        "no_automatic_promotions":result["automatic_promotions"]==0,
    }
    panel=finalize_panel({"schema":"Theory220-synthesis-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory220-synthesis.json",result)
        write_json(ROOT/"theory220-synthesis-computation-panel.json",panel)
    return panel,result


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel,result=build(args.write)
    print(json.dumps({"failures":panel["failures"],"search":result["search_summary"],
                      "next":result["successor_ranking"][0]},indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
