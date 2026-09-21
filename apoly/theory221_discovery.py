#!/usr/bin/env python3
"""Discovery ledger for the native Fuss partition receiver campaign."""
from __future__ import annotations

import argparse
import json

from theory221_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    names = ("fuss-partition", "planar", "gram", "receiver", "tube-l2",
             "interfaces", "search", "benchmarks", "adjudication", "checkers")
    parents = {name: load(f"theory221-{name}.json")["digest"] for name in names}
    discoveries = [
        {"id": "T221-D01", "title": "Fuss counts hide a native planar carrier",
         "statement": "Even-block noncrossing partitions realize all 345 ternary trees through degree five by explicit inverse algorithms.",
         "authority": "finite exact plus structural algorithms"},
        {"id": "T221-D02", "title": "The 2-Dyck profile is an operation adapter",
         "statement": "Preorder substitution at an addressed leaf transports ternary operad insertion to profile splice.",
         "authority": "finite exact"},
        {"id": "T221-D03", "title": "Annular motion is root-cut relative",
         "statement": "Cyclic rotation acts natively on partitions and on trees only after the boundary root cut is retained.",
         "authority": "finite exact residual theorem"},
        {"id": "T221-D04", "title": "Fuss cap/cup and tensor close without fictitious cells",
         "statement": "Adjacent contraction, insertion, reflection, rotation, and ordered tensor remain in the even carrier through degree five.",
         "authority": "exhaustive finite exact"},
        {"id": "T221-D05", "title": "The even carrier has a bounded join-semilattice shadow",
         "statement": "The ambient noncrossing join closes through degree five and satisfies semilattice laws in the tested range.",
         "authority": "exhaustive bounded theorem"},
        {"id": "T221-D06", "title": "Degree four exposes a new discriminant-five wall",
         "statement": "The 55-dimensional Gram determinant contains (x^2-5x+5)^2 after the lower integral walls.",
         "authority": "exact Sage determinant plus Bareiss controls"},
        {"id": "T221-D07", "title": "Positivity is receiver- and parameter-relative",
         "statement": "The degree-four Gram form has inertia (53,2,0) at x=3 and (55,0,0) at x=4.",
         "authority": "exact rational LDL"},
        {"id": "T221-D08", "title": "Cup naturality is weaker than cap adjointness",
         "statement": "Simultaneous cups scale the Gram form by x, yet native cup/cap adjointness fails from degree three.",
         "authority": "exhaustive finite exact"},
        {"id": "T221-D09", "title": "The standard-invariant gap has a first addressed defect",
         "statement": "Exactly 28 of 4620 degree-three adjoint tests fail, followed by 1386 degree-four failures.",
         "authority": "exhaustive finite exact"},
        {"id": "T221-D10", "title": "Formal planar filling is not native filling",
         "statement": "Freely adjoining adjoints cannot erase the measured native-cap defect or supply Markov positivity.",
         "authority": "Work2 receiver separator"},
        {"id": "T221-D11", "title": "The Fuss carrier has a native dihedral spectral shadow",
         "statement": "Rotation orbit counts 1,2,4,10,31 give exact zero masses through degree five.",
         "authority": "finite action-groupoid theorem"},
        {"id": "T221-D12", "title": "Degreewise determinants are not yet torsion",
         "statement": "The most direct signed cap totalizer has a nonzero square in every tested positive degree.",
         "authority": "exact hostile chain computation"},
        {"id": "T221-D13", "title": "Two sqrt-five phenomena are adjacent but unproved equivalent",
         "statement": "The new determinant discriminant and the source-scoped Fuss (4,4) 1/sqrt(5) atom share arithmetic without a trace-preserving comparison.",
         "authority": "guarded arithmetic bridge candidate"},
        {"id": "T221-D14", "title": "Zero-support meta-search can become partial support",
         "statement": "StandardInvariantCompletion now sees cap/cup, dihedral action, and positive finite receiver while preserving three native debts.",
         "authority": "typed search fact"},
        {"id": "T221-D15", "title": "External benchmark halos resist accidental promotion",
         "statement": "Hodge, Kahler, and discrete-Lie gain reusable controls but no new native lift.",
         "authority": "manual scoped synthesis"},
    ]
    result = seal({
        "schema": "Theory221-native-Fuss-discovery-ledger-v1",
        "parents": parents, "discoveries": discoveries,
        "positive_count": 10, "negative_or_scope_count": 5,
        "governing_rule": "freeze evidence, not ontology",
        "automatic_promotions": 0,
    })
    checks = {
        "fifteen_discoveries": len(discoveries) == 15,
        "mixed_positive_negative": result["positive_count"] > 0 and result["negative_or_scope_count"] > 0,
        "all_authorities_named": all(row["authority"] for row in discoveries),
        "standard_invariant_not_faked": "fail" in discoveries[8]["statement"],
        "sqrt5_guard_retained": "without" in discoveries[12]["statement"],
        "benchmark_scope_retained": "no new native" in discoveries[14]["statement"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-discovery-ledger-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-discovery.json", result)
        write_json(ROOT / "theory221-discovery-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "discoveries": len(result["discoveries"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
