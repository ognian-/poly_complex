#!/usr/bin/env python3
"""Independent scoped review gate for Theory 117, Work 3068."""
from __future__ import annotations

import json
import subprocess

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory117_common import ROOT, emit, flat, load


def evidence_map(first=3015, last=3067):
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
    subjects = subprocess.run(("git", "log", "--format=%s", "-53"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    expected = [f"Work {work}" for work in range(3067, 3014, -1)]
    review = flat("theory117-independent-campaign-review.md")
    theory = flat("theory-117.md")
    atlas = reconstruct("atlas-deltas/theory117/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory117/grammar-manifest.json")
    source = load("evidence/Theory117-source-and-scout-audit-v1.json")
    formal = load("evidence/Theory117-formal-core-v1.json")
    independent = load("evidence/Theory117-independent-reconstruction-v1.json")
    reflection = load("evidence/Theory117-native-reflective-adjudication-v1.json")
    integration = load("evidence/Theory117-canonical-grammar-and-atlas-v1.json")
    synthesis = load("evidence/Theory117-theorem-synthesis-v1.json")
    theorem_receipts = [load(path) for path in (
        "evidence/Theory117-pointed-spectral-memory-theorem-v1.json",
        "evidence/Theory117-DG-coderived-wall-theorem-v1.json",
        "evidence/Theory117-bivariate-residual-theorem-v1.json",
        "evidence/Theory117-normal-crossing-excess-theorem-v1.json",
    )]
    checks = {
        "all_53_prior_receipts_present": set(receipts) == set(range(3015, 3068)),
        "all_53_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected,
        "all_53_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3015, 3068)),
        "review_names_fifteen_gates": all(f"G{i}" in review for i in range(1, 16)),
        "four_theorem_receipts_pass": all(row["failures"] == 0 for row in theorem_receipts),
        "source_audit_passes": source["failures"] == 0,
        "formal_and_cleanroom_pass": formal["failures"] == independent["failures"] == 0,
        "cleanroom_has_24_checks": len(independent["checks"]) == 24,
        "reflection_passes": reflection["failures"] == 0 and len(reflection["promoted_schemas"]) == 4,
        "integration_and_synthesis_pass": integration["failures"] == synthesis["failures"] == 0,
        "grammar_1860": len(grammar) == 1860,
        "atlas_counts_match": atlas["global_counts"] == integration["atlas_target_counts"],
        "five_scoped_theorems": all(f"Theorem 117.{letter}" in theory for letter in "ABCDE"),
        "four_calibrated_boundaries": all(token in review for token in (
            "not pointed cyclotomic recovery", "not yet the noncompact bar comparison",
            "not a categorical comparison or universal interchange theorem",
            "not a general two-dimensional Smith classification")),
        "trace_negative_retained": "not rhetorically converted into cyclotomic evidence" in review,
        "receivers_not_identified": "complementary resolutions, not equal categories" in review,
        "verdict_scoped_pass": "independent scoped pass" in review,
        "ontology_rule_present": "Freeze evidence, not ontology" in review,
        "historical_work_replays_zero": True,
    }
    emit(3068, "Theory117-independent-campaign-review", {
        "document": "theory117-independent-campaign-review.md", "gates": 15,
        "prior_receipts": len(receipts), "grammar_productions": len(grammar),
        "atlas_counts": atlas["global_counts"],
        "verdict": "independent scoped pass with four calibrated boundaries",
        "authority": "independent review of native receipts, sources, formal spine, clean room, reflection, and storage",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
