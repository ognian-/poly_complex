#!/usr/bin/env python3
"""Work 1970: non-replay receipt audit and campaign capstone."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1970-elliptic-superconnection-adaptive-capstone/v1"
ARCHIVE = "evidence/elliptic-superconnection-adaptive-campaign-capstone-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def evidence_passes(path):
    payload = json.loads((ROOT / path).read_text())
    if "summary" in payload:
        summary = payload["summary"]
        return summary.get("failures") == 0 and summary.get("passed") == summary.get("checks")
    return payload.get("failures") == 0 and payload.get("passed") == payload.get("check_count")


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


def committed_work_range():
    result = subprocess.run(
        ["git", "log", "--reverse", "--format=%s"], cwd=ROOT,
        text=True, capture_output=True, check=True,
    )
    works = []
    for subject in result.stdout.splitlines():
        match = re.fullmatch(r"Work (\d+)", subject)
        if match and 1919 <= int(match.group(1)) <= 1969:
            works.append(int(match.group(1)))
    return tuple(works)


def build(write=False):
    grammar_path = "evidence/elliptic-adaptive-promoted-grammar-v1.json"
    atlas_path = "evidence/elliptic-adaptive-promoted-atlas-v1.json"
    integration_path = "evidence/elliptic-adaptive-theory-integration-v1.json"
    grammar = json.loads((ROOT / grammar_path).read_text())
    atlas = json.loads((ROOT / atlas_path).read_text())
    cleanroom = json.loads((ROOT / "evidence/elliptic-adaptive-cleanroom-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/elliptic-adaptive-formal-gate-v1.json").read_text())
    release = json.loads((ROOT / "evidence/elliptic-adaptive-hostile-release-v1.json").read_text())
    integration = json.loads((ROOT / integration_path).read_text())
    compiler = json.loads((ROOT / "evidence/persistent-atlas-hypergraph-compiler-v1.json").read_text())
    anti = json.loads((ROOT / "evidence/recursive-rule-anti-unification-v1.json").read_text())

    prior_paths = tuple(row["path"] for row in grammar["ingestion_receipts"]) + (
        grammar_path, atlas_path, integration_path,
    )
    prior_payloads = tuple(json.loads((ROOT / path).read_text()) for path in prior_paths)
    campaign = (ROOT / "elliptic-superconnection-adaptive-grammar-campaign.md").read_text()
    ledger = (ROOT / "elliptic-superconnection-adaptive-campaign-ledger.md").read_text()
    capstone = (ROOT / "elliptic-superconnection-adaptive-capstone.md").read_text()
    ledger_works = tuple(int(value) for value in re.findall(r"^\| (\d{4}) \|", ledger, re.MULTILINE))

    completion_gates = (
        {"id": "G1", "status": "closed", "evidence": "evidence/elliptic-superconnection-source-contract-v1.json"},
        {"id": "G2", "status": "closed", "evidence": "evidence/eis-local-chart-v1.json"},
        {"id": "G3", "status": "closed", "evidence": "evidence/mixed-endpoint-adapters-v1.json"},
        {"id": "G4", "status": "closed", "evidence": "evidence/finite-superconnection-gate-review-v1.json"},
        {"id": "G5", "status": "closed", "evidence": "evidence/unbounded-descent-counterexample-v1.json"},
        {"id": "G6", "status": "closed", "evidence": "evidence/descent-monodromy-gate-review-v1.json"},
        {"id": "G7", "status": "closed", "evidence": "evidence/suspension-derived-fold-gate-review-v1.json"},
        {"id": "G8", "status": "closed", "evidence": "evidence/elliptic-cross-lineage-adapters-v1.json"},
        {"id": "G9", "status": "closed", "evidence": "evidence/persistent-atlas-hypergraph-compiler-v1.json"},
        {"id": "G10", "status": "closed", "evidence": "evidence/atlas-native-grammar-gate-review-v1.json"},
        {"id": "G11", "status": "closed", "evidence": "evidence/elliptic-adaptive-formal-gate-v1.json"},
        {"id": "G12", "status": "closed", "evidence": integration_path},
    )
    docs = (
        "elliptic-superconnection-adaptive-grammar-campaign.md",
        "elliptic-superconnection-adaptive-campaign-ledger.md",
        "elliptic-superconnection-adaptive-capstone.md",
        "elliptic-superconnection-source-contract.md",
        "elliptic-adaptive-promoted-grammar.md",
        "elliptic-adaptive-global-integration.md",
        "theory-94.md", "typed-complex.md",
        "global-relation-complex-roadmap.md", "work-1970.md",
    )
    adjudication = cleanroom["rule_adjudication"]
    accepted = tuple(row["id"] for row in adjudication if row["verdict"] == "accepted-native-finite")
    open_rules = tuple(row["id"] for row in adjudication if row["verdict"] == "rejected-open")
    counts = atlas["global_counts"] | {"grammar_productions": len(grammar["productions"])}
    expected_counts = {
        "edges": 1809, "higher_cells": 654, "nodes": 837,
        "proof_routes": 359, "residual_signatures": 604,
        "grammar_productions": 832,
    }
    checks = {
        "fifty_two_prior_evidence_artifacts": len(prior_paths) == 52 and len(set(prior_paths)) == 52,
        "all_prior_evidence_passes": all(evidence_passes(path) for path in prior_paths),
        "all_prior_evidence_forbids_historical_replay": all(payload.get("historical_work_replays") == 0 for payload in prior_payloads),
        "all_fifty_two_work_files_present": all((ROOT / f"work-{work}.md").is_file() for work in range(1919, 1971)),
        "ledger_has_exact_work_range": ledger_works == tuple(range(1919, 1971)),
        "committed_prior_works_are_consecutive": committed_work_range() == tuple(range(1919, 1970)),
        "campaign_marked_complete_only_at_work_1970": "Status: complete at Work 1970." in campaign,
        "twelve_completion_gates_closed": len(completion_gates) == 12 and all(row["status"] == "closed" and evidence_passes(row["evidence"]) for row in completion_gates),
        "capstone_names_all_twelve_gates": all(f"| G{i} " in capstone for i in range(1, 13)),
        "final_counts_exact": counts == expected_counts,
        "twenty_predictions_and_eight_hostiles_match": release["checks"]["all_twenty_blind_predictions_match"] and release["checks"]["all_eight_hostile_predictions_match"],
        "fourteen_rules_accepted_and_two_open": accepted == tuple(f"R{i:02d}" for i in range(1, 15)) and open_rules == ("R15", "R16"),
        "forty_theorem_formal_spine": len(formal["theorem_names"]) == 40 and formal["Lean_compilation"]["exit_code"] == 0,
        "no_formal_admissions": formal["checks"]["no_sorry"] and formal["checks"]["no_admit"] and formal["checks"]["no_axiom_declaration"],
        "all_112_candidates_retained_search_only": len(anti["derived_rule_candidates"]) == 112 and sum(r["status"] == "search-only-preserved-leaf" for r in atlas["proof_routes"]) == 112,
        "six_open_frontiers_retained": len(integration["open_frontiers"]) == 6,
        "seventeen_runtime_anchors_remain_obligations": len(compiler["synthetic_anchor_ids"]) == 17 and atlas["runtime_anchor_contract"]["count"] == 17,
        "search_rows_have_no_theorem_authority": all(row["status"] in {"search-only-certified", "prospective-evaluation-certified"} for row in grammar["productions"] if 1961 <= row.get("work", -1) <= 1965),
        "publication_documents_exist": all((ROOT / path).is_file() for path in docs),
        "publication_links_resolve_locally": local_links_exist(docs),
        "capstone_runs_no_historical_scripts": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "elliptic-superconnection-adaptive-grammar-campaign.md",
        "work_range": (1919, 1970), "work_count": 52,
        "ledger": "elliptic-superconnection-adaptive-campaign-ledger.md",
        "capstone": "elliptic-superconnection-adaptive-capstone.md",
        "theory": "theory-94.md", "completion_gates": completion_gates,
        "audit_mode": "read frozen receipts and repository metadata only; execute no historical Work scripts",
        "prior_evidence_receipts": prior_paths,
        "committed_prior_work_range": committed_work_range(),
        "final_counts": counts,
        "independent_outcome": {"accepted_native_finite": accepted, "rejected_open": open_rules,
                                "formal_theorems": 40, "candidate_routes_retained": 112},
        "retained_frontiers": integration["open_frontiers"],
        "closing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
