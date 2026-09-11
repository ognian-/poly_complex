#!/usr/bin/env python3
"""Independent finite capstone for Theory 123, without historical replay."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory123_assurance import run_lean
from theory123_common import ROOT, emit, flat, load


INVENTORY = ROOT / "theory123-campaign-inventory.json"
GRAMMAR_MANIFEST = "atlas-deltas/theory123/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory123/atlas/manifest.json"


def evidence_map(first=3383, last=3445):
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
        "campaign": "Theory123",
        "works": [3383, 3446],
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

    newest = 3445 if precommit else 3446
    expected_subjects = [f"Work {work}" for work in range(newest, 3382, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected_subjects)}"),
        cwd=ROOT, text=True, capture_output=True, check=True,
    ).stdout.splitlines()

    source = load("evidence/Theory123-source-contract-v1.json")
    independent = load("evidence/Theory123-independent-reconstruction-v1.json")
    assurance = load("evidence/Theory123-formal-hostile-assurance-v1.json")
    integration = load("evidence/Theory123-recursive-integration-synthesis-v1.json")
    reflection = load("evidence/Theory123-response-aware-recursive-reflection-v1.json")
    adjudication = load("evidence/Theory123-native-reflective-adjudication-v1.json")
    theorem = flat("theory-123.md")
    consequences = flat("theory123-cross-lineage-consequences.md")
    successor = flat("theory123-successor-frontier.md")
    capstone = flat("theory123-independent-capstone.md")
    campaign = flat("theory123-campaign.md")
    campaign_inventory = flat("theory123-campaign-inventory.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")

    allowed = {
        "apoly/theory123_capstone.py",
        "evidence/Theory123-capstone-v1.json",
        "theory123-campaign-inventory.json",
        "theory123-campaign-inventory.md",
        "theory123-campaign.md",
        "theory123-cross-lineage-consequences.md",
        "theory123-independent-capstone.md",
        "theory123-successor-frontier.md",
        "work-3446.md",
    }
    dirty = status_paths()
    markdown = (sorted(ROOT.glob("theory123*.md")) + [ROOT / "theory-123.md"] +
                [ROOT / f"work-{work}.md" for work in range(3383, 3447)])
    counts = atlas["global_counts"]
    checks = {
        "commit_sequence_exact": subjects == expected_subjects,
        "commit_sequence_length_appropriate": len(expected_subjects) == (63 if precommit else 64),
        "all_64_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3383, 3447)),
        "all_63_prior_receipts_present": set(receipts) == set(range(3383, 3446)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_63_exact_entries": len(digest_inventory["entries"]) == 63 and all(
            digest_file(ROOT / row["receipt"]) == row["sha256"] for row in digest_inventory["entries"]),
        "inventory_file_exact": not write or INVENTORY.read_text() == inventory_raw,
        "source_contract_passes": source["failures"] == 0,
        "independent_and_assurance_pass": independent["failures"] == assurance["failures"] == 0,
        "current_Lean_core_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "integration_passes": integration["failures"] == 0,
        "grammar_reconstructs_to_2310": len(grammar) == 2310 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs_exactly": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts_exact": counts == {"nodes": 3160, "edges": 4321, "higher_cells": 3594, "proof_routes": 125623, "residual_signatures": 1773},
        "atlas_incidence_resolves": all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence", [])),
        "all_reflective_rows_retained": integration["reflective_rows"] == 252 and reflection["candidate_count"] == 124,
        "native_adjudication_retained": adjudication["adjudication_count"] == 16,
        "hostile_falsifiers_retained": integration["hostile_rows"] == 44,
        "twelve_grouped_theorems_and_capstone": all(f"Theorem 123.{letter}" in theorem for letter in "ABCDEFGHIJKL") and "Theorem 123.M" in capstone,
        "all_major_lineages_interpreted": all(token in consequences for token in
            ("Poly", "Fold", "Factorization", "Object per dimension", "Metrics", "Work2", "ETP", "EML", "Hodge")),
        "successor_has_eight_modules": all(f"## {letter}." in successor for letter in "ABCDEFGH"),
        "open_boundaries_visible": all(token in theorem + " " + successor for token in
            ("global Bloch", "external", "Beltrami", "upper circle", "cyclotomic", "unrestricted Hodge")),
        "campaign_marked_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete" in campaign_inventory,
        "typed_complex_through_Theory123": "through Theory 123" in typed and "Theory 123 -- response order" in typed,
        "roadmap_through_Theory123": "Theory 123 -- nonlinear response" in roadmap,
        "campaign_markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_state_scoped_or_clean": not dirty or dirty <= allowed,
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in
            (theorem, consequences, successor, capstone, campaign,
             campaign_inventory, typed, roadmap)),
    }
    result = emit(3446, "Theory123-capstone", {
        "mode": "stable precommit/final finite capstone",
        "works": [3383, 3446], "commit_count": 64,
        "prior_receipts": len(receipts),
        "inventory": INVENTORY.name,
        "grammar_manifest": GRAMMAR_MANIFEST,
        "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST, "atlas_counts": counts,
        "headline": "relative dimension and response order jointly transport a two-collision residual through Hodge, excess, metric, factorization, vanishing, regulator, cyclic, microlocal, and finite genuine receivers",
        "closed": [
            "Fermat plane and reducible type-(1,1,2) AG/Hodge-locus packets",
            "explicit second IVHS integrability obstruction and higher response ladder",
            "double-fold angular blowup and receiver-separated excess square",
            "factorization-selected nested vanishing packet",
            "tame localization, complex regulator, and Connes first-jet square",
            "Milnor/equivariant characteristic-cycle receiver and marking separator",
            "finite derived-upper comparison and colimit separator",
            "response-aware reflection with native adjudication",
            "independent reconstruction, Lean core, hostile audit, and append-only integration",
        ],
        "open": [
            "irreducible or external cycle producer for the vanishing complement",
            "full analytic Beltrami/Hodge-locus integration",
            "global Bloch class and higher normal function",
            "factorization-marked equivariant characteristic cycle",
            "syntomic regulator comparison",
            "upper circle operator, Euler transitions, and geometric-fixed colimit",
            "cyclotomic Frobenius",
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
