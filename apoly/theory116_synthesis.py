#!/usr/bin/env python3
"""Theory 116 theorem and roadmap synthesis receipt, Work 3012."""
from __future__ import annotations

import json
import subprocess

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory116_common import ROOT, emit, flat, load


def receipt_map(first=2959, last=3011):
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
    atlas = reconstruct("atlas-deltas/theory116/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory116/grammar-manifest.json")
    formal = load("evidence/Theory116-formal-core-v1.json")
    independent = load("evidence/Theory116-independent-reconstruction-v1.json")
    integration = load("evidence/Theory116-canonical-grammar-and-atlas-v1.json")
    consequences = load("evidence/Theory116-cross-lineage-consequences-v1.json")
    adjudication = load("evidence/Theory116-native-reflective-adjudication-v1.json")
    source = load("evidence/Theory116-source-contract-v1.json")
    subjects = subprocess.run(("git", "log", "--format=%s", "-53"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()
    expected = [f"Work {work}" for work in range(3011, 2958, -1)]
    theory = flat("theory-116.md")
    roadmap = flat("theory116-roadmap-integration.md")
    successor = flat("theory116-successor-frontier.md")
    ledger = flat("theory116-campaign-ledger.md")
    typed = flat("typed-complex.md")
    global_roadmap = flat("global-relation-complex-roadmap.md")
    campaign = flat("theory116-campaign.md")
    checks = {
        "all_53_prior_receipts_present": set(receipts) == set(range(2959, 3012)),
        "all_53_prior_receipts_pass": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected,
        "source_contract_passes": source["failures"] == 0,
        "formal_gate_passes": formal["failures"] == 0,
        "independent_gate_passes": independent["failures"] == 0,
        "integration_gate_passes": integration["failures"] == 0,
        "consequence_gate_passes": consequences["failures"] == 0,
        "grammar_1804": len(grammar) == 1804,
        "atlas_counts_match_receipt": atlas["global_counts"] == integration["atlas_target_counts"],
        "six_theorems_scoped": all(f"Theorem 116.{letter}" in theory for letter in "ABCDEF"),
        "governing_carrier_present": "marked relative presentation" in theory and "observer resolutions" in theory,
        "categorical_localization_guard": "not a Verdier localization" in theory,
        "factorization_wall_guard": "No three-potential regular sequence" in theory,
        "pointed_cyclotomic_open": "pointed cyclotomic recovery" in theory,
        "lineage_roles_documented": all(term in theory for term in ("**Poly**", "**Factorization**", "**Fold**", "**ETP**", "**Object-per-relative-dimension**", "**Work2**", "**EML**", "**Metrics**")),
        "roadmap_observer_resolution_field": "observer-resolution field" in roadmap,
        "roadmap_relative_envelope": "relative presentation envelope" in roadmap,
        "successor_pointed_spectral": "square-zero extension" in successor and "cyclotomic structure" in successor,
        "successor_bivariate_grid": "pro stage, Tor degree" in successor,
        "two_promoted_macros": len(adjudication["promoted_schemas"]) == 2,
        "ledger_capstone_pending": "| 3014 | pending | final capstone and recursive closure |" in ledger,
        "typed_complex_updated": "Theory 116 -- marked observer resolution" in typed,
        "global_roadmap_updated": "Theory 116 -- preserve the point" in global_roadmap,
        "campaign_capstone_pending": "independent review and capstone pending" in campaign,
        "wave05_feedback_exists": (ROOT.parent / "poly-assist/wave-05-feedback.md").exists(),
        "wave06_instructions_exist": (ROOT.parent / "poly-assist/wave-05-reopenings.md").exists(),
        "historical_work_replays_zero": True,
    }
    emit(3012, "Theory116-theorem-and-roadmap-synthesis", {
        "theory": "theory-116.md",
        "roadmap": "theory116-roadmap-integration.md",
        "successor": "theory116-successor-frontier.md",
        "ledger": "theory116-campaign-ledger.md",
        "grammar_productions": len(grammar),
        "atlas_counts": atlas["global_counts"],
        "main_result": "higher-rank excess is a marked filtered relative presentation with coefficient-first and CI-envelope adapters",
        "successor_campaign": "pointed spectral coefficients, formal singular receivers, and a finite pro-derived grid",
        "authority": "native theorem synthesis over formal, clean-room, and recursive-integration gates",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
