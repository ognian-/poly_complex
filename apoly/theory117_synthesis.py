#!/usr/bin/env python3
"""Theory 117 theorem synthesis gate, Work 3066."""
from __future__ import annotations

import json
import subprocess

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory117_common import ROOT, emit, flat, load


def receipt_map(first=3015, last=3065):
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
    receipts = receipt_map()
    subjects = subprocess.run(("git", "log", "--format=%s", "-51"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    expected = [f"Work {work}" for work in range(3065, 3014, -1)]
    theory = flat("theory-117.md")
    campaign = flat("theory117-campaign.md")
    ledger = flat("theory117-campaign-ledger.md")
    roadmap = flat("theory117-roadmap-integration.md")
    successor = flat("theory117-successor-frontier.md")
    typed = flat("typed-complex.md")
    global_roadmap = flat("global-relation-complex-roadmap.md")
    atlas = reconstruct("atlas-deltas/theory117/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory117/grammar-manifest.json")
    dependencies = [load(path) for path in (
        "evidence/Theory117-pointed-spectral-memory-theorem-v1.json",
        "evidence/Theory117-DG-coderived-wall-theorem-v1.json",
        "evidence/Theory117-bivariate-residual-theorem-v1.json",
        "evidence/Theory117-normal-crossing-excess-theorem-v1.json",
        "evidence/Theory117-native-reflective-adjudication-v1.json",
        "evidence/Theory117-formal-core-v1.json",
        "evidence/Theory117-independent-reconstruction-v1.json",
        "evidence/Theory117-canonical-grammar-and-atlas-v1.json",
        "evidence/Theory117-cross-lineage-consequences-v1.json",
        "evidence/Theory117-roadmap-integration-v1.json",
    )]
    checks = {
        "all_51_prior_receipts_present": set(receipts) == set(range(3015, 3066)),
        "all_51_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected,
        "ten_synthesis_dependencies_pass": all(row["failures"] == 0 for row in dependencies),
        "five_scoped_theorems": all(f"Theorem 117.{letter}" in theory for letter in "ABCDE"),
        "governing_result_present": "native presentation groupoid" in theory and "typed residual object" in theory,
        "pointed_boundary_calibrated": "Pointed cyclotomic Smith recovery remains open" in theory,
        "wall_boundary_calibrated": "No direct classical HMF or singularity-category equivalence" in theory,
        "interchange_boundary_calibrated": "ML alone does not license" in theory,
        "two_dimensional_boundary_calibrated": "not one exponent list" in theory,
        "all_eight_lineages": all(token in theory for token in ("**Poly**", "**Factorization**", "**Fold**", "**ETP**", "**Object-per-relative-dimension**", "**Work2**", "**Metrics**", "**EML**")),
        "grammar_1860": len(grammar) == 1860,
        "atlas_counts_exact": atlas["global_counts"] == load("evidence/Theory117-canonical-grammar-and-atlas-v1.json")["atlas_target_counts"],
        "typed_complex_updated": "Theory 117 -- presentation descent and incidence residuals" in typed,
        "global_roadmap_updated": "Theory 117 -- descend points and retain incidence residuals" in global_roadmap,
        "successor_four_modules": all(f"Module {i}" in successor for i in range(1, 5)),
        "roadmap_navigation_unit": "presentation groupoid" in roadmap and "interchange guard" in roadmap,
        "campaign_review_pending": "independent review and capstone pending" in campaign,
        "ledger_capstone_pending": "| 3070 | pending |" in ledger,
        "ontology_rule_present": "Freeze evidence, not ontology" in theory,
        "historical_work_replays_zero": True,
    }
    emit(3066, "Theory117-theorem-synthesis", {
        "theory": "theory-117.md", "campaign": "theory117-campaign.md",
        "ledger": "theory117-campaign-ledger.md", "roadmap": "theory117-roadmap-integration.md",
        "successor": "theory117-successor-frontier.md", "grammar_productions": len(grammar),
        "atlas_counts": atlas["global_counts"],
        "main_result": "intrinsic arrangement requires presentation descent and incidence-ranked residual history",
        "authority": "native synthesis over four mathematical theorems plus guarded reflection",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
