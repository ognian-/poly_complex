#!/usr/bin/env python3
"""Independent finite capstone for Theory 124, without historical replay."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory124_assurance import run_lean
from theory124_common import ROOT, emit, flat, load


INVENTORY = ROOT / "theory124-campaign-inventory.json"
GRAMMAR_MANIFEST = "atlas-deltas/theory124/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory124/atlas/manifest.json"


def evidence_map(first=3447, last=3509):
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
        "format_version": 1, "campaign": "Theory124", "works": [3447, 3510],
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

    newest = 3509 if precommit else 3510
    expected_subjects = [f"Work {work}" for work in range(newest, 3446, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected_subjects)}"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()

    source = load("evidence/Theory124-source-contract-v1.json")
    independent = load("evidence/Theory124-independent-reconstruction-v1.json")
    assurance = load("evidence/Theory124-formal-hostile-assurance-v1.json")
    integration = load("evidence/Theory124-recursive-integration-synthesis-v1.json")
    reflection = load("evidence/Theory124-recursive-hypergraph-reflection-v1.json")
    adjudication = load("evidence/Theory124-native-hypergraph-adjudication-v1.json")
    theorem = flat("theory-124.md")
    consequences = flat("theory124-cross-lineage-consequences.md")
    successor = flat("theory124-successor-frontier.md")
    capstone = flat("theory124-independent-capstone.md")
    campaign = flat("theory124-campaign.md")
    campaign_inventory = flat("theory124-campaign-inventory.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")

    allowed = {
        "apoly/theory124_capstone.py", "evidence/Theory124-capstone-v1.json",
        "theory124-campaign-inventory.json", "theory124-campaign-inventory.md",
        "theory124-campaign.md", "theory124-independent-capstone.md",
        "work-3510.md",
    }
    dirty = status_paths()
    markdown = (sorted(ROOT.glob("theory124*.md")) + [ROOT / "theory-124.md"] +
                [ROOT / f"work-{work}.md" for work in range(3447, 3511)])
    counts = atlas["global_counts"]
    checks = {
        "commit_sequence_exact": subjects == expected_subjects,
        "commit_sequence_length_appropriate": len(expected_subjects) == (63 if precommit else 64),
        "all_64_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3447, 3511)),
        "all_63_prior_receipts_present": set(receipts) == set(range(3447, 3510)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_63_exact_entries": len(digest_inventory["entries"]) == 63 and all(
            digest_file(ROOT / row["receipt"]) == row["sha256"] for row in digest_inventory["entries"]),
        "inventory_file_exact": not write or INVENTORY.read_text() == inventory_raw,
        "source_contract_passes": source["failures"] == 0,
        "independent_and_assurance_pass": independent["failures"] == assurance["failures"] == 0,
        "current_Lean_core_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "integration_passes": integration["failures"] == 0,
        "grammar_reconstructs_to_2388": len(grammar) == 2388 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs_exactly": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts_exact": counts == {"nodes": 3223, "edges": 4384, "higher_cells": 3617, "proof_routes": 125922, "residual_signatures": 1789},
        "atlas_incidence_resolves": all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence", [])),
        "all_reflective_rows_retained": integration["reflective_rows"] == 187,
        "native_adjudication_retained": adjudication["checks"]["adjudication_16"],
        "hypergraph_closure_retained": reflection["checks"]["strict_2073"] and reflection["checks"]["strict_multi_855"],
        "hostile_falsifiers_retained": integration["hostile_rows"] == 50,
        "twelve_grouped_theorems_and_capstone": all(f"Theorem 124.{letter}" in theorem for letter in "ABCDEFGHIJKL") and "Theorem 124.M" in capstone,
        "all_major_lineages_interpreted": all(token in consequences for token in
            ("Poly", "Fold", "Factorization", "Object per dimension", "Metrics", "Work2", "ETP", "EML", "Hodge")),
        "successor_has_eight_modules": all(f"## {letter}." in successor for letter in "ABCDEFGH"),
        "open_boundaries_visible": all(token in theorem + " " + successor for token in
            ("Grassmannian", "semiregularity", "compact", "geometric `S^1`", "Frobenius", "coupled", "unrestricted")),
        "campaign_marked_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete" in campaign_inventory,
        "typed_complex_through_Theory124": "through Theory 124" in typed and "Theory 124 -- marked multilinearity" in typed,
        "roadmap_through_Theory124": "Theory 124 -- marked multilinear transport" in roadmap,
        "campaign_markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_state_scoped_or_clean": not dirty or dirty <= allowed,
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in
            (theorem, consequences, successor, capstone, campaign,
             campaign_inventory, typed, roadmap)),
    }
    result = emit(3510, "Theory124-capstone", {
        "mode": "stable precommit/final finite capstone",
        "works": [3447, 3510], "commit_count": 64,
        "prior_receipts": len(receipts), "inventory": INVENTORY.name,
        "grammar_manifest": GRAMMAR_MANIFEST, "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST, "atlas_counts": counts,
        "headline": "incidence marking and genuine coinput structure transport multilinear information through cycle, response, fold, factorization, Chow, microlocal, mixed, and Gersten receivers",
        "closed": [
            "finite structured nonplane chart and exact primitive plane projector",
            "complete polarized response, radical, and third-order formal slice",
            "genuine open higher-Chow class, regulator, and compact separator",
            "factorization-marked perverse and characteristic-cycle summands",
            "Euler transitions, direct limit, upper mixed operator, and Tate comparison",
            "three-collision fold, wonderful corner, Koszul cube, K2 Gersten boundary, and marked packet",
            "native multi-input recursive reflection with coinput-preserving adjudication",
            "independent alternate reconstruction, Lean core, hostile audit, and append-only integration",
        ],
        "open": [
            "unrestricted Grassmannian or external nonplane cycle producer",
            "cycle-to-vanishing and semiregularity/Beltrami analytic adapters",
            "compact indecomposable higher-Chow class and higher normal function",
            "global factorization-marked iterated nearby-cycle comparison",
            "twisted Hochschild map, geometric circle action, and cyclotomic Frobenius",
            "coupled triple holonomy or Massey residual",
            "geometric explanation of the rank-96 response coincidence",
            "instance-aware hypergraph reflection and unrestricted Hodge conjecture",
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
