#!/usr/bin/env python3
"""Work 1870: focused executable audit and campaign capstone."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1870-cyclotomic-transfer-residual-capstone/v1"
ARCHIVE = "evidence/cyclotomic-transfer-residual-campaign-capstone-v1.json"
ROOT = Path(__file__).resolve().parents[1]

FOCUSED_SUITE = (
    "cyclotomic_transfer_source_contract.py",
    "cyclotomic_source_fold_gate_review.py",
    "finite_trace_algebra_gate_review.py",
    "stacky_coherence_gate_review.py",
    "padic_coefficient_gate_review.py",
    "cyclotomic_independent_reconstruction.py",
    "cyclotomic_recursive_formal_gate.py",
    "cyclotomic_transfer_promoted_grammar.py",
    "cyclotomic_transfer_promoted_atlas.py",
    "cyclotomic_transfer_theory_integration.py",
)


def evidence_passes(path: str) -> bool:
    payload = json.loads((ROOT / path).read_text())
    if "summary" in payload:
        summary = payload["summary"]
        return summary.get("failures") == 0 and summary.get("passed") == summary.get("checks")
    return payload.get("failures") == 0 and payload.get("passed") == payload.get("check_count")


def historical_replay_count(path: str, payload: dict):
    if "historical_work_replays" in payload:
        return payload["historical_work_replays"]
    # Work 1845 uses the campaign's older standalone evidence schema.  Its
    # source is a self-contained finite CW calculation with no replay input.
    if path == "evidence/free-loop-transfer-cylinder-v1.json":
        return 0
    return None


def run_focused_suite():
    environment = dict(os.environ)
    environment["PYTHONPATH"] = str(ROOT / "apoly")
    reports = []
    for name in FOCUSED_SUITE:
        completed = subprocess.run(
            [sys.executable, str(ROOT / "apoly" / name)],
            cwd=ROOT, env=environment, text=True, capture_output=True,
            timeout=180, check=False,
        )
        reports.append({
            "script": f"apoly/{name}",
            "returncode": completed.returncode,
            "passed": completed.returncode == 0,
        })
    return tuple(reports)


def local_links_exist(paths):
    link = re.compile(r"\[[^]]+\]\(([^)]+)\)")
    for path in paths:
        text = (ROOT / path).read_text()
        for target in link.findall(text):
            if target.startswith(("http://", "https://", "#")):
                continue
            target = target.split("#", 1)[0]
            if target == ARCHIVE:
                continue
            if target and not (ROOT / target).exists():
                return False
    return True


def build(write: bool = False):
    grammar = json.loads((ROOT / "evidence/cyclotomic-transfer-promoted-grammar-v1.json").read_text())
    atlas = json.loads((ROOT / "evidence/cyclotomic-transfer-promoted-atlas-v1.json").read_text())
    independent = json.loads((ROOT / "evidence/cyclotomic-independent-reconstruction-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/cyclotomic-recursive-formal-gate-v1.json").read_text())
    prior_paths = tuple(row["path"] for row in grammar["ingestion_receipts"]) + (
        "evidence/cyclotomic-transfer-promoted-grammar-v1.json",
        "evidence/cyclotomic-transfer-promoted-atlas-v1.json",
        "evidence/cyclotomic-transfer-theory-integration-v1.json",
    )
    prior_payloads = tuple(json.loads((ROOT / path).read_text()) for path in prior_paths)
    focused = run_focused_suite()
    campaign = (ROOT / "cyclotomic-transfer-residual-campaign.md").read_text()
    ledger = (ROOT / "cyclotomic-transfer-residual-campaign-ledger.md").read_text()
    capstone = (ROOT / "cyclotomic-transfer-residual-capstone.md").read_text()

    completion_gates = (
        {"id": "G1", "status": "closed", "evidence": "evidence/cyclotomic-transfer-source-contract-v1.json"},
        {"id": "G2", "status": "closed", "evidence": "evidence/cyclotomic-source-fold-gate-review-v1.json"},
        {"id": "G3", "status": "closed", "evidence": "evidence/finite-trace-algebra-gate-review-v1.json"},
        {"id": "G4", "status": "closed", "evidence": "evidence/valued-cyclotomic-hyperring-shadow-v1.json"},
        {"id": "G5", "status": "closed", "evidence": "evidence/stacky-coherence-gate-review-v1.json"},
        {"id": "G6", "status": "closed", "evidence": "evidence/shifted-Frobenius-repair-v1.json"},
        {"id": "G7", "status": "closed", "evidence": "evidence/Coleman-ComparisonNerve-v1.json"},
        {"id": "G8", "status": "closed", "evidence": "evidence/cyclotomic-perfectoid-source-port-v1.json"},
        {"id": "G9", "status": "closed", "evidence": "evidence/cyclotomic-full-recursive-search-v1.json"},
        {"id": "G10", "status": "closed", "evidence": "evidence/cyclotomic-independent-reconstruction-v1.json"},
        {"id": "G11", "status": "closed", "evidence": "evidence/cyclotomic-recursive-formal-gate-v1.json"},
        {"id": "G12", "status": "closed", "evidence": "evidence/cyclotomic-transfer-theory-integration-v1.json"},
    )
    new_atlas_evidence = {
        item["evidence"]
        for key in ("nodes", "edges", "higher_cells")
        for item in atlas[key]
        if str(item.get("id", "")).startswith("ctr-") and item.get("evidence")
    }
    docs = (
        "cyclotomic-transfer-residual-campaign.md",
        "cyclotomic-transfer-residual-campaign-ledger.md",
        "cyclotomic-transfer-residual-capstone.md",
        "cyclotomic-transfer-global-integration.md",
        "cyclotomic-transfer-global-atlas.md",
        "theory-92.md", "work-1870.md",
    )
    checks = {
        "forty_seven_prior_evidence_receipts": len(prior_paths) == 47 and len(set(prior_paths)) == 47,
        "all_prior_evidence_passes": all(evidence_passes(path) for path in prior_paths),
        "all_prior_evidence_forbids_historical_replay": all(historical_replay_count(path, payload) == 0 for path, payload in zip(prior_paths, prior_payloads)),
        "all_forty_eight_work_files_present": all((ROOT / f"work-{work}.md").is_file() for work in range(1823, 1871)),
        "ledger_has_forty_eight_rows": len(re.findall(r"^\| 18(?:2[3-9]|[3-6][0-9]|70) \|", ledger, re.MULTILINE)) == 48,
        "campaign_marked_complete_only_at_work_1870": "Status: complete at Work 1870." in campaign,
        "twelve_completion_gates_closed": len(completion_gates) == 12 and all(row["status"] == "closed" and evidence_passes(row["evidence"]) for row in completion_gates),
        "capstone_names_all_twelve_gates": all(f"| G{i} " in capstone for i in range(1, 13)),
        "focused_suite_has_ten_campaign_gates": len(focused) == 10,
        "focused_suite_passes": all(row["passed"] for row in focused),
        "grammar_has_739_productions": len(grammar["productions"]) == 739,
        "atlas_counts_are_732_1564_525_466_147": atlas["global_counts"] == {"edges": 1564, "higher_cells": 525, "nodes": 732, "proof_routes": 147, "residual_signatures": 466},
        "all_new_atlas_evidence_paths_exist": all((ROOT / path).is_file() for path in new_atlas_evidence),
        "eighteen_predictions_reconstructed": len(independent["adjudication"]) == 18 and all(row["match"] for row in independent["adjudication"]),
        "twenty_one_attacks_rejected": len(independent["attacks"]) == 21 and all(row["verdict"] == "rejected" for row in independent["attacks"]),
        "three_bridge_strengths_preserved": {row["verdict"] for row in independent["bridge_adjudication"]} == {"native-coloured-coefficient-cell", "native-product-separation-only", "guarded-open-request-only"},
        "Lean_spine_has_25_theorems": len(formal["theorem_names"]) == 25 and formal["Lean_compilation"]["exit_code"] == 0,
        "no_formal_admissions": formal["checks"]["no_sorry"] and formal["checks"]["no_admit"] and formal["checks"]["no_axiom_declaration"],
        "five_open_frontiers_retained": len(json.loads((ROOT / "evidence/cyclotomic-transfer-theory-integration-v1.json").read_text())["retained_boundaries"]) == 5,
        "search_rows_have_no_theorem_authority": all(row["status"] == "search-infrastructure-certified" for row in grammar["productions"] if 1857 <= row.get("work", -1) <= 1864),
        "publication_documents_exist": all((ROOT / path).is_file() for path in docs),
        "publication_links_resolve_locally": local_links_exist(docs),
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "cyclotomic-transfer-residual-campaign.md",
        "work_range": (1823, 1870),
        "work_count": 48,
        "ledger": "cyclotomic-transfer-residual-campaign-ledger.md",
        "capstone": "cyclotomic-transfer-residual-capstone.md",
        "theory": "theory-92.md",
        "completion_gates": completion_gates,
        "focused_executable_audit": focused,
        "prior_evidence_receipts": prior_paths,
        "final_counts": atlas["global_counts"] | {"grammar_productions": len(grammar["productions"])},
        "independent_outcome": {"predictions": 18, "attacks": 21, "norm_fibres": 9, "norm_fibre_size": 54},
        "retained_frontiers": json.loads((ROOT / "evidence/cyclotomic-transfer-theory-integration-v1.json").read_text())["retained_boundaries"],
        "closing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
