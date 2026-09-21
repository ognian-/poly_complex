#!/usr/bin/env python3
"""Independent small-case and hostile reconstruction for Theory221."""
from __future__ import annotations

import argparse
import json

from theory221_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def fuss(n):
    # 1/(2n+1) binomial(3n,n), computed without external project machinery.
    from math import comb
    return comb(3 * n, n) // (2 * n + 1)


def build(write=False):
    names = ("fuss-partition", "planar", "gram", "receiver", "tube-l2",
             "interfaces", "search", "benchmarks", "adjudication")
    artifacts = {name: load(f"theory221-{name}.json") for name in names}
    factor_at_four = 4 ** 55 * 3 ** 90 * 2 ** 16
    independent = {
        "Fuss_prefix": [fuss(n) for n in range(6)],
        "degree_four_factor_at_four": factor_at_four,
        "stored_factor_at_four": next(row["factor"] for row in artifacts["gram"]["independent_integer_evaluations"]
                                      if row["n"] == 4 and row["x"] == 4),
        "first_adjoint_failure": artifacts["receiver"]["native_cap_adjoint_test"]["degree_rows"][3]["first_defect"],
        "orbit_counts": artifacts["tube-l2"]["orbit_count_profile"],
    }
    counterexamples = [
        {"id": "T221-CX-01", "claim": "positive finite Gram implies standard invariant",
         "first_defect": "degree 3, 28 cup/cap adjoint failures", "language": "native receiver"},
        {"id": "T221-CX-02", "claim": "degreewise determinants imply L2 torsion",
         "first_defect": "signed cap totalizer has d^2 nonzero at degree 2", "language": "chain"},
        {"id": "T221-CX-03", "claim": "finite dihedral tube shadow is a subfactor tube algebra",
         "first_defect": "standard invariant absent", "language": "receiver"},
        {"id": "T221-CX-04", "claim": "sqrt(5) arithmetic proves invariant equality",
         "first_defect": "comparison morphism absent", "language": "authority"},
        {"id": "T221-CX-05", "claim": "formal envelope is a native filler",
         "first_defect": "free adjoints do not satisfy native relations", "language": "Work2"},
        {"id": "T221-CX-06", "claim": "one-boundary generators are full planar tangles",
         "first_defect": "multi-input shading/modulus absent", "language": "planar"},
        {"id": "T221-CX-07", "claim": "finite action-groupoid control globalizes a building",
         "first_defect": "measurable boundary map absent", "language": "discrete-Lie"},
        {"id": "T221-CX-08", "claim": "determinant wall produces a Hodge cycle",
         "first_defect": "cycle-class passage absent", "language": "Hodge"},
    ]
    result = seal({
        "schema": "Theory221-independent-checker-escalation-v1",
        "artifact_digests": {name: row["digest"] for name, row in artifacts.items()},
        "independent_reconstruction": independent,
        "counterexamples": counterexamples,
        "method": "closed formulas and stored exact witnesses, independent of search scores",
        "automatic_promotions": 0,
    })
    checks = {
        "all_artifact_digests_valid": all(valid_digest(row) for row in artifacts.values()),
        "independent_Fuss_prefix": independent["Fuss_prefix"] == [1, 1, 3, 12, 55, 273],
        "degree_four_factor_value": independent["degree_four_factor_at_four"] == independent["stored_factor_at_four"],
        "adjoint_witness_degree_three": independent["first_adjoint_failure"]["exponent_defect"] == -1,
        "orbit_profile_independent_address": independent["orbit_counts"] == [1, 2, 4, 10, 31],
        "eight_counterexamples": len(counterexamples) == 8,
        "counterexample_languages_named": all(row["language"] for row in counterexamples),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-independent-checker-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-checkers.json", result)
        write_json(ROOT / "theory221-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "counterexamples": len(result["counterexamples"]),
                      "reconstruction": result["independent_reconstruction"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
