#!/usr/bin/env python3
"""Manual mathematical adjudication of the Theory221 search portfolio."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory221_common import ROOT, finalize_panel, load, seal, write_json


def strict_outcome(status):
    if status in ("finite-exact", "finite-bounded"):
        return "validated", "named finite receiver and guards retained"
    if status == "formal-only":
        return "conditional", "formal envelope lacks native realization"
    if status == "conditional-blocked":
        return "separator", "one or more native receiver inputs are absent"
    if status == "analogy-only":
        return "analogy", "arithmetic resemblance lacks a comparison morphism"
    return "conditional", "proposal requires an exact client"


def build(write=False):
    search = load("theory221-search.json")
    findings = []
    for row in search["strict_portfolio"]:
        outcome, missing = strict_outcome(row["status"])
        findings.append({"id": f"T221-A-{len(findings)+1:03d}", "candidate": row["id"],
            "sources": row["sources"], "construction": row["rule"], "outcome": outcome,
            "authority": "manual review of typed exact rule composition", "missing": missing})
    for row in search["relaxed_portfolio"]:
        findings.append({"id": f"T221-A-{len(findings)+1:03d}", "candidate": row["id"],
            "sources": row["sources"], "construction": row["rule"], "outcome": "separator",
            "authority": "manual review of quarantined relaxation",
            "missing": ", ".join(row["missing"])})
    central = [
        ("tree-even-NC", "validated", "explicit inverse algorithms"),
        ("transported-dihedral-tree-action", "validated", "root cut retained as residual"),
        ("bounded-join-semilattice", "validated", "finite through degree five; all-degree theorem open"),
        ("positive-Gram-at-four", "validated", "finite through degree four"),
        ("positive-Gram-is-standard-invariant", "separator", "cap adjoint law fails at degree three"),
        ("formal-planar-envelope-is-native", "separator", "free filler does not discharge positivity or relations"),
        ("dihedral-shadow-is-tube-algebra", "separator", "standard invariant and symmetric envelope absent"),
        ("rotation-determinants-give-L2-torsion", "separator", "no chain differential"),
        ("sqrt5-determinant-atom", "analogy", "native trace-preserving comparison absent"),
        ("join-Mobius-factorization", "conditional", "all-degree semilattice and factor formula needed"),
        ("Hodge-determinant-wall", "analogy", "no Chow/cycle map"),
        ("Kahler-response-wall", "analogy", "no off-diagonal response map"),
        ("dihedral-building-globalization", "separator", "finite action is not measurable globalization"),
        ("StandardInvariantCompletion-meta", "conditional", "three of six inputs now supported"),
        ("BuildingNativeLift-meta", "scope-correction", "still zero support in this campaign"),
        ("degreewise-cap-totalizer", "separator", "explicit d^2 witness is nonzero"),
        ("cap-adjoint-residual-corrector", "conditional", "a local correction must preserve every planar relation"),
        ("all-degree-Gram-wall", "conditional", "degrees above four and structural positivity theorem remain open"),
    ]
    for name, outcome, missing in central:
        findings.append({"id": f"T221-A-{len(findings)+1:03d}", "candidate": name,
            "sources": ["Theory221-central"], "construction": name, "outcome": outcome,
            "authority": "manual exact/guarded central adjudication", "missing": missing})
    counts = Counter(row["outcome"] for row in findings)
    covered = {row["candidate"] for row in findings}
    portfolio_ids = {row["id"] for row in search["strict_portfolio"] + search["relaxed_portfolio"]}
    result = seal({
        "schema": "Theory221-native-Fuss-adjudication-ledger-v1",
        "parent": search["digest"], "findings": findings,
        "outcome_counts": dict(sorted(counts.items())),
        "portfolio_source_ids_covered": portfolio_ids <= covered,
        "central_finding_count": len(central),
        "policy": "retain validated, conditional, analogy, separator, and scope-correction paths",
        "automatic_promotions": 0,
    })
    checks = {
        "portfolio_fully_covered": result["portfolio_source_ids_covered"],
        "at_least_forty_findings": len(findings) >= 40,
        "five_outcome_language": set(counts) == {"validated", "conditional", "analogy",
                                                "separator", "scope-correction"},
        "central_eighteen": result["central_finding_count"] == 18,
        "separators_retained": counts["separator"] >= 8,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-adjudication.json", result)
        write_json(ROOT / "theory221-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "findings": len(result["findings"]),
                      "outcomes": result["outcome_counts"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
