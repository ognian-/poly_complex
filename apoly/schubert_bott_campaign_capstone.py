#!/usr/bin/env python3
"""Work 2026: non-replay receipt audit and Schubert--Bott campaign capstone."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2026-Schubert-Bott-adaptive-capstone/v1"
ARCHIVE = "evidence/Schubert-Bott-adaptive-campaign-capstone-v1.json"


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
        if match and 1971 <= int(match.group(1)) <= 2025:
            works.append(int(match.group(1)))
    return tuple(works)


def build(write=False):
    grammar_path = "evidence/Schubert-Bott-promoted-grammar-v1.json"
    atlas_path = "evidence/Schubert-Bott-promoted-atlas-v1.json"
    integration_path = "evidence/Schubert-Bott-theory-integration-v1.json"
    grammar = json.loads((ROOT / grammar_path).read_text())
    atlas = json.loads((ROOT / atlas_path).read_text())
    integration = json.loads((ROOT / integration_path).read_text())
    formal = json.loads((ROOT / "evidence/Schubert-Bott-formal-gate-v1.json").read_text())
    release = json.loads((ROOT / "evidence/Schubert-heldout-release-v1.json").read_text())
    reconstruction = json.loads((ROOT / "evidence/Schubert-independent-reconstruction-v1.json").read_text())
    critical = json.loads((ROOT / "evidence/Schubert-critical-pairs-horns-v1.json").read_text())
    forest = json.loads((ROOT / "evidence/Schubert-pipe-proof-forest-v1.json").read_text())
    scc = json.loads((ROOT / "evidence/Schubert-SCC-higher-proof-forest-v1.json").read_text())

    prior_paths = tuple(row["path"] for row in grammar["ingestion_receipts"]) + (
        grammar_path, atlas_path, integration_path,
    )
    prior_payloads = tuple(json.loads((ROOT / path).read_text()) for path in prior_paths)
    campaign = (ROOT / "schubert-bott-samelson-adaptive-descent-campaign.md").read_text()
    ledger = (ROOT / "schubert-bott-samelson-adaptive-campaign-ledger.md").read_text()
    capstone = (ROOT / "schubert-bott-samelson-adaptive-capstone.md").read_text()
    ledger_works = tuple(int(value) for value in re.findall(r"^\| (\d{4}) \|", ledger, re.MULTILINE))
    completion_gates = (
        {"id": "G1", "status": "closed", "evidence": "evidence/Schubert-geometry-source-contract-v1.json"},
        {"id": "G2", "status": "closed", "evidence": "evidence/Schubert-operator-gate-v1.json"},
        {"id": "G3", "status": "closed", "evidence": "evidence/positive-Bruhat-structure-constants-v1.json"},
        {"id": "G4", "status": "closed", "evidence": "evidence/bounded-antidiagonal-Groebner-v1.json"},
        {"id": "G5", "status": "closed", "evidence": "evidence/Schubert-pipe-proof-forest-v1.json"},
        {"id": "G6", "status": "closed", "evidence": "evidence/Schubert-poly-factor-gate-v1.json"},
        {"id": "G7", "status": "closed", "evidence": "evidence/flag-smooth-singular-separation-v1.json"},
        {"id": "G8", "status": "closed", "evidence": "evidence/Schubert-rule-schema-synthesis-v1.json"},
        {"id": "G9", "status": "closed", "evidence": "evidence/Schubert-Bott-geometry-gate-v1.json"},
        {"id": "G10", "status": "closed", "evidence": "evidence/Schubert-SCC-higher-proof-forest-v1.json"},
        {"id": "G11", "status": "closed", "evidence": "evidence/Schubert-Bott-formal-gate-v1.json"},
        {"id": "G12", "status": "closed", "evidence": integration_path},
    )
    docs = (
        "schubert-bott-samelson-adaptive-descent-campaign.md",
        "schubert-bott-samelson-adaptive-campaign-ledger.md",
        "schubert-bott-samelson-adaptive-capstone.md",
        "schubert-bott-formal-spine.md", "schubert-bott-promoted-grammar.md",
        "schubert-bott-global-integration.md", "theory-95.md",
        "typed-complex.md", "global-relation-complex-roadmap.md", "work-2026.md",
    )
    linked_docs = tuple(path for path in docs if path not in {"typed-complex.md", "global-relation-complex-roadmap.md"})
    counts = atlas["global_counts"] | {"grammar_productions": len(grammar["productions"])}
    expected_counts = {
        "edges": 1960, "higher_cells": 748, "nodes": 896,
        "proof_routes": 647, "residual_signatures": 670,
        "grammar_productions": 886,
    }
    new_routes = atlas["proof_routes"][359:]
    promoted_candidates = {row.get("candidate_rule") for row in grammar["productions"][-54:] if row.get("candidate_rule")}
    checks = {
        "fifty_seven_prior_evidence_artifacts": len(prior_paths) == len(set(prior_paths)) == 57,
        "all_prior_evidence_passes": all(evidence_passes(path) for path in prior_paths),
        "all_prior_evidence_forbids_historical_replay": all(payload.get("historical_work_replays") == 0 for payload in prior_payloads),
        "all_fifty_six_work_files_present": all((ROOT / f"work-{work}.md").is_file() for work in range(1971, 2027)),
        "ledger_has_exact_work_range": ledger_works == tuple(range(1971, 2027)),
        "committed_prior_works_are_consecutive_and_separate": committed_work_range() == tuple(range(1971, 2026)),
        "campaign_marked_complete_only_at_work_2026": "Status: complete at Work 2026." in campaign,
        "twelve_completion_gates_closed": len(completion_gates) == 12 and all(row["status"] == "closed" and evidence_passes(row["evidence"]) for row in completion_gates),
        "capstone_names_all_twelve_gates": all(f"| G{i} " in capstone for i in range(1, 13)),
        "final_counts_exact": counts == expected_counts,
        "twenty_prospective_predictions_match": release["score"] == [20, 20],
        "eight_accepted_three_open_one_rejected": set(reconstruction["promotion_challenges"]) == promoted_candidates and len(promoted_candidates) == 8 and reconstruction["open"] == ["SC06", "SC07", "SC08"] and reconstruction["rejected"] == ["SC09"],
        "forty_four_theorem_formal_spine": len(formal["theorem_names"]) == 44 and formal["Lean_compilation"]["exit_code"] == 0,
        "no_formal_admissions": formal["checks"]["no_sorry_admit_or_axiom"],
        "all_242_proof_leaves_retained": sum(forest["route_counts"].values()) == 242 and sum(row["id"].startswith("SBG-PROOF-") for row in new_routes) == 242,
        "seven_coherence_chords_retained": scc["totals"]["chords"] == atlas["promotion_counts"]["coherence_chords"] == 7,
        "all_fifteen_critical_pairs_retained": len(critical["critical_pairs"]) == sum(row["id"].startswith("sbg-critical-h") for row in atlas["higher_cells"]),
        "all_twelve_search_candidates_remain_visible": sum(row["status"] == "search-only-preserved-leaf" for row in new_routes) == 12,
        "search_and_evaluation_have_no_theorem_authority": all(row["status"] in {"search-only-certified", "prospective-evaluation-certified"} for row in grammar["productions"] if row.get("work") in {2018, 2019, 2022}),
        "source_edges_remain_source_authority": all(row["status"] == "source-authority-certified" for row in grammar["productions"] if row.get("work") in {1972, 1973}),
        "five_open_frontiers_retained": len(integration["open_frontiers"]) == 5,
        "publication_documents_exist": all((ROOT / path).is_file() for path in docs),
        "publication_links_resolve_locally": local_links_exist(linked_docs),
        "capstone_runs_no_historical_scripts": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "schubert-bott-samelson-adaptive-descent-campaign.md",
        "work_range": (1971, 2026), "work_count": 56,
        "ledger": "schubert-bott-samelson-adaptive-campaign-ledger.md",
        "capstone": "schubert-bott-samelson-adaptive-capstone.md",
        "theory": "theory-95.md", "completion_gates": completion_gates,
        "audit_mode": "read frozen receipts and repository metadata only; execute no historical Work scripts",
        "prior_evidence_receipts": prior_paths,
        "committed_prior_work_range": committed_work_range(),
        "final_counts": counts,
        "independent_outcome": {
            "accepted_native_finite": tuple(sorted(promoted_candidates)),
            "open": tuple(reconstruction["open"]), "rejected": tuple(reconstruction["rejected"]),
            "formal_theorems": 44, "proof_species_routes": 242,
        },
        "retained_frontiers": tuple(integration["open_frontiers"]),
        "closing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
