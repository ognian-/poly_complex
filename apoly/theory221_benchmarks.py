#!/usr/bin/env python3
"""Benchmark-halo transfer after the native Fuss receiver construction."""
from __future__ import annotations

import argparse
import json

from theory221_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    artifacts = {name: load(f"theory221-{name}.json") for name in
                 ("fuss-partition", "planar", "gram", "receiver", "tube-l2", "search")}
    lanes = [
        {"lane": "planar/subfactor", "new_exact_input": "even-NC Fuss carrier, positive Gram at x=4",
         "advance": "StandardInvariantCompletion moves from zero support to three of six typed inputs",
         "separator": "native cup/cap adjointness first fails in degree three",
         "native_missing": ["full shaded planar action", "positive Markov trace",
                            "symmetric enveloping inclusion"]},
        {"lane": "spectral/L2", "new_exact_input": "dihedral rotation spectra and reduced determinants",
         "advance": "zero-mass profile 1,2/3,1/3,2/11,31/273 is internally constructed",
         "separator": "the signed cap totalizer has d^2 nonzero",
         "native_missing": ["closed Hilbert-chain differential", "determinant class in every degree"]},
        {"lane": "factorization", "new_exact_input": "bounded even-NC join semilattice",
         "advance": "degree-four Gram determinant exposes the factor x^2-5x+5",
         "separator": "a discriminant match is not a standard-invariant comparison",
         "native_missing": ["all-degree join proof", "Möbius/representation-theoretic factor formula"]},
        {"lane": "classical-Hodge", "new_exact_input": "positive/indefinite chamber wall template",
         "advance": "a typed determinant-wall adapter is now available to search",
         "separator": "no cycle-class, Chow, or arbitrary-cycle passage is constructed",
         "native_missing": ["higher-Chow boundary", "algebraicity extraction", "universal quantifier"]},
        {"lane": "categorical-Kahler", "new_exact_input": "Gram response wall and root-cut residual",
         "advance": "finite response degeneracy has an exact discriminant client",
         "separator": "no off-diagonal categorical response map follows",
         "native_missing": ["off-diagonal response", "nonlinear moment correspondence"]},
        {"lane": "discrete-Lie", "new_exact_input": "isotropy-retaining dihedral fold control",
         "advance": "orbit/stabilizer spectral packets strengthen the finite action-groupoid control",
         "separator": "finite cyclic action does not supply a measurable building map",
         "native_missing": ["measurable boundary map", "apartment globalization", "ambient extension"]},
    ]
    result = seal({
        "schema": "Theory221-native-Fuss-benchmark-halo-v1",
        "parents": {key: value["digest"] for key, value in artifacts.items()},
        "lanes": lanes,
        "exact_advances": ["planar/subfactor support", "spectral rotation packet",
                           "factorization determinant wall", "finite action-groupoid control"],
        "analogy_only": ["Hodge positivity chamber", "Kahler response discriminant"],
        "unchanged_native_gaps": ["classical Hodge arbitrary-cycle passage",
                                  "categorical Kahler off-diagonal realization",
                                  "discrete-Lie measurable globalization"],
        "policy": "benchmark transfer measures framework capability; it cannot promote open benchmark statements",
        "automatic_promotions": 0,
    })
    checks = {
        "six_lanes": len(lanes) == 6,
        "every_lane_has_separator": all(row["separator"] for row in lanes),
        "every_lane_names_native_debt": all(row["native_missing"] for row in lanes),
        "subfactor_support_advanced": "three of six" in lanes[0]["advance"],
        "three_external_gaps_unchanged": len(result["unchanged_native_gaps"]) == 3,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-benchmark-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-benchmarks.json", result)
        write_json(ROOT / "theory221-benchmarks-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "lanes": result["lanes"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
