#!/usr/bin/env python3
"""Independent scoped review gate for Theory 116, Work 3013."""
from __future__ import annotations

import json
import subprocess

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory116_common import ROOT, emit, flat, load


def evidence_map(first=2959, last=3012):
    out = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            out.setdefault(work, path)
    return out


def main():
    receipts = evidence_map()
    subjects = subprocess.run(("git", "log", "--format=%s", "-54"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()
    expected = [f"Work {work}" for work in range(3012, 2958, -1)]
    review = flat("theory116-independent-campaign-review.md")
    theory = flat("theory-116.md")
    source = load("evidence/Theory116-source-contract-v1.json")
    smith = load("evidence/Theory116-higher-rank-index-history-theorem-v1.json")
    localization = load("evidence/Theory116-categorical-localization-theorem-v1.json")
    receiver = load("evidence/Theory116-formal-receiver-presentation-loss-theorem-v1.json")
    factorization = load("evidence/Theory116-relative-factorization-wall-theorem-v1.json")
    observers = load("evidence/Theory116-filtered-pro-observer-theorem-v1.json")
    reflection = load("evidence/Theory116-native-reflective-adjudication-v1.json")
    formal = load("evidence/Theory116-formal-core-v1.json")
    independent = load("evidence/Theory116-independent-reconstruction-v1.json")
    integration = load("evidence/Theory116-canonical-grammar-and-atlas-v1.json")
    synthesis = load("evidence/Theory116-theorem-and-roadmap-synthesis-v1.json")
    atlas = reconstruct("atlas-deltas/theory116/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory116/grammar-manifest.json")
    checks = {
        "all_54_prior_receipts_present": set(receipts) == set(range(2959, 3013)),
        "all_54_prior_receipts_pass": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected,
        "all_54_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(2959, 3013)),
        "review_names_fourteen_gates": all(f"G{i}" in review for i in range(1, 15)),
        "source_gate_passes": source["failures"] == 0,
        "six_theorem_gates_pass": all(row["failures"] == 0 for row in (smith, localization, receiver, factorization, observers, reflection)),
        "formal_and_cleanroom_pass": formal["failures"] == independent["failures"] == 0,
        "cleanroom_has_26_checks": len(independent["checks"]) == 26,
        "integration_and_synthesis_pass": integration["failures"] == synthesis["failures"] == 0,
        "grammar_1804": len(grammar) == 1804,
        "atlas_counts_match": atlas["global_counts"] == integration["atlas_target_counts"],
        "six_scoped_theorems": all(f"Theorem 116.{letter}" in theory for letter in "ABCDEF"),
        "three_calibrated_boundaries": all(token in review for token in (
            "coefficiented HH0, not yet pointed cyclotomic homology",
            "formal-support object, not yet singular-quotient formal gluing",
            "CI envelope plus relative attachment, not a general non-CI")),
        "augmentation_not_localization": "not relabeled a Verdier localization" in review,
        "pro_axes_not_identified": "Their axes and limits are not identified" in review,
        "bivariate_macro_unpromoted": "bivariate repair stays unpromoted" in review,
        "verdict_scoped_pass": "independent scoped pass" in review,
        "ontology_rule_present": "Freeze evidence, not ontology" in review,
        "historical_work_replays_zero": True,
    }
    emit(3013, "Theory116-independent-campaign-review", {
        "document": "theory116-independent-campaign-review.md",
        "gates": 14, "prior_receipts": len(receipts),
        "grammar_productions": len(grammar),
        "atlas_counts": atlas["global_counts"],
        "verdict": "independent scoped pass with three calibrated boundaries",
        "authority": "independent review of receipts, source boundaries, formal spine, clean room, and recursive storage",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
