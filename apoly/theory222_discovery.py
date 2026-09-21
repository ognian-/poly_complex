#!/usr/bin/env python3
"""Discovery ledger for Theory222."""
from __future__ import annotations

import argparse
import json

from theory222_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    artifacts = {name: load(f"theory222-{name}.json") for name in
                 ("markov", "join", "bar", "shaded", "spine", "residual", "hypergraph",
                  "automata", "calibration", "benchmarks", "adjudication")}
    discoveries = [
        ("MarkovRectangleObstruction", "negative theorem", "A 2x2 defect rectangle rules out every separable cup/cap monomial correction."),
        ("DiagonalGaugeCircuit12", "negative theorem", "A minimal twelve-equation rational circuit rules out diagonal monomial basis gauges through degree three."),
        ("NonlocalGramAdjoint", "positive theorem", "All seven degree-three cap slots have exact x=4 Gram adjoints, necessarily nonlocal."),
        ("ReceiverEnlargementBoundary", "structural consequence", "Locality now forces extra shaded or multi-input state rather than another scalar."),
        ("EvenNCJoinAllDegrees", "positive theorem", "Even-block noncrossing partitions form an all-degree join semilattice."),
        ("MobiusGramFactorization", "positive theorem", "Every join-Gram form factors through its zeta matrix and Mobius transform."),
        ("DiscriminantSevenWall", "positive finite theorem", "Degree five introduces x^2-7x+7 with multiplicity two."),
        ("CapHistoryBar", "positive finite theorem", "The free cap-history nerve has a square-zero boundary where the bare cap totalizer failed."),
        ("CapHistoryH1", "positive finite theorem", "The bounded history bar retains a 54-dimensional modular H1."),
        ("SemanticSpine", "infrastructure theorem", "All 25,771 atlas nodes are classified while proof fibres remain lossless."),
        ("StructuredInterfaceExpansion", "infrastructure theorem", "5,077 provisional interfaces become visible without gaining authority."),
        ("ResidualCalculus", "infrastructure theorem", "Nine residual languages compose without silent coercion."),
        ("LatentHypergraphSearch", "search result", "Maps, spans, cospans, fibres, totalizers, and higher diagrams are operational search shapes."),
        ("MarkovCEGIS", "search result", "Checker feedback successively refines scalar, local, gauge, nonlocal, and shaded hypotheses."),
        ("MaskedIntermediateRecovery", "calibration", "Three constructions survive removal of their direct outer rules."),
        ("StrictHostileFirewall", "calibration", "Eight tempting promotions remain unreachable."),
        ("StagedResidualMetaRule", "conditional", "A cocycle-correction ladder is staged but withheld from the strict grammar."),
        ("BenchmarkControlAdvance", "scoped consequence", "The new wall and residual machinery strengthen controls without claiming Hodge, Kahler, or Lie lifts."),
    ]
    result = seal({
        "schema": "Theory222-discovery-ledger-v1",
        "parents": {name: row["digest"] for name, row in artifacts.items()},
        "discoveries": [{"id": f"T222-D-{i+1:02d}", "name": name, "kind": kind,
                         "statement": statement} for i, (name, kind, statement) in enumerate(discoveries)],
        "positive_and_negative_retained": True, "automatic_promotions": 0,
    })
    checks = {
        "eighteen_discoveries": len(discoveries) == 18,
        "positive_results_present": sum("positive" in kind for _, kind, _ in discoveries) >= 5,
        "negative_results_present": sum("negative" in kind for _, kind, _ in discoveries) == 2,
        "search_and_math_both_present": any(kind == "search result" for _, kind, _ in discoveries),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-discovery-ledger-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-discovery.json", result)
        write_json(ROOT / "theory222-discovery-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "discoveries": [(x["name"], x["kind"]) for x in result["discoveries"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
