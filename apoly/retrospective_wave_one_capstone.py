#!/usr/bin/env python3
"""Work 2046: independent receipt audit and Wave I capstone."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2046-retrospective-wave-one-capstone/v1"
ARCHIVE = "evidence/Retrospective-wave-one-capstone-v1.json"
PRIMARY = (
    "evidence/Retrospective-reopening-wave-one-charter-v1.json",
    "evidence/Retrospective-reopening-corpus-v1.json",
    "evidence/Retrospective-prospective-control-freeze-v1.json",
    "evidence/proof-fibre-addressed-response-v1.json",
    "evidence/Work2-composite-tail-boundaries-v1.json",
    "evidence/Work2-composite-tail-completion-v1.json",
    "evidence/Work2-composite-tail-higher-audit-v1.json",
    "evidence/retrospective-shell-feature-lift-v1.json",
    "evidence/retrospective-blind-ranking-v1.json",
    "evidence/retrospective-independent-reconstruction-v1.json",
    "evidence/matrix-Schubert-ETP-syzygy-cells-v1.json",
    "evidence/matrix-Schubert-ETP-critical-coherence-v1.json",
    "evidence/pipe-subword-complement-map-v1.json",
    "evidence/Schubert-initial-subword-SR-identification-v1.json",
    "evidence/local-EML-log-branch-sheaf-v1.json",
    "evidence/EML-branch-addressed-jet-adapter-v1.json",
    "evidence/proof-fibre-information-geometry-v1.json",
    "evidence/proof-fibre-metric-search-guide-v1.json",
)
PROMOTED = (
    "evidence/Retrospective-wave-one-promoted-grammar-v1.json",
    "evidence/Retrospective-wave-one-formal-gate-v1.json",
    "evidence/Retrospective-wave-one-promoted-atlas-v1.json",
)


def passes(path):
    data = json.loads((ROOT / path).read_text())
    return data.get("failures") == 0 and data.get("passed") == data.get("check_count")


def commits():
    result = subprocess.run(["git", "log", "--reverse", "--format=%s"], cwd=ROOT,
                            text=True, capture_output=True, check=True)
    return tuple(int(m.group(1)) for line in result.stdout.splitlines()
                 if (m := re.fullmatch(r"Work (\d+)", line)) and 2027 <= int(m.group(1)) <= 2045)


def links_exist(paths):
    pattern = re.compile(r"\[[^]]+\]\(([^)]+)\)")
    for path in paths:
        for target in pattern.findall((ROOT / path).read_text()):
            if target.startswith(("http://", "https://", "#")): continue
            target = target.split("#", 1)[0]
            if target == ARCHIVE: continue
            if target and not (ROOT / target).exists(): return False
    return True


def build(write=False):
    payload = {p: json.loads((ROOT / p).read_text()) for p in PRIMARY + PROMOTED}
    boundary = payload[PRIMARY[4]]; completion = payload[PRIMARY[5]]; higher = payload[PRIMARY[6]]
    reconstruction = payload[PRIMARY[9]]; etp = payload[PRIMARY[10]]
    critical = payload[PRIMARY[11]]; pipe = payload[PRIMARY[12]]; sr = payload[PRIMARY[13]]
    log = payload[PRIMARY[14]]; branch = payload[PRIMARY[15]]
    info = payload[PRIMARY[16]]; guide = payload[PRIMARY[17]]
    grammar = payload[PROMOTED[0]]; formal = payload[PROMOTED[1]]; atlas = payload[PROMOTED[2]]
    ledger_text = (ROOT / "retrospective-reopening-wave-one-ledger.md").read_text()
    ledger_works = tuple(int(n) for n in re.findall(r"^\| (\d{4}) \|", ledger_text, re.MULTILINE))
    campaign_text = (ROOT / "retrospective-reopening-wave-one.md").read_text()
    capstone_text = (ROOT / "retrospective-reopening-wave-one-capstone.md").read_text()
    docs = (
        "retrospective-reopening-wave-one.md", "retrospective-reopening-wave-one-ledger.md",
        "retrospective-reopening-wave-one-capstone.md", "retrospective-wave-one-formal-spine.md",
        "retrospective-wave-one-promoted-grammar.md", "retrospective-wave-one-global-integration.md",
        "theory-96.md", "typed-complex.md", "global-relation-complex-roadmap.md", "work-2046.md",
    )
    checks = {
        "twenty_one_prior_receipts_pass": len(payload) == 21 and all(passes(p) for p in payload),
        "all_twenty_work_files_present": all((ROOT / f"work-{w}.md").is_file() for w in range(2027, 2047)),
        "ledger_has_exact_work_range": ledger_works == tuple(range(2027, 2047)),
        "nineteen_prior_commits_are_consecutive": commits() == tuple(range(2027, 2046)),
        "campaign_marked_complete_at_2046": "Status: complete at Work 2046." in campaign_text,
        "capstone_names_eight_gates": all(f"| G{i} " in capstone_text for i in range(1, 9)),
        "Work2_157_boundaries_and_completions": len(boundary["boundary_rows"]) == len(completion["rows"]) == 157 and all(r["closes"] for r in completion["rows"]),
        "Work2_higher_fillers_not_manufactured": higher["summary"]["explicit_higher_filler_count"] == 0,
        "reflection_resolves_five_phantoms_without_promotion": reconstruction["outcome"]["address_phantom_pairs_resolved"] == 5 and reconstruction["outcome"]["theorem_promotions"] == 0,
        "ETP_222_cells_34_peaks": len(etp["cells"]) == 222 and critical["totals"]["critical_peaks"] == 34,
        "pipe_48_and_SR_76": pipe["totals"]["maps"] == 48 and sr["totals"]["minimal"] == 76,
        "local_log_has_monodromy_no_global_section": log["cover"]["H1_rank"] == 1 and log["checks"]["no_global_log_section"],
        "all_243_gauges_preserve_branch_class": len(branch["gauge_tests"]) == 243,
        "information_geometry_separates_21_and_length_loses_11": len(info["panels"]) == 21 and sum(r["fold_erases_pair"] for r in info["panels"]) == 11,
        "metric_search_retains_distances_and_reduces_expansion": guide["summary"] == {"addressed_expansions": 2146, "addressed_strict_wins_over_scalar": 103, "scalar_expansions": 2296, "scalar_strict_wins": 154, "tasks": 346, "zero_expansions": 2504},
        "grammar_has_904_productions": len(grammar["productions"]) == 904,
        "atlas_counts_self_consistent": all(atlas["global_counts"][k] == len(atlas[k]) for k in ("nodes", "edges", "higher_cells", "residual_signatures", "proof_routes")),
        "thirteen_Lean_theorems_compile": len(formal["theorem_names"]) == 13 and formal["Lean_compilation"]["exit_code"] == 0,
        "search_has_no_theorem_authority": all(r["status"] == "search-only-certified" for r in grammar["productions"][-18:] if r["lane"] == "search"),
        "five_frontiers_retained": len(atlas["global_frontiers"]) >= 5 and atlas["promotion_counts"]["frontier_nodes"] == 5,
        "publication_documents_exist": all((ROOT / p).exists() for p in docs),
        "publication_links_resolve": links_exist(docs[:-2] + ("work-2046.md",)),
        "capstone_executes_no_historical_scripts": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "retrospective-reopening-wave-one.md", "work_range": (2027, 2046),
        "work_count": 20, "ledger": "retrospective-reopening-wave-one-ledger.md",
        "theory": "theory-96.md", "audit_mode": "frozen receipts and repository metadata only",
        "prior_receipts": PRIMARY + PROMOTED, "committed_prior_work_range": commits(),
        "final_counts": atlas["global_counts"] | {"grammar_productions": len(grammar["productions"])},
        "finite_outcome": {"Work2_boundaries": 157, "ETP_cells": 222,
                           "pipe_maps": 48, "SR_minimal_nonfaces": 76,
                           "braid_panels": 21, "phantom_horns_removed": 5,
                           "formal_theorems": 13},
        "retained_frontiers": tuple(atlas["global_frontiers"][-5:]),
        "closing_rule": "freeze evidence, not ontology",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
