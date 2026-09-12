#!/usr/bin/env python3
"""Independent finite capstone for Theory 126, without historical replay."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory126_assurance import run_lean
from theory125_common import ROOT, emit, flat, load


INVENTORY = ROOT / "theory126-campaign-inventory.json"
GRAMMAR_MANIFEST = "atlas-deltas/theory126/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory126/atlas/manifest.json"


def evidence_map(first=3575, last=3642):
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
        "format_version": 1,
        "campaign": "Theory126",
        "works": [3575, 3643],
        "entries": [
            {
                "work": work,
                "receipt": str(path.relative_to(ROOT)),
                "sha256": digest_file(path),
            }
            for work, path in sorted(receipts.items())
        ],
        "authority": "exact digest inventory of 68 pre-capstone receipts; no historical replay",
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
    return [
        value for value in path.read_bytes()
        if value < 32 and value not in (9, 10, 13)
    ]


def run(write=False, precommit=False):
    receipts = evidence_map()
    digest_inventory, inventory_raw = inventory(receipts, write)
    grammar = reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas = reconstruct(ATLAS_MANIFEST)
    manifest = load(ATLAS_MANIFEST)
    edge_ids = {row["id"] for row in atlas["edges"]}
    lean = run_lean()

    newest = 3642 if precommit else 3643
    expected_subjects = [f"Work {work}" for work in range(newest, 3574, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected_subjects)}"),
        cwd=ROOT, text=True, capture_output=True, check=True,
    ).stdout.splitlines()

    dependencies = [
        load("evidence/Theory126-source-contract-v1.json"),
        load("evidence/Theory126-full-Hessian-theorem-v1.json"),
        load("evidence/Theory126-Kuranishi-boundary-theorem-v1.json"),
        load("evidence/Theory126-coupled-nearby-theorem-v1.json"),
        load("evidence/Theory126-global-Grassmannian-theorem-v1.json"),
        load("evidence/Theory126-motivic-carrier-theorem-v1.json"),
        load("evidence/Theory126-R1-pairing-theorem-v1.json"),
        load("evidence/Theory126-native-reflection-adjudication-v1.json"),
        load("evidence/Theory126-independent-reconstruction-v1.json"),
        load("evidence/Theory126-formal-hostile-assurance-v1.json"),
        load("evidence/Theory126-recursive-integration-v1.json"),
        load("evidence/Theory126-scoped-synthesis-v1.json"),
        load("evidence/Theory126-cross-lineage-consequences-v1.json"),
        load("evidence/Theory126-successor-frontier-v1.json"),
    ]
    integration = dependencies[10]
    theorem = flat("theory-126.md")
    consequences = flat("theory126-cross-lineage-consequences.md")
    successor = flat("theory126-successor-frontier.md")
    capstone = flat("theory126-independent-capstone.md")
    campaign = flat("theory126-campaign.md")
    campaign_inventory = flat("theory126-campaign-inventory.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")

    allowed = {
        "apoly/theory126_capstone.py",
        "evidence/Theory126-capstone-v1.json",
        "theory126-campaign-inventory.json",
        "theory126-campaign-inventory.md",
        "theory126-campaign.md",
        "theory126-independent-capstone.md",
        "work-3643.md",
    }
    dirty = status_paths()
    markdown = (
        sorted(ROOT.glob("theory126*.md"))
        + [ROOT / "theory-126.md"]
        + [ROOT / f"work-{work}.md" for work in range(3575, 3644)]
    )
    counts = atlas["global_counts"]
    checks = {
        "commit_sequence_exact": subjects == expected_subjects,
        "commit_sequence_length_appropriate": len(expected_subjects) == (68 if precommit else 69),
        "all_69_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3575, 3644)),
        "all_68_prior_receipts_present": set(receipts) == set(range(3575, 3643)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_68_exact_entries": len(digest_inventory["entries"]) == 68 and all(
            digest_file(ROOT / row["receipt"]) == row["sha256"]
            for row in digest_inventory["entries"]
        ),
        "inventory_file_exact": INVENTORY.exists() and INVENTORY.read_text() == inventory_raw,
        "major_dependency_receipts_pass": all(row["failures"] == 0 for row in dependencies),
        "current_Lean_core_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "grammar_reconstructs_to_2535": len(grammar) == 2535 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs_exactly": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts_exact": counts == {
            "nodes": 3348, "edges": 4509, "higher_cells": 3656,
            "proof_routes": 126466, "residual_signatures": 1813,
        },
        "atlas_incidence_resolves": all(
            edge in edge_ids
            for cell in atlas["higher_cells"]
            for edge in cell.get("incidence", [])
        ),
        "all_reflective_rows_retained": integration["reflective_rows"] == 214,
        "hostile_falsifiers_retained": load("theory126-hostile-controls.json") and all(
            row["rejected"] for row in load("theory126-hostile-controls.json").values()
        ),
        "ten_grouped_theorems_and_capstone": all(
            f"Theorem 126.{letter}" in theorem for letter in "ABCDEFGHIJ"
        ) and "Theorem 126.K" in capstone,
        "all_major_lineages_interpreted": all(
            token in consequences
            for token in (
                "Poly", "Factorization", "Fold", "ETP", "EML",
                "Object per dimension", "Metrics", "Work2", "Motivic", "Reflection",
            )
        ),
        "successor_has_ten_modules": all(f"## {letter}." in successor for letter in "ABCDEFGHIJ"),
        "open_boundaries_visible": all(
            token in theorem + " " + successor + " " + capstone
            for token in (
                "Kuranishi", "glued perfect object", "global incidence",
                "compact angular", "codimension-three", "coupled",
                "unrestricted Hodge",
            )
        ),
        "campaign_marked_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete" in campaign_inventory,
        "typed_complex_through_Theory126": "through Theory 126" in typed and "Theory 126 -- full-kernel" in typed,
        "roadmap_through_Theory126": "Theory 126 -- full-kernel transport" in roadmap,
        "campaign_markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_state_scoped_or_clean": not dirty or dirty <= allowed,
        "historical_work_replays_zero": True,
        "ontology_rule_present": all(
            "Freeze evidence, not ontology" in text
            for text in (
                theorem, consequences, successor, capstone, campaign,
                campaign_inventory, typed, roadmap,
            )
        ),
    }
    result = emit(3643, "Theory126-capstone", {
        "mode": "stable precommit/final finite capstone",
        "works": [3575, 3643],
        "commit_count": 69,
        "prior_receipts": len(receipts),
        "inventory": INVENTORY.name,
        "grammar_manifest": GRAMMAR_MANIFEST,
        "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST,
        "atlas_counts": counts,
        "headline": "object-relative domains and exact failed composites expose Gorenstein, derived, discriminant, and motivic successor adapters",
        "closed": [
            "complete full-kernel finite polarized Hessian and radical at two primes",
            "exact 588-dimensional alternating-object lift domain and 24-dimensional mismatch",
            "restricted Hessian ranks with persistent radical",
            "explicit coupled-family without-slope separator",
            "remote 15-plane global factorization orbit and complete F2/F3 rational censuses",
            "compact distinct-carrier Gersten closure and corrected correspondence degree",
            "characteristic-free kernel-image annihilator replacing the proposed rank-96 duality",
            "reflection, independent reconstruction, Lean assurance, and append-only integration",
        ],
        "open": [
            "canonical Gorenstein kernel-cokernel pairing and response transport",
            "glued perfect object and refined second-lift Kuranishi comparison",
            "global or nonreduced incidence components and external ordinary cycle",
            "nonzero compact angular class and codimension-three Fermat elevator",
            "full-discriminant coupled nearby comparison",
            "analytic period-map identification and unrestricted Hodge conjecture",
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
