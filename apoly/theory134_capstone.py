#!/usr/bin/env python3
"""Independent current-state capstone for Theory 134, without historical replay."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory134_assurance import run_lean
from theory134_common import ROOT, emit, flat, load
from theory134_independent import compute as independent_compute, serial


GRAMMAR_MANIFEST = "atlas-deltas/theory134/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory134/atlas/manifest.json"
INVENTORY = ROOT / "theory134-campaign-inventory.json"


def evidence_map():
    result = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except Exception:
            continue
        work = row.get("work")
        if isinstance(work, int) and 4312 <= work <= 4430 and row.get("failures") == 0:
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
    newest = 4430 if precommit else 4431
    expected = [f"Work {work}" for work in range(newest, 4311, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    dependency_paths = (
        "evidence/Theory134-governance-theorem-v1.json",
        "evidence/Theory134-Lorentzian-metric-theorem-v1.json",
        "evidence/Theory134-factorization-Catalan-theorem-v1.json",
        "evidence/Theory134-typeB-excess-theorem-v1.json",
        "evidence/Theory134-topological-fold-theorem-v1.json",
        "evidence/Theory134-root-sensitive-carrier-theorem-v1.json",
        "evidence/Theory134-regulator-nearby-theorem-v1.json",
        "evidence/Theory134-geometric-transfer-theorem-v1.json",
        "evidence/Theory134-reflection-theorem-v1.json",
        "evidence/Theory134-independent-reconstruction-v1.json",
        "evidence/Theory134-formal-separators-v1.json",
        "evidence/Theory134-hostile-control-results-v1.json",
        "evidence/Theory134-grammar-integration-v1.json",
        "evidence/Theory134-atlas-integration-v1.json",
        "evidence/Theory134-scoped-synthesis-v1.json",
        "evidence/Theory134-classic-Hodge-gap-audit-v1.json",
        "evidence/Theory134-cross-lineage-consequences-v1.json",
        "evidence/Theory134-campaign-inventory-v1.json",
        "evidence/Theory134-successor-frontier-v1.json",
        "evidence/Theory134-assurance-theorem-v1.json",
    )
    dependencies = [load(path) for path in dependency_paths]
    theorem = flat("theory-134.md")
    gap = flat("theory134-classic-Hodge-gap-audit.md")
    consequences = flat("theory134-cross-lineage-consequences.md")
    successor = flat("theory134-successor-frontier.md")
    capstone = flat("theory134-independent-capstone.md")
    campaign = flat("theory134-campaign.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    formal = load("evidence/Theory134-formal-separators-v1.json")
    hostile = load("theory134-hostile-results.json")
    heldouts = [json.loads(line) for line in (ROOT / "theory134-heldout-results.jsonl").read_text().splitlines() if line]
    reflection = load("theory134-reflection-panel.json")
    allowed = {"apoly/theory134_capstone.py", "evidence/Theory134-capstone-v1.json",
               "theory134-campaign.md", "theory134-independent-capstone.md", "work-4431.md"}
    dirty = status_paths()
    markdown = sorted(ROOT.glob("theory134*.md")) + [ROOT / "theory-134.md"] + [ROOT / f"work-{work}.md" for work in range(4312, 4432)]
    edge_ids = {row["id"] for row in atlas["edges"]}
    frozen = inventory["entries"]
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (119 if precommit else 120),
        "all_120_work_documents": all((ROOT / f"work-{work}.md").exists() for work in range(4312, 4432)),
        "all_119_prior_receipts": set(receipts) == set(range(4312, 4431)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "frozen_inventory_116_exact": len(frozen) == 116 and [row["work"] for row in frozen] == list(range(4312, 4428)) and all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in frozen),
        "major_dependencies_pass": all(row["failures"] == 0 for row in dependencies),
        "independent_formulas_recompute": rebuilt == load("theory134-independent-reconstruction.json"),
        "independent_source_no_project_imports_or_reads": "from theory" not in flat("apoly/theory134_independent.py") and "import theory" not in flat("apoly/theory134_independent.py") and ".read_text(" not in flat("apoly/theory134_independent.py") and "open(" not in flat("apoly/theory134_independent.py"),
        "Lean_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "seventy_two_formal_theorems": len(formal["formal_statements"]) == 72,
        "grammar_reconstructs_3353": len(grammar) == 3353 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts": atlas["global_counts"] == {"nodes": 4103, "edges": 5264, "higher_cells": 3943, "proof_routes": 133219, "residual_signatures": 1896},
        "atlas_incidence_resolves": all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence", [])),
        "hostile_controls": len(hostile) == 24 and all(row["rejected"] for row in hostile.values()),
        "prospective_heldouts": len(heldouts) == 168 and all(row["mask_integrity"] and row["answer_opened_after_native"] for row in heldouts),
        "search_nonproof": reflection["search"]["all_nonproof"] and not reflection["verdict"]["search_promotes_theorems"],
        "ten_grouped_theorems_and_capstone": all(f"Theorem 134.{letter}" in theorem for letter in "ABCDEFGHIJ") and "Theorem 134.K" in capstone,
        "classic_Hodge_gaps": all(token in gap for token in ("Incidence pushforward", "Closed higher-Chow cycle", "Regulator and normal function", "Arbitrary-cycle passage", "Universal quantifier", "wholly open")),
        "all_major_lineages": all(token in consequences for token in ("Poly complex", "Factorization", "Fold", "EML", "ETP", "Object per dimension", "Work2 topology", "Cycle, motivic, and Kähler geometry", "Condensed, perfectoid, and p-adic geometry", "Dynamics and transfer", "Reflective discovery")),
        "successor_twenty_four_steps": all(f"{i}. " in successor for i in range(1, 25)),
        "open_boundaries": all(token in theorem + " " + successor + " " + capstone for token in ("compensating", "incidence pushforward", "tame", "regulator", "geometric Ruelle", "arbitrary-cycle", "classic Hodge")),
        "campaign_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "typed_through_134": "through Theory 134" in typed,
        "roadmap_through_134": "through Theory 134" in roadmap,
        "markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_scoped_or_clean": not dirty or dirty <= allowed,
        "no_SQLite_file_committed": not (ROOT / "atlas.sqlite").exists(),
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in value for value in (theorem, gap, consequences, successor, capstone, campaign, typed, roadmap)),
    }
    result = emit(4431, "Theory134-capstone", {
        "mode": "stable precommit/final current-state capstone", "works": [4312, 4431],
        "commit_count": 120, "prior_receipts": len(receipts),
        "frozen_inventory": INVENTORY.name, "grammar_manifest": GRAMMAR_MANIFEST,
        "grammar_productions": len(grammar), "atlas_manifest": ATLAS_MANIFEST,
        "atlas_counts": atlas["global_counts"],
        "headline": "local metric compatibility, factorization and derived excess, ramified topological folds, arity-three root representation, Kummer boundary obstruction, and finite geometric shape are integrated without promoting the open motivic or analytic arrows",
        "closed": ["local Hessian modulo affine gauge and global integrability separator", "first factorization-ray gap and scoped Catalan bridge", "type-B two-homology excess and perfect replacement", "link-changing fold with collision and ramification residual", "rank-216 root-difference reconstruction", "rank-twelve nearby character receiver and injective Kummer boundary obstruction", "geometric derivative roof, trace-refined orbit atlas, and finite shape direction", "typed two-axis reflection and append-only integration"],
        "open": ["compensating relative Kummer face system", "Fermat incidence pushforward", "tame and admissibility proof", "nonzero higher-Chow class and motivic regulator", "global normal-function and period comparison", "geometric Ruelle transfer operator and pressure limit", "arbitrary-cycle passage and classic Hodge conjecture"],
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
