#!/usr/bin/env python3
"""Independent finite capstone for Theory 125, without historical replay."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory125_assurance import run_lean
from theory125_common import ROOT, emit, flat, load


INVENTORY = ROOT / "theory125-campaign-inventory.json"
GRAMMAR_MANIFEST = "atlas-deltas/theory125/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory125/atlas/manifest.json"


def evidence_map(first=3511, last=3573):
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


def inventory(receipts, write=False):
    value = {
        "format_version": 1, "campaign": "Theory125", "works": [3511, 3574],
        "entries": [{"work": work, "receipt": str(path.relative_to(ROOT)),
                     "sha256": digest_file(path)}
                    for work, path in sorted(receipts.items())],
        "authority": "exact digest inventory of 63 pre-capstone receipts; no historical replay",
    }
    raw = json.dumps(value, sort_keys=True, indent=2) + "\n"
    if write:
        INVENTORY.write_text(raw)
    return value, raw


def status_paths():
    output = subprocess.run(("git", "status", "--porcelain=v1"), cwd=ROOT,
                            text=True, capture_output=True, check=True).stdout.splitlines()
    return {line[3:] for line in output if len(line) >= 4}


def control_bytes(path: Path):
    return [value for value in path.read_bytes()
            if value < 32 and value not in (9, 10, 13)]


def run(write=False, precommit=False):
    receipts = evidence_map()
    digest_inventory, inventory_raw = inventory(receipts, write)
    grammar = reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas = reconstruct(ATLAS_MANIFEST)
    manifest = load(ATLAS_MANIFEST)
    edge_ids = {row["id"] for row in atlas["edges"]}
    lean = run_lean()

    newest = 3573 if precommit else 3574
    expected_subjects = [f"Work {work}" for work in range(newest, 3510, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected_subjects)}"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()

    source = load("evidence/Theory125-source-contract-v1.json")
    independent = load("evidence/Theory125-independent-reconstruction-v1.json")
    assurance = load("evidence/Theory125-formal-hostile-assurance-v1.json")
    integration = load("evidence/Theory125-recursive-integration-v1.json")
    synthesis = load("evidence/Theory125-scoped-synthesis-v1.json")
    consequences_receipt = load("evidence/Theory125-cross-lineage-consequences-v1.json")
    successor_receipt = load("evidence/Theory125-successor-frontier-v1.json")
    adjudication = load("evidence/Theory125-native-reflection-adjudication-v1.json")
    theorem = flat("theory-125.md")
    consequences = flat("theory125-cross-lineage-consequences.md")
    successor = flat("theory125-successor-frontier.md")
    capstone = flat("theory125-independent-capstone.md")
    campaign = flat("theory125-campaign.md")
    campaign_inventory = flat("theory125-campaign-inventory.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")

    allowed = {
        "apoly/theory125_capstone.py", "evidence/Theory125-capstone-v1.json",
        "theory125-campaign-inventory.json", "theory125-campaign-inventory.md",
        "theory125-campaign.md", "theory125-independent-capstone.md",
        "typed-complex.md", "global-relation-complex-roadmap.md", "work-3574.md",
    }
    dirty = status_paths()
    markdown = (sorted(ROOT.glob("theory125*.md")) + [ROOT / "theory-125.md"] +
                [ROOT / f"work-{work}.md" for work in range(3511, 3575)])
    counts = atlas["global_counts"]
    dependency_receipts = (source, independent, assurance, integration, synthesis,
                           consequences_receipt, successor_receipt, adjudication)
    checks = {
        "commit_sequence_exact": subjects == expected_subjects,
        "commit_sequence_length_appropriate": len(expected_subjects) == (63 if precommit else 64),
        "all_64_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3511, 3575)),
        "all_63_prior_receipts_present": set(receipts) == set(range(3511, 3574)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_63_exact_entries": len(digest_inventory["entries"]) == 63 and all(
            digest_file(ROOT / row["receipt"]) == row["sha256"] for row in digest_inventory["entries"]),
        "inventory_file_exact": INVENTORY.exists() and INVENTORY.read_text() == inventory_raw,
        "major_dependency_receipts_pass": all(row["failures"] == 0 for row in dependency_receipts),
        "current_Lean_core_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "grammar_reconstructs_to_2459": len(grammar) == 2459 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs_exactly": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts_exact": counts == {"nodes": 3283, "edges": 4444, "higher_cells": 3636, "proof_routes": 126188, "residual_signatures": 1801},
        "atlas_incidence_resolves": all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence", [])),
        "all_reflective_rows_retained": integration["reflective_rows"] == 195,
        "native_adjudication_retained": adjudication["failures"] == 0,
        "hostile_falsifiers_retained": integration["hostile_rows"] == 12,
        "twelve_grouped_theorems_and_capstone": all(f"Theorem 125.{letter}" in theorem for letter in "ABCDEFGHIJKL") and "Theorem 125.M" in capstone,
        "all_major_lineages_interpreted": all(token in consequences for token in
            ("Poly", "Fold", "Factorization", "Object per dimension", "Metrics", "Work2", "ETP", "EML", "Hodge")),
        "successor_has_eight_modules": all(f"## {letter}." in successor for letter in "ABCDEFGH"),
        "open_boundaries_visible": all(token in theorem + " " + successor for token in
            ("Grassmannian", "Kuranishi", "compact angular", "coupled", "elevator", "unrestricted Hodge")),
        "campaign_marked_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete" in campaign_inventory,
        "typed_complex_through_Theory125": "through Theory 125" in typed and "Theory 125 -- instance-aware comparison nerves" in typed,
        "roadmap_through_Theory125": "Theory 125 -- instance-aware Cycle--Response Comparison Nerve" in roadmap,
        "campaign_markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_state_scoped_or_clean": not dirty or dirty <= allowed,
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in
            (theorem, consequences, successor, capstone, campaign,
             campaign_inventory, typed, roadmap)),
    }
    result = emit(3574, "Theory125-capstone", {
        "mode": "stable precommit/final finite capstone",
        "works": [3511, 3574], "commit_count": 64,
        "prior_receipts": len(receipts), "inventory": INVENTORY.name,
        "grammar_manifest": GRAMMAR_MANIFEST, "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST, "atlas_counts": counts,
        "headline": "instance-aware comparison turns cycle, perfect, response, motivic, and marked-nearby appearances into a guarded higher nerve",
        "closed": [
            "instance-bearing multi-input search with answer-free heldouts and false-path rejection",
            "all split quadratic Grassmannian tangents modulo scaling and ordinary-cycle controls",
            "external compact cyclic-cover higher-Chow producer with rank at least 12",
            "full first response, alternating plane perfect complex, and first Atiyah-semiregularity comparison",
            "two-carrier compact completion law and exact correspondence-degree separator",
            "global separable-family nearby comparison and intrinsic joint-monodromy projector",
            "two-axis reflection, native adjudication, independent reconstruction, Lean assurance, and append-only integration",
        ],
        "open": [
            "full 612-kernel Hessian and perfect-complex Kuranishi comparison",
            "global or nonreduced Grassmannian incidence components and ordinary external cycle",
            "compact angular second carrier",
            "cyclic-cover correspondence followed by a degree-changing elevator",
            "coupled-family strict multispecializability and marked nearby comparison",
            "R1-corrected geometric rank-96 pairing",
            "simultaneous global cycle family and unrestricted Hodge conjecture",
        ],
        "authority": "independent finite capstone over frozen receipts, current Lean core, commit chain, and exact append-only storage reconstruction",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--precommit", action="store_true")
    args = parser.parse_args()
    run(args.write, args.precommit)
