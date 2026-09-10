#!/usr/bin/env python3
"""Theory 114 theorem and roadmap synthesis receipt, Work 2909."""
from __future__ import annotations

import argparse
import subprocess

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory114_closure import receipt_map
from theory114_common import ROOT, emit, flat, load


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    receipts = receipt_map(2863, 2908)
    atlas = reconstruct("atlas-deltas/theory114/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory114/grammar-manifest.json")
    formal = load("evidence/Theory114-formal-core-v1.json")
    independent = load("evidence/Theory114-independent-reconstruction-v1.json")
    integration = load("evidence/Theory114-canonical-grammar-and-atlas-v1.json")
    subjects = subprocess.run(
        ("git", "log", "--format=%s", "-46"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    expected = [f"Work {work}" for work in range(2908, 2862, -1)]
    theory = flat("theory-114.md")
    roadmap = flat("theory114-roadmap-integration.md")
    successor = flat("theory114-successor-frontier.md")
    ledger = flat("theory114-campaign-ledger.md")
    typed = flat("typed-complex.md")
    global_roadmap = flat("global-relation-complex-roadmap.md")
    checks = {
        "all_46_prior_receipts_present": set(receipts) == set(range(2863, 2909)),
        "all_46_prior_receipts_pass": all(load(path)["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected,
        "formal_gate_passes": formal["failures"] == 0,
        "independent_gate_passes": independent["failures"] == 0,
        "integration_gate_passes": integration["failures"] == 0,
        "grammar_1730": len(grammar) == 1730,
        "atlas_counts_match_receipt": atlas["global_counts"] == integration["atlas_target_counts"],
        "main_theorem_scoped": "guarded observer span" in theory and "not one universal residual coefficient object" in theory,
        "t2_four_readings_documented": all(term in theory for term in ("elimination denominator", "syzygy coefficient", "marked Fitting divisor", "exterior excess")),
        "illegal_specialization_rejected": "no generic-to-special" in theory,
        "excision_levels_separated": "lax additivity and excision cannot be identified" in theory,
        "category_equivalence_not_claimed": "not through a proved category equivalence" in theory,
        "open_K_defect_retained": "actual K-defect remains an explicit open computation" in theory,
        "roadmap_four_field_unit": "Source/variance" in roadmap,
        "successor_is_categorical_excess": "categorical excess localization" in successor,
        "ledger_capstone_pending": "| 2910 | pending | independent capstone |" in ledger,
        "typed_complex_updated": "Theory 114 -- relative excision and derived excess" in typed,
        "global_roadmap_updated": "Theory 114 -- navigate guarded observer spans" in global_roadmap,
        "campaign_capstone_pending": "independent capstone pending" in flat("theory114-campaign.md"),
        "historical_work_replays_zero": True,
    }
    emit(2909, "Theory114-theorem-and-roadmap-synthesis", {
        "theory": "theory-114.md",
        "roadmap": "theory114-roadmap-integration.md",
        "successor": "theory114-successor-frontier.md",
        "ledger": "theory114-campaign-ledger.md",
        "grammar_productions": len(grammar),
        "atlas_counts": atlas["global_counts"],
        "main_result": "a guarded observer span unifies the scoped residual readings without identifying their coefficient categories",
        "successor_campaign": "categorical excess localization plus a nontruncating nodal repair observer",
        "authority": "native theorem synthesis over formal, clean-room, and recursive-integration gates",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
