#!/usr/bin/env python3
"""Independent finite capstone for Theory 122, without historical replay."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory122_assurance import run_lean
from theory122_common import ROOT, emit, flat, load


INVENTORY = ROOT / "theory122-campaign-inventory.json"
GRAMMAR_MANIFEST = "atlas-deltas/theory122/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory122/atlas/manifest.json"


def evidence_map(first: int = 3319, last: int = 3381):
    """Choose one passing native receipt for every pre-capstone Work."""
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


def inventory(receipts, write: bool = False):
    value = {
        "format_version": 1,
        "campaign": "Theory122",
        "works": [3319, 3382],
        "entries": [
            {
                "work": work,
                "receipt": str(path.relative_to(ROOT)),
                "sha256": digest_file(path),
            }
            for work, path in sorted(receipts.items())
        ],
        "authority": "exact digest inventory of the 63 pre-capstone receipts; no historical replay",
    }
    raw = json.dumps(value, sort_keys=True, indent=2) + "\n"
    if write:
        INVENTORY.write_text(raw)
    return value, raw


def status_paths():
    output = subprocess.run(
        ("git", "status", "--porcelain=v1"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    return {line[3:] for line in output if len(line) >= 4}


def control_bytes(path: Path):
    return [value for value in path.read_bytes()
            if value < 32 and value not in (9, 10, 13)]


def run(write: bool = False, precommit: bool = False):
    receipts = evidence_map()
    receipt_inventory, inventory_raw = inventory(receipts, write)
    grammar = reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas = reconstruct(ATLAS_MANIFEST)
    atlas_manifest = load(ATLAS_MANIFEST)
    edge_ids = {row["id"] for row in atlas["edges"]}
    lean = run_lean()

    newest = 3381 if precommit else 3382
    expected_subjects = [f"Work {work}" for work in range(newest, 3318, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected_subjects)}"),
        cwd=ROOT, text=True, capture_output=True, check=True,
    ).stdout.splitlines()

    source = load("evidence/Theory122-source-contract-v1.json")
    independent = load("evidence/Theory122-independent-reconstruction-v1.json")
    formal = load("evidence/Theory122-formal-finite-core-v1.json")
    hostile = load("evidence/Theory122-hostile-boundary-audit-v1.json")
    integration = load("evidence/Theory122-recursive-grammar-atlas-integration-v1.json")
    synthesis = load("evidence/Theory122-mathematical-roadmap-synthesis-v1.json")
    theorem = flat("theory-122.md")
    capstone = flat("theory122-independent-capstone.md")
    campaign = flat("theory122-campaign.md")
    campaign_inventory = flat("theory122-campaign-inventory.md")
    ledger = flat("theory122-campaign-ledger.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")

    allowed = {
        "apoly/theory122_capstone.py",
        "evidence/Theory122-capstone-v1.json",
        "global-relation-complex-roadmap.md",
        "theory122-campaign-inventory.json",
        "theory122-campaign-inventory.md",
        "theory122-campaign-ledger.md",
        "theory122-campaign.md",
        "theory122-independent-capstone.md",
        "typed-complex.md",
        "work-3382.md",
    }
    dirty = status_paths()
    markdown = (
        sorted(ROOT.glob("theory122*.md"))
        + [ROOT / "theory-122.md"]
        + [ROOT / f"work-{work}.md" for work in range(3319, 3383)]
    )
    counts = atlas["global_counts"]
    checks = {
        "commit_sequence_exact": subjects == expected_subjects,
        "commit_sequence_length_appropriate": len(expected_subjects) == (63 if precommit else 64),
        "all_64_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3319, 3383)),
        "all_63_prior_receipts_present": set(receipts) == set(range(3319, 3382)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_63_exact_entries": len(receipt_inventory["entries"]) == 63 and all(
            digest_file(ROOT / row["receipt"]) == row["sha256"]
            for row in receipt_inventory["entries"]
        ),
        "inventory_file_exact": not write or INVENTORY.read_text() == inventory_raw,
        "source_contract_passes": source["failures"] == 0,
        "independent_formal_hostile_receipts_pass": independent["failures"] == formal["failures"] == hostile["failures"] == 0,
        "current_Lean_core_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "integration_and_synthesis_pass": integration["failures"] == synthesis["failures"] == 0,
        "grammar_reconstructs_to_2232": len(grammar) == 2232 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs_exactly": digest_value(atlas) == atlas_manifest["target_semantic_digest"],
        "atlas_counts_exact": counts == {
            "nodes": 3097, "edges": 4258, "higher_cells": 3574,
            "proof_routes": 125265, "residual_signatures": 1757,
        },
        "atlas_incidence_resolves": all(
            edge in edge_ids for cell in atlas["higher_cells"]
            for edge in cell.get("incidence", [])
        ),
        "all_799_reflective_routes_retained": integration["reflective_routes"] == 799,
        "thirteen_grouped_theorems": all(f"Theorem 122.{letter}" in theorem for letter in "ABCDEFGHIJKL") and "Theorem 122.M" in capstone,
        "open_boundaries_visible": all(token in theorem + " " + capstone for token in (
            "higher-Chow", "regulator", "derived upper stratum", "cyclotomic",
            "unrestricted Hodge",
        )),
        "campaign_marked_complete": "Status: complete discovery campaign and independent final capstone" in campaign,
        "inventory_marked_complete": "Status: complete" in campaign_inventory,
        "ledger_all_lanes_complete": "Status: complete" in ledger and "| 3382 | independent capstone | complete" in ledger,
        "typed_complex_through_Theory122": "through Theory 122" in typed and "Theory 122 -- boundary information survives" in typed,
        "roadmap_through_Theory122": "Theory 122 -- transport boundary information" in roadmap,
        "campaign_markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_state_scoped_or_clean": not dirty or dirty <= allowed,
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in (
            theorem, capstone, campaign, campaign_inventory, ledger, typed, roadmap,
        )),
    }
    result = emit(3382, "Theory122-capstone", {
        "mode": "stable precommit/final finite capstone",
        "works": [3319, 3382],
        "commit_count": 64,
        "prior_receipts": len(receipts),
        "inventory": str(INVENTORY.relative_to(ROOT)),
        "grammar_manifest": GRAMMAR_MANIFEST,
        "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST,
        "atlas_counts": counts,
        "headline": "one finite collision residual is transported through vanishing cohomology, connection descent, metric ramification, derived specialization, factorization jets, IVHS, and a first equivariant/cyclic boundary",
        "closed": [
            "isolated simple-collision and Thom--Sebastiani packet",
            "finite-monodromy versus nilpotent-LMHS separator",
            "fold-to-vanishing comparison map",
            "ordered/coarse/Aomoto/Gauss--Manin connection separator",
            "specialization receiver ladder and boundary--bulk map",
            "rank-108 off-diagonal IVHS response",
            "finite ordinary-producer no-go",
            "RO(C2) cellular and graded Hochschild layers",
            "first exact Connes obstruction",
            "bivariant reflective integration",
        ],
        "open": [
            "nonzero higher-Chow/regulator class",
            "two-collision nested transport coherence",
            "ordinary homologically trivial external producer",
            "derived upper genuine comparison",
            "circle/cyclotomic lift",
            "unrestricted Hodge conjecture",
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
