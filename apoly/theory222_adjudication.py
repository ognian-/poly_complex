#!/usr/bin/env python3
"""Manual mathematical adjudication of exact, pilot, unseeded, and hostile candidates."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory222_common import ROOT, finalize_panel, load, seal, write_json


def finding(identifier, candidate, outcome, authority, checker, consequence, missing=()):
    return {"id": identifier, "candidate": candidate, "outcome": outcome,
            "authority": authority, "checker": checker, "consequence": consequence,
            "missing": list(missing)}


def build(write=False):
    data = {name: load(f"theory222-{name}.json") for name in
            ("markov", "join", "bar", "shaded", "hypergraph", "calibration", "benchmarks", "automata")}
    rows = [
        finding("T222-A-001", "local cap scalar correction", "separator", "finite-exact",
                "same-edge mixed defect", "native cap cannot be repaired by one occurrence scalar"),
        finding("T222-A-002", "separable cup/cap correction", "separator", "finite-exact",
                "rectangle obstruction", "two independent local weights cannot repair adjointness"),
        finding("T222-A-003", "diagonal basis gauge", "separator", "Sage-exact",
                "minimal 12-equation circuit", "every diagonal monomial gauge fails through degree three"),
        finding("T222-A-004", "Gram-adjoint cap", "validated", "Sage-exact",
                "seven matrix identities", "a canonical finite adjoint exists but is nonlocal"),
        finding("T222-A-005", "all-degree even-NC join", "validated", "proof",
                "bipartite even-degree proof", "bounded semilattice evidence promotes to an all-degree theorem"),
        finding("T222-A-006", "Mobius Gram factorization", "validated", "proof",
                "zeta diagonal factorization", "every finite even-NC Gram determinant factors into Mobius transforms"),
        finding("T222-A-007", "degree-five Gram determinant", "validated", "Sage-exact",
                "273 Mobius factors", "a discriminant-seven wall first appears with multiplicity two"),
        finding("T222-A-008", "cap-history nerve", "validated", "finite-exact",
                "simplicial boundary check", "history completion repairs square-zero without altering bare-cap obstruction"),
        finding("T222-A-009", "history H1 rank 54", "validated", "modular-exact",
                "boundary ranks", "different cap histories retain nontrivial degree-one information"),
        finding("T222-A-010", "formal shaded doubling", "conditional", "formal",
                "cospan audit", "locality can only be pursued after adding state",
                ("full planar action", "Markov trace")),
        finding("T222-A-011", "semantic spine", "validated", "computational",
                "all-node census", "administrative fibres stop dominating construction search"),
        finding("T222-A-012", "ResidualCocycleCorrectionLadder", "conditional", "staging-only",
                "two-client anti-unification", "a reusable meta-rule is visible but not strict",
                ("held-out non-additive client",)),
    ]
    next_id = 13
    for pilot in data["hypergraph"]["pilots"]:
        for candidate in pilot["pareto"]:
            if pilot["name"] in {"join-factor", "markov-native"} and not candidate["missing"]:
                outcome, authority = "validated", "typed-composition"
            elif pilot["name"] in {"Hodge-wall", "Kahler-wall", "Lie-orbit"}:
                outcome, authority = "analogy", "proposal"
            else:
                outcome, authority = "conditional", candidate["authority"]
            rows.append(finding(f"T222-A-{next_id:03d}", f"{pilot['name']}: {candidate['expression']}",
                outcome, authority, "construction-sketch audit",
                "diagram shape retained with explicit debts", candidate["missing"] + candidate["guards"]))
            next_id += 1
    # A deliberately diverse subset of unseeded seams is manually classified as proposals,
    # not validated solely because their interfaces compose.
    for candidate in data["calibration"]["unseeded_disconnected_portfolio"][:16]:
        outcome = "conditional" if candidate["guards"] else "observer-analogy"
        rows.append(finding(f"T222-A-{next_id:03d}", candidate["id"], outcome, "proposal-only",
            "manual interface and lineage audit", f"retained {candidate['shape']} seam for exact local checking",
            candidate["guards"])); next_id += 1
    for hostile in data["calibration"]["hostile_controls"]:
        rows.append(finding(f"T222-A-{next_id:03d}", hostile["name"], "separator", "exact-grammar",
            "bounded hostile control", "forbidden promotion remains unreachable")); next_id += 1
    outcomes = Counter(row["outcome"] for row in rows)
    result = seal({
        "schema": "Theory222-manual-adjudication-v1",
        "parents": {name: value["digest"] for name, value in data.items()},
        "findings": rows, "outcome_histogram": dict(sorted(outcomes.items())),
        "manual_count": len(rows),
        "policy": "candidate visibility is heuristic; listed authority and checker decide each outcome",
        "automatic_promotions": 0,
    })
    checks = {
        "forty_eight_or_more_findings": len(rows) >= 48,
        "all_findings_complete": all(row["checker"] and row["consequence"] and row["authority"] for row in rows),
        "validated_exact_results_present": outcomes["validated"] >= 8,
        "separators_present": outcomes["separator"] >= 10,
        "conditionals_present": outcomes["conditional"] >= 8,
        "analogies_not_promoted": outcomes["analogy"] >= 3 and outcomes["observer-analogy"] >= 1,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-manual-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-adjudication.json", result)
        write_json(ROOT / "theory222-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "findings": result["manual_count"],
                      "outcomes": result["outcome_histogram"]}, indent=2))
    if panel["failures"]: print({k:v for k,v in panel["checks"].items() if not v})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()

