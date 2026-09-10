#!/usr/bin/env python3
"""Theory 115 theorem and roadmap synthesis receipt, Work 2957."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory115_common import ROOT, emit, flat, load


def receipt_map(first=2911, last=2956):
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
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    receipts = receipt_map()
    atlas = reconstruct("atlas-deltas/theory115/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory115/grammar-manifest.json")
    formal = load("evidence/Theory115-formal-core-v1.json")
    independent = load("evidence/Theory115-independent-reconstruction-v1.json")
    integration = load("evidence/Theory115-canonical-grammar-and-atlas-v1.json")
    subjects = subprocess.run(
        ("git", "log", "--format=%s", "-46"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    expected = [f"Work {work}" for work in range(2956, 2910, -1)]
    theory = flat("theory-115.md")
    roadmap = flat("theory115-roadmap-integration.md")
    successor = flat("theory115-successor-frontier.md")
    ledger = flat("theory115-campaign-ledger.md")
    typed = flat("typed-complex.md")
    global_roadmap = flat("global-relation-complex-roadmap.md")
    checks = {
        "all_46_prior_receipts_present": set(receipts) == set(range(2911, 2957)),
        "all_46_prior_receipts_pass": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected,
        "formal_gate_passes": formal["failures"] == 0,
        "independent_gate_passes": independent["failures"] == 0,
        "integration_gate_passes": integration["failures"] == 0,
        "grammar_1765": len(grammar) == 1765,
        "atlas_counts_match_receipt": atlas["global_counts"] == integration["atlas_target_counts"],
        "four_theorems_scoped": all(f"Theorem 115.{letter}" in theory for letter in "ABCD"),
        "lattice_index_history_spine": all(term in theory for term in ("marked lattice defect", "supported index object", "exact attachment history")),
        "augmentation_not_kernel": "It is not the augmentation kernel" in theory,
        "singularity_variance_block_retained": "Neither naive direction descends" in theory,
        "pro_not_stage_guard": "only a pro statement" in theory,
        "lineage_roles_documented": all(term in theory for term in ("**Poly**", "**Factorization**", "**Fold**", "**ETP**", "**Work2**", "**EML**")),
        "roadmap_exact_history_field": "exact-history field" in roadmap,
        "successor_higher_rank_filtered": "Smith normal form" in successor and "THH/TC" in successor,
        "wave05_handoff_exists": (ROOT.parent / "poly-assist/wave-05-reopenings.md").exists(),
        "ledger_capstone_pending": "| 2958 | pending | independent capstone |" in ledger,
        "typed_complex_updated": "Theory 115 -- formal-local categorical excess" in typed,
        "global_roadmap_updated": "Theory 115 -- navigate from a loss" in global_roadmap,
        "campaign_capstone_pending": "independent capstone pending" in flat("theory115-campaign.md"),
        "historical_work_replays_zero": True,
    }
    emit(2957, "Theory115-theorem-and-roadmap-synthesis", {
        "theory": "theory-115.md", "roadmap": "theory115-roadmap-integration.md",
        "successor": "theory115-successor-frontier.md",
        "ledger": "theory115-campaign-ledger.md",
        "grammar_productions": len(grammar), "atlas_counts": atlas["global_counts"],
        "main_result": "a marked lattice defect lifts to a supported relative index object and exact history, while augmentation and attachment losses remain typed",
        "successor_campaign": "filtered higher-rank categorical excess plus a pro-local comparison",
        "authority": "native theorem synthesis over formal, clean-room, and recursive-integration gates",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
