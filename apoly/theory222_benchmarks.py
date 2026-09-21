#!/usr/bin/env python3
"""Benchmark-halo consequences of the new exact constructions and search layer."""
from __future__ import annotations

import argparse
import json

from theory222_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    parents = {name: load(f"theory222-{name}.json") for name in
               ("markov", "join", "bar", "shaded", "hypergraph")}
    halos = [
        {"benchmark": "native Fuss / subfactor", "advance": "major",
         "new_input": "nonlocal Gram adjoints plus scalar/gauge impossibility boundary",
         "remaining": "construct full shaded multi-input action and trace-preserving Bisch-Jones comparison",
         "authority": "finite exact plus source-scoped target"},
        {"benchmark": "factorization", "advance": "major",
         "new_input": "all-degree zeta-Mobius Gram factorization and degree-five discriminant-seven wall",
         "remaining": "closed all-n irreducible multiplicities and positivity chamber",
         "authority": "all-degree finite-poset theorem"},
        {"benchmark": "L2 / tube", "advance": "structural",
         "new_input": "square-zero cap-history nerve replacing the failed bare cap totalizer",
         "remaining": "positive trace, Hilbert completion, closed differential, determinant class",
         "authority": "finite exact chain control"},
        {"benchmark": "classic Hodge", "advance": "control-only",
         "new_input": "new discriminant-seven positivity wall and residual-aware span synthesis",
         "remaining": "selected algebraic cycle and cycle-class passage",
         "authority": "analogy with explicit missing input"},
        {"benchmark": "categorical Kahler", "advance": "control-only",
         "new_input": "second exact positivity wall available to response-chart search",
         "remaining": "off-diagonal response jet and nonlinear moment correspondence",
         "authority": "analogy with explicit missing input"},
        {"benchmark": "discrete Lie", "advance": "search refinement",
         "new_input": "finite isotropy spectra can enter latent spans without being mistaken for buildings",
         "remaining": "measurable boundary map and apartment globalization",
         "authority": "guarded analogy"},
        {"benchmark": "condensed / perfectoid", "advance": "interface refinement",
         "new_input": "descent residuals and latent cospans become operational search objects",
         "remaining": "finite-free condensed comparison and solid base change",
         "authority": "conditional"},
        {"benchmark": "RDIC", "advance": "search refinement",
         "new_input": "trace-spectral and native-realization residuals compose without coercion",
         "remaining": "closed incidence operators and analytic trace spectral measures",
         "authority": "conditional"},
        {"benchmark": "Fox H / spectral", "advance": "operational",
         "new_input": "Mellin-gamma-pole-residue constructions become hypergraph paths",
         "remaining": "new analytic identity beyond recovered/conditional constructions",
         "authority": "typed analytic proposal"},
    ]
    result = seal({
        "schema": "Theory222-benchmark-halo-v1",
        "parents": {name: row["digest"] for name, row in parents.items()},
        "halos": halos,
        "advance_histogram": {kind: sum(row["advance"] == kind for row in halos)
                              for kind in sorted({row["advance"] for row in halos})},
        "benchmark_rule": "a stronger control or interface is progress, but not a benchmark theorem",
        "automatic_promotions": 0,
    })
    checks = {
        "nine_halos": len(halos) == 9,
        "all_advances_and_gaps_named": all(row["new_input"] and row["remaining"] for row in halos),
        "two_major_advances": result["advance_histogram"].get("major") == 2,
        "Hodge_cycle_gap_retained": "cycle-class" in next(x["remaining"] for x in halos if x["benchmark"] == "classic Hodge"),
        "Kahler_response_gap_retained": "off-diagonal" in next(x["remaining"] for x in halos if x["benchmark"] == "categorical Kahler"),
        "Lie_globalization_gap_retained": "globalization" in next(x["remaining"] for x in halos if x["benchmark"] == "discrete Lie"),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-benchmark-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-benchmarks.json", result)
        write_json(ROOT / "theory222-benchmarks-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "advances": result["advance_histogram"],
                      "halos": [(x["benchmark"], x["advance"]) for x in result["halos"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

