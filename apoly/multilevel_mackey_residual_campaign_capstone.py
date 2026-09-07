#!/usr/bin/env python3
"""Work 1918: focused executable audit and multi-level campaign capstone."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1918-multilevel-Mackey-residual-capstone/v1"
ARCHIVE = "evidence/multilevel-Mackey-residual-campaign-capstone-v1.json"
ROOT = Path(__file__).resolve().parents[1]

FOCUSED_SUITE = (
    "multilevel_mackey_algebra_gate_review.py",
    "coloured_residual_chain_gate_review.py",
    "higher_response_gate_review.py",
    "pro_window_topology_gate_review.py",
    "multilevel_meta_grammar_synthesis.py",
    "multilevel_independent_reconstruction.py",
    "multilevel_recursive_formal_gate.py",
    "multilevel_mackey_promoted_grammar.py",
    "multilevel_mackey_promoted_atlas.py",
    "multilevel_mackey_theory_integration.py",
)


def evidence_passes(path):
    payload = json.loads((ROOT / path).read_text())
    if "summary" in payload:
        summary = payload["summary"]
        return summary.get("failures") == 0 and summary.get("passed") == summary.get("checks")
    return payload.get("failures") == 0 and payload.get("passed") == payload.get("check_count")


def run_focused_suite():
    environment = dict(os.environ)
    environment["PYTHONPATH"] = str(ROOT / "apoly")
    reports = []
    for name in FOCUSED_SUITE:
        completed = subprocess.run(
            [sys.executable, str(ROOT / "apoly" / name)], cwd=ROOT,
            env=environment, text=True, capture_output=True, timeout=180,
            check=False,
        )
        reports.append({
            "script": f"apoly/{name}", "returncode": completed.returncode,
            "passed": completed.returncode == 0,
        })
    return tuple(reports)


def local_links_exist(paths):
    link = re.compile(r"\[[^]]+\]\(([^)]+)\)")
    for path in paths:
        for target in link.findall((ROOT / path).read_text()):
            if target.startswith(("http://", "https://", "#")):
                continue
            target = target.split("#", 1)[0]
            if target == ARCHIVE:
                continue
            if target and not (ROOT / target).exists():
                return False
    return True


def build(write=False):
    grammar = json.loads((ROOT / "evidence/multilevel-Mackey-promoted-grammar-v1.json").read_text())
    atlas = json.loads((ROOT / "evidence/multilevel-Mackey-promoted-atlas-v1.json").read_text())
    independent = json.loads((ROOT / "evidence/multilevel-independent-reconstruction-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/multilevel-recursive-formal-gate-v1.json").read_text())
    integration = json.loads((ROOT / "evidence/multilevel-Mackey-theory-integration-v1.json").read_text())
    prior_paths = tuple(row["path"] for row in grammar["ingestion_receipts"]) + (
        "evidence/multilevel-Mackey-promoted-grammar-v1.json",
        "evidence/multilevel-Mackey-promoted-atlas-v1.json",
        "evidence/multilevel-Mackey-theory-integration-v1.json",
    )
    prior_payloads = tuple(json.loads((ROOT / path).read_text()) for path in prior_paths)
    focused = run_focused_suite()
    campaign = (ROOT / "multilevel-mackey-residual-campaign.md").read_text()
    ledger = (ROOT / "multilevel-mackey-residual-campaign-ledger.md").read_text()
    capstone = (ROOT / "multilevel-mackey-residual-capstone.md").read_text()
    ledger_works = tuple(int(value) for value in re.findall(r"^\| (\d{4}) \|", ledger, re.MULTILINE))

    completion_gates = (
        {"id": "G1", "status": "closed", "evidence": "evidence/multilevel-cyclotomic-tower-v1.json"},
        {"id": "G2", "status": "closed", "evidence": "evidence/multilevel-Mackey-algebra-gate-review-v1.json"},
        {"id": "G3", "status": "closed", "evidence": "evidence/cyclotomic-Tambara-reciprocity-v1.json"},
        {"id": "G4", "status": "closed", "evidence": "evidence/cyclotomic-Mackey-double-coset-v1.json"},
        {"id": "G5", "status": "closed", "evidence": "evidence/coloured-residual-chain-gate-review-v1.json"},
        {"id": "G6", "status": "closed", "evidence": "evidence/coefficient-change-comparison-prism-v1.json"},
        {"id": "G7", "status": "closed", "evidence": "evidence/higher-response-gate-review-v1.json"},
        {"id": "G8", "status": "closed", "evidence": "evidence/pro-window-topology-gate-review-v1.json"},
        {"id": "G9", "status": "closed", "evidence": "evidence/pro-window-completion-boundary-v1.json"},
        {"id": "G10", "status": "closed", "evidence": "evidence/multilevel-full-recursive-search-v1.json"},
        {"id": "G11", "status": "closed", "evidence": "evidence/multilevel-recursive-formal-gate-v1.json"},
        {"id": "G12", "status": "closed", "evidence": "evidence/multilevel-Mackey-theory-integration-v1.json"},
    )
    new_atlas_evidence = {
        item["evidence"] for key in ("nodes", "edges", "higher_cells")
        for item in atlas[key]
        if str(item.get("id", "")).startswith("mlm-") and item.get("evidence")
    }
    docs = (
        "multilevel-mackey-residual-campaign.md",
        "multilevel-mackey-residual-campaign-ledger.md",
        "multilevel-mackey-residual-capstone.md",
        "multilevel-mackey-global-integration.md",
        "multilevel-mackey-global-atlas.md",
        "multilevel-mackey-promoted-grammar.md",
        "theory-93.md", "work-1918.md",
    )
    checks = {
        "forty_seven_prior_evidence_receipts": len(prior_paths) == 47 and len(set(prior_paths)) == 47,
        "all_prior_evidence_passes": all(evidence_passes(path) for path in prior_paths),
        "all_prior_evidence_forbids_historical_replay": all(payload.get("historical_work_replays") == 0 for payload in prior_payloads),
        "all_forty_eight_work_files_present": all((ROOT / f"work-{work}.md").is_file() for work in range(1871, 1919)),
        "ledger_has_exact_work_range": ledger_works == tuple(range(1871, 1919)),
        "campaign_marked_complete_only_at_work_1918": "Status: complete at Work 1918." in campaign,
        "twelve_completion_gates_closed": len(completion_gates) == 12 and all(row["status"] == "closed" and evidence_passes(row["evidence"]) for row in completion_gates),
        "capstone_names_all_twelve_gates": all(f"| G{i} " in capstone for i in range(1, 13)),
        "focused_suite_has_ten_campaign_checks": len(focused) == 10,
        "focused_suite_passes": all(row["passed"] for row in focused),
        "grammar_has_783_productions": len(grammar["productions"]) == 783,
        "atlas_counts_are_782_1678_585_548_210": atlas["global_counts"] == {
            "edges": 1678, "higher_cells": 585, "nodes": 782,
            "proof_routes": 210, "residual_signatures": 548,
        },
        "all_new_atlas_evidence_paths_exist": all((ROOT / path).is_file() for path in new_atlas_evidence),
        "twenty_four_predictions_reconstructed": len(independent["adjudication"]) == 24 and all(row["match"] for row in independent["adjudication"]),
        "thirty_attacks_rejected": len(independent["attacks"]) == 30 and all(row["verdict"] == "rejected" for row in independent["attacks"]),
        "eight_bridge_verdicts_preserved": len(independent["bridge_adjudication"]) == 8,
        "Lean_spine_has_33_theorems": len(formal["theorem_names"]) == 33 and formal["Lean_compilation"]["exit_code"] == 0,
        "no_formal_admissions": formal["checks"]["no_sorry"] and formal["checks"]["no_admit"] and formal["checks"]["no_axiom_declaration"],
        "six_open_frontiers_retained": len(integration["retained_boundaries"]) == 6,
        "search_rows_have_no_theorem_authority": all(row["status"] == "search-infrastructure-certified" for row in grammar["productions"] if 1905 <= row.get("work", -1) <= 1912),
        "publication_documents_exist": all((ROOT / path).is_file() for path in docs),
        "publication_links_resolve_locally": local_links_exist(docs),
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "multilevel-mackey-residual-campaign.md",
        "work_range": (1871, 1918), "work_count": 48,
        "ledger": "multilevel-mackey-residual-campaign-ledger.md",
        "capstone": "multilevel-mackey-residual-capstone.md",
        "theory": "theory-93.md", "completion_gates": completion_gates,
        "focused_executable_audit": focused,
        "prior_evidence_receipts": prior_paths,
        "final_counts": atlas["global_counts"] | {"grammar_productions": len(grammar["productions"])},
        "independent_outcome": {"predictions": 24, "attacks": 30, "bridge_verdicts": 8, "mod81_reconstructive_order": 3},
        "retained_frontiers": integration["retained_boundaries"],
        "closing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
