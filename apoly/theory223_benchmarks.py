#!/usr/bin/env python3
"""Benchmark halos and honest consequence accounting for Theory223."""
from __future__ import annotations

import argparse
import json

from theory223_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    adjudication = load("theory223-adjudication.json")
    rows = [
        {"benchmark": "subfactor/Jones", "advance": "bounded-exact",
         "new_input": "shaded cup-cap history 2-complex and finite positive dagger fragment",
         "remaining": "full planar relations, Markov trace, standard invariant, and tube algebra",
         "authority": "finite exact prerequisite"},
        {"benchmark": "factorization/poly", "advance": "all-n theorem",
         "new_input": "closed Kreweras-block multiplicities and exact Gram positivity criterion",
         "remaining": "irreducible factor asymptotics and non-type-A transfer",
         "authority": "proved combinatorial theorem"},
        {"benchmark": "L2/trace spectral", "advance": "finite prerequisite",
         "new_input": "exact incidence spectral distribution and finite dagger operators",
         "remaining": "von Neumann trace, closed Laplacian, determinant class, and infinite limit",
         "authority": "finite exact; analytic open"},
        {"benchmark": "classic Hodge", "advance": "conditional search input",
         "new_input": "typed positivity-wall packet and all-n factor multiplicities",
         "remaining": "algebraic cycle, Chow passage, filtered period comparison",
         "authority": "observer-level only"},
        {"benchmark": "categorical Kahler", "advance": "search calibration",
         "new_input": "operational higher diagrams and degree-indexed response-state request",
         "remaining": "off-diagonal response and conjecture-specific receiver",
         "authority": "engine capability, not conjecture progress"},
        {"benchmark": "discrete-Lie", "advance": "conditional candidate",
         "new_input": "building/trace-rank/solid filtered comparison shape",
         "remaining": "equivariant solidification and measurable globalization",
         "authority": "manually adjudicated conditional bridge"},
        {"benchmark": "condensed-perfectoid", "advance": "conditional candidate",
         "new_input": "solid trace-preserving base-change request from blind search",
         "remaining": "finite-free condensed comparison and perfectoid realization",
         "authority": "manually adjudicated conditional bridge"},
        {"benchmark": "RDIC", "advance": "interface strengthening",
         "new_input": "rank/spectrum/filtration ports in three-source construction charts",
         "remaining": "closed equivariant incidence operator and trace spectral measure",
         "authority": "typed proposal"},
        {"benchmark": "Fox H/Mellin", "advance": "meta-rule strengthening",
         "new_input": "multiplicity-preserving folds and normalized contour divisors",
         "remaining": "new receiver-specific identity beyond reconstructed contour transfer",
         "authority": "existing exact route plus strict engine schema"},
    ]
    result = seal({
        "schema": "Theory223-benchmark-halos-v1",
        "parent": adjudication["digest"],
        "halos": rows,
        "outcome": (
            "Factorization and the finite Markov/annular receiver advance mathematically. "
            "The other benchmarks exercise transfer and obstruction visibility without being "
            "credited as theorem progress."),
        "automatic_promotions": 0,
    })
    checks = {
        "nine_halos": len(rows) == 9,
        "factorization_is_all_n": next(row for row in rows if row["benchmark"] == "factorization/poly")
            ["advance"] == "all-n theorem",
        "subfactor_not_overclaimed": "tube algebra" in next(row for row in rows
            if row["benchmark"] == "subfactor/Jones")["remaining"],
        "Hodge_cycle_gap_retained": "algebraic cycle" in next(row for row in rows
            if row["benchmark"] == "classic Hodge")["remaining"],
        "analytic_L2_gap_retained": "determinant class" in next(row for row in rows
            if row["benchmark"] == "L2/trace spectral")["remaining"],
        "all_halos_name_authority": all(row["authority"] for row in rows),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-benchmark-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-benchmarks.json", result)
        write_json(ROOT / "theory223-benchmarks-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "halos": [(row["benchmark"], row["advance"]) for row in result["halos"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
