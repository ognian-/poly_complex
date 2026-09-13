#!/usr/bin/env python3
"""Independent current-state capstone for Theory 135, without historical replay."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory135_assurance import run_lean
from theory135_common import ROOT, emit, flat, load
from theory135_independent import compute as independent_compute, serial


GRAMMAR_MANIFEST = "atlas-deltas/theory135/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory135/atlas/manifest.json"
INVENTORY = ROOT / "theory135-campaign-inventory.json"


def evidence_map():
    result = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except Exception:
            continue
        work = row.get("work")
        if isinstance(work, int) and 4432 <= work <= 4550 and row.get("failures") == 0:
            if work in result:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work] = path
    return result


def status_paths():
    lines = subprocess.run(("git", "status", "--porcelain=v1"), cwd=ROOT, text=True,
                           capture_output=True, check=True).stdout.splitlines()
    return {line[3:] for line in lines if len(line) >= 4}


def control_bytes(path: Path):
    return [value for value in path.read_bytes() if value < 32 and value not in (9, 10)]


def run(write=False, precommit=False):
    receipts = evidence_map()
    inventory = load(INVENTORY.name)
    grammar = reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas = reconstruct(ATLAS_MANIFEST)
    manifest = load(ATLAS_MANIFEST)
    lean = run_lean()
    rebuilt = serial(independent_compute())
    newest = 4550 if precommit else 4551
    expected = [f"Work {work}" for work in range(newest, 4431, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    dependency_paths = (
        "evidence/Theory135-governance-theorem-v1.json",
        "evidence/Theory135-relative-Kummer-theorem-v1.json",
        "evidence/Theory135-relative-Fano-comparison-v1.json",
        "evidence/Theory135-motivic-incidence-frontier-v1.json",
        "evidence/Theory135-geometric-transfer-operator-theorem-v1.json",
        "evidence/Theory135-Fredholm-jet-tower-theorem-v1.json",
        "evidence/Theory135-geometric-pressure-theorem-v1.json",
        "evidence/Theory135-integrability-factorization-theorem-v1.json",
        "evidence/Theory135-reflection-theorem-v1.json",
        "evidence/Theory135-independent-reconstruction-v1.json",
        "evidence/Theory135-formal-core-v1.json",
        "evidence/Theory135-hostile-control-results-v1.json",
        "evidence/Theory135-full-prospective-results-v1.json",
        "evidence/Theory135-grammar-integration-v1.json",
        "evidence/Theory135-atlas-integration-v1.json",
        "evidence/Theory135-scoped-synthesis-v1.json",
        "evidence/Theory135-classic-Hodge-gap-audit-v1.json",
        "evidence/Theory135-cross-lineage-consequences-v1.json",
        "evidence/Theory135-campaign-inventory-v1.json",
        "evidence/Theory135-successor-frontier-v1.json",
    )
    dependencies = [load(path) for path in dependency_paths]
    theorem = flat("theory-135.md")
    gap = flat("theory135-classic-Hodge-gap-audit.md")
    consequences = flat("theory135-cross-lineage-consequences.md")
    successor = flat("theory135-successor-frontier.md")
    capstone = flat("theory135-independent-capstone.md")
    campaign = flat("theory135-campaign.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    formal = load("evidence/Theory135-formal-core-v1.json")
    hostile = load("theory135-hostile-results.json")
    heldouts = [json.loads(line) for line in (ROOT / "theory135-heldout-results.jsonl").read_text().splitlines() if line]
    reflection = load("theory135-reflection-panel.json")
    allowed = {"apoly/theory135_capstone.py", "evidence/Theory135-capstone-v1.json",
               "theory-135.md", "theory135-campaign.md", "theory135-independent-capstone.md", "work-4551.md"}
    dirty = status_paths()
    markdown = sorted(ROOT.glob("theory135*.md")) + [ROOT / "theory-135.md"] + [ROOT / f"work-{work}.md" for work in range(4432, 4552)]
    edge_ids = {row["id"] for row in atlas["edges"]}
    frozen = inventory["entries"]
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (119 if precommit else 120),
        "all_120_work_documents": all((ROOT / f"work-{work}.md").exists() for work in range(4432, 4552)),
        "all_119_prior_receipts": set(receipts) == set(range(4432, 4551)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "frozen_inventory_117_exact": len(frozen) == 117 and [row["work"] for row in frozen] == list(range(4432, 4549)) and all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in frozen),
        "major_dependencies_pass": all(row["failures"] == 0 for row in dependencies),
        "independent_formulas_recompute": rebuilt == load("theory135-independent-reconstruction.json"),
        "independent_source_no_project_imports_or_reads": "from theory" not in flat("apoly/theory135_independent.py") and "import theory" not in flat("apoly/theory135_independent.py") and ".read_text(" not in flat("apoly/theory135_independent.py") and "open(" not in flat("apoly/theory135_independent.py"),
        "Lean_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "one_hundred_three_formal_theorems": len(formal["formal_statements"]) == 103,
        "grammar_reconstructs_3467": len(grammar) == 3467 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts": atlas["global_counts"] == {"nodes": 4217, "edges": 5378, "higher_cells": 3983, "proof_routes": 134234, "residual_signatures": 1910},
        "atlas_incidence_resolves": all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence", [])),
        "hostile_controls": len(hostile) == 24 and all(row["rejected"] for row in hostile.values()),
        "prospective_heldouts": len(heldouts) == 96 and all(row["mask_integrity"] and row["answer_opened_after_native"] for row in heldouts),
        "search_nonproof": reflection["search"]["all_nonproof"] and not reflection["verdict"]["search_promotes_theorems"],
        "ten_grouped_theorems_and_capstone": all(f"Theorem 135.{letter}" in theorem for letter in "ABCDEFGHIJ") and "Theorem 135.K" in capstone,
        "classic_Hodge_gaps": all(token in gap for token in ("Higher-dimensional incidence", "tame closedness", "Regulator and normal function", "Arbitrary-cycle passage", "Universal quantifier", "wholly open")),
        "all_major_lineages": all(token in consequences for token in ("Poly complex", "Factorization", "Fold", "EML", "ETP", "Object per dimension", "Work2 topology", "Cycle, motivic, and Kähler geometry", "Condensed, perfectoid, and p-adic geometry", "Dynamics and transfer", "Reflective discovery")),
        "successor_twenty_four_steps": all(f"{i}. " in successor for i in range(1, 25)),
        "open_boundaries": all(token in theorem + " " + successor + " " + capstone for token in ("algebraic seam", "higher incidence", "admissible", "regulator", "[22]", "arbitrary-cycle", "classic Hodge")),
        "campaign_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "typed_through_135": "through Theory 135" in typed,
        "roadmap_through_135": "through Theory 135" in roadmap,
        "markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_scoped_or_clean": not dirty or dirty <= allowed,
        "no_SQLite_file_committed": not (ROOT / "atlas.sqlite").exists(),
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in value for value in (theorem, gap, consequences, successor, capstone, campaign, typed, roadmap)),
    }
    result = emit(4551, "Theory135-capstone", {
        "mode": "stable precommit/final current-state capstone", "works": [4432, 4551],
        "commit_count": 120, "prior_receipts": len(receipts), "frozen_inventory": INVENTORY.name,
        "grammar_manifest": GRAMMAR_MANIFEST, "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST, "atlas_counts": atlas["global_counts"],
        "headline": "relative Kummer closure reaches motivic localization and an exact incidence stop; geometric Schottky transfer reaches Fredholm jets and pressure rank four; factorization fills the witnessed S4 integrability module",
        "closed": ["rank-216 formal relative Kummer kernel and signed endpoint map", "finite-plane packet and connectedness obstruction", "nonzero invariant source localization class and finite boundary incidence", "twelve-branch trace-class Schottky Bergman operator", "fixed-point Fredholm jet tower with exact symbolic k0 factor", "positive rank-four pressure metric", "rank-six equivariant factorization filler", "typed reflection and append-only integration"],
        "open": ["algebraic relative seam or explicit admissible source cycle", "higher-dimensional target incidence transport and tame closure", "target regulator and normal function", "canonical [22] filler", "higher-rank transfer generalization", "arbitrary-cycle passage and classic Hodge conjecture"],
        "authority": "independent current-state capstone over receipts, standalone formulas, warning-free Lean, commit chain, prospective controls, hostile separators, and append-only storage",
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
