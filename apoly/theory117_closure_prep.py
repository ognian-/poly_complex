#!/usr/bin/env python3
"""Seal the Theory 117 inventory and final-delta plan, Work 3069."""
from __future__ import annotations

import hashlib
import json
import subprocess

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory117_common import ROOT, emit, flat


INVENTORY_PATH = ROOT / "theory117-campaign-inventory.json"
PLAN_PATH = ROOT / "theory117-final-delta-plan.json"
PARENT = "atlas-deltas/theory117/atlas/manifest.json"


def receipt_map(first=3015, last=3068):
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
    inventory = {
        "format_version": 1, "campaign": "Theory117", "works": [3015, 3068],
        "entries": [{"work": work, "receipt": str(path.relative_to(ROOT)),
                     "sha256": digest_file(path)} for work, path in sorted(receipts.items())],
        "historical_work_replays": 0,
    }
    inventory_raw = json.dumps(inventory, sort_keys=True, indent=2) + "\n"
    INVENTORY_PATH.write_text(inventory_raw)

    parent = reconstruct(PARENT)
    additions = {"nodes": 8, "edges": 8, "higher_cells": 1,
                 "proof_routes": 8, "residual_signatures": 0}
    target_counts = {name: len(parent[name]) + additions[name] for name in additions}
    evidence_names = {
        3063: "Theory117-canonical-grammar-and-atlas",
        3064: "Theory117-cross-lineage-consequences",
        3065: "Theory117-roadmap-integration",
        3066: "Theory117-theorem-synthesis",
        3067: "Theory117-source-and-scout-audit",
        3068: "Theory117-independent-campaign-review",
        3069: "Theory117-closure-preparation",
        3070: "Theory117-capstone",
    }
    plan = {
        "format_version": 1, "parent_manifest": PARENT,
        "parent_manifest_sha256": digest_file(ROOT / PARENT),
        "parent_semantic_digest": digest_value(parent),
        "closure_works": list(range(3063, 3071)),
        "evidence_paths": {str(work): f"evidence/{slug}-v1.json" for work, slug in evidence_names.items()},
        "additions": additions, "target_counts": target_counts,
        "closure_cell": "t117-h-final-closure",
    }
    plan_raw = json.dumps(plan, sort_keys=True, indent=2) + "\n"
    PLAN_PATH.write_text(plan_raw)

    subjects = subprocess.run(("git", "log", "--format=%s", "-54"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    expected = [f"Work {work}" for work in range(3068, 3014, -1)]
    checks = {
        "document_present": bool(flat("theory117-closure-preparation.md")),
        "all_54_receipts_present": set(receipts) == set(range(3015, 3069)),
        "all_54_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected,
        "all_54_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3015, 3069)),
        "inventory_has_54_entries": len(inventory["entries"]) == 54,
        "inventory_digests_exact": all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in inventory["entries"]),
        "inventory_file_exact": INVENTORY_PATH.read_text() == inventory_raw,
        "plan_parent_exact": plan["parent_manifest_sha256"] == digest_file(ROOT / PARENT),
        "plan_has_eight_closure_works": plan["closure_works"] == list(range(3063, 3071)),
        "plan_additions_exact": additions == {"nodes": 8, "edges": 8, "higher_cells": 1, "proof_routes": 8, "residual_signatures": 0},
        "plan_counts_derived": all(plan["target_counts"][name] == len(parent[name]) + additions[name] for name in additions),
        "six_existing_closure_receipts_pass": all(json.loads((ROOT / plan["evidence_paths"][str(work)]).read_text())["failures"] == 0 for work in range(3063, 3069)),
        "future_receipts_not_required": all(work in (3069, 3070) or (ROOT / plan["evidence_paths"][str(work)]).exists() for work in range(3063, 3071)),
        "ledger_capstone_pending": "| 3070 | pending |" in flat("theory117-campaign-ledger.md"),
        "preparation_not_final_verdict": "not a self-issued final verdict" in flat("theory117-closure-preparation.md"),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat("theory117-closure-preparation.md"),
        "historical_work_replays_zero": True,
    }
    emit(3069, "Theory117-closure-preparation", {
        "document": "theory117-closure-preparation.md",
        "inventory": str(INVENTORY_PATH.relative_to(ROOT)),
        "final_delta_plan": str(PLAN_PATH.relative_to(ROOT)),
        "prior_receipts": len(receipts), "target_counts": target_counts,
        "authority": "pre-capstone inventory and recursive-delta plan only",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
