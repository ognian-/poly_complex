#!/usr/bin/env python3
"""Independent current-state capstone for Theory 128, without historical replay."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory128_assurance import run_lean
from theory128_common import ROOT, emit, flat, load
from theory128_independent import compute as independent_compute

INVENTORY = ROOT / "theory128-campaign-inventory.json"
GRAMMAR_MANIFEST = "atlas-deltas/theory128/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory128/atlas/manifest.json"


def evidence_map(first=3728, last=3806):
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try: row = json.loads(path.read_text())
        except (OSError, ValueError): continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            if work in answer: raise ValueError(f"duplicate passing receipt for Work {work}")
            answer[work] = path
    return answer


def status_paths():
    lines = subprocess.run(("git", "status", "--porcelain=v1"), cwd=ROOT, text=True,
                           capture_output=True, check=True).stdout.splitlines()
    return {line[3:] for line in lines if len(line) >= 4}


def control_bytes(path: Path):
    return [value for value in path.read_bytes() if value < 32 and value not in (9, 10)]


def run(write=False, precommit=False):
    receipts = evidence_map()
    frozen_inventory = load(INVENTORY.name)
    grammar = reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas = reconstruct(ATLAS_MANIFEST)
    manifest = load(ATLAS_MANIFEST)
    edge_ids = {row["id"] for row in atlas["edges"]}
    lean = run_lean()
    rebuilt = independent_compute()

    newest = 3806 if precommit else 3807
    expected_subjects = [f"Work {work}" for work in range(newest, 3727, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected_subjects)}"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    dependencies = [load(path) for path in (
        "evidence/Theory128-equivariant-packet-theorem-v1.json",
        "evidence/Theory128-response-receiver-theorem-v1.json",
        "evidence/Theory128-cartesian-DAG-theorem-v1.json",
        "evidence/Theory128-folded-EML-grammar-theorem-v1.json",
        "evidence/Theory128-derived-cyclic-theorem-v1.json",
        "evidence/Theory128-resolved-nearby-verdict-v1.json",
        "evidence/Theory128-nontorsion-elevator-theorem-v1.json",
        "evidence/Theory128-global-incidence-verdict-v1.json",
        "evidence/Theory128-analytic-cyclotomic-response-verdict-v1.json",
        "evidence/Theory128-native-adjudication-v1.json",
        "evidence/Theory128-independent-reconstruction-v1.json",
        "evidence/Theory128-formal-hostile-assurance-v1.json",
        "evidence/Theory128-recursive-integration-v1.json",
        "evidence/Theory128-scoped-synthesis-and-Hodge-gap-audit-v1.json",
        "evidence/Theory128-cross-lineage-consequences-v1.json",
        "evidence/Theory128-successor-frontier-v1.json",
        "evidence/Theory128-campaign-close-v1.json",
    )]
    theorem, gap = flat("theory-128.md"), flat("theory128-classic-Hodge-gap-audit.md")
    consequences, successor = flat("theory128-cross-lineage-consequences.md"), flat("theory128-successor-frontier.md")
    capstone, campaign = flat("theory128-independent-capstone.md"), flat("theory128-campaign.md")
    campaign_inventory, typed = flat("theory128-campaign-inventory.md"), flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    integration = load("evidence/Theory128-recursive-integration-v1.json")
    controls = load("theory128-hostile-controls.json")
    independent_source = flat("apoly/theory128_independent.py")
    allowed = {"apoly/theory128_capstone.py", "evidence/Theory128-capstone-v1.json",
               "theory128-campaign.md", "theory128-independent-capstone.md", "work-3807.md",
               "theory128-derived-occurrence-pairing-square.md"}
    dirty = status_paths()
    markdown = sorted(ROOT.glob("theory128*.md")) + [ROOT / "theory-128.md"] + [ROOT / f"work-{work}.md" for work in range(3728, 3808)]
    counts = atlas["global_counts"]
    frozen_entries = frozen_inventory["entries"]
    checks = {
        "commit_sequence_exact": subjects == expected_subjects,
        "commit_sequence_length_appropriate": len(expected_subjects) == (79 if precommit else 80),
        "all_80_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3728, 3808)),
        "all_79_prior_receipts_present": set(receipts) == set(range(3728, 3807)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "frozen_inventory_has_78_exact_entries": len(frozen_entries) == 78 and [row["work"] for row in frozen_entries] == list(range(3728, 3806)) and all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in frozen_entries),
        "closure_receipt_separately_bound": digest_file(receipts[3806]) == digest_file(ROOT / "evidence/Theory128-campaign-close-v1.json"),
        "major_dependency_receipts_pass": all(row["failures"] == 0 for row in dependencies),
        "independent_defining_formulas_recompute": json.loads(json.dumps(rebuilt)) == load("theory128-independent-reconstruction.json"),
        "independent_source_has_no_project_imports_or_panel_reads": "from theory" not in independent_source and "import theory" not in independent_source and "load(" not in independent_source and "open('theory128-" not in independent_source and 'open("theory128-' not in independent_source,
        "current_Lean_core_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "fifty_six_formal_statements": len(load("evidence/Theory128-formal-hostile-assurance-v1.json")["formal_statements"]) == 56,
        "grammar_reconstructs_to_2716": len(grammar) == 2716 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs_exactly": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts_exact": counts == {"nodes": 3504, "edges": 4665, "higher_cells": 3712, "proof_routes": 127347, "residual_signatures": 1840},
        "atlas_incidence_resolves": all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence", [])),
        "all_sidecar_routes_retained": integration["sidecar_routes"] == 382,
        "hostile_falsifiers_retained": len(controls) == 19 and all(row["rejected"] for row in controls.values()),
        "twelve_grouped_theorems_and_capstone": all(f"Theorem 128.{letter}" in theorem for letter in "ABCDEFGHIJKL") and "Theorem 128.M" in capstone,
        "classic_Hodge_gaps_explicit": "Universal Hodge quantifier" in gap and "wholly open" in gap,
        "all_major_lineages_interpreted": all(token in consequences for token in ("Poly complex", "Factorization", "Fold", "EML", "ETP and object-per-dimension", "Cyclic and trace", "Work2 topology", "Motivic and Hodge", "Metrics and jets", "Reflective discovery")),
        "successor_has_nine_phases": successor.count("Works ") >= 9 and all(token in successor for token in ("Packet--incidence spine", "Object--cyclic spine", "Cartesian--cyclic spine")),
        "open_boundaries_visible": all(token in theorem + " " + successor + " " + capstone for token in ("packet map", "object-visible", "Gorenstein", "multispecialisability", "external cycle", "characteristic-zero", "unrestricted Hodge")),
        "campaign_marked_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete pre-capstone inventory" in campaign_inventory,
        "typed_complex_through_Theory128": "through Theory 128" in typed and "Theory 128 -- equivariant packets" in typed,
        "roadmap_through_Theory128": "Theory 128 -- equivariant packets" in roadmap,
        "campaign_markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_state_scoped_or_clean": not dirty or dirty <= allowed,
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in (theorem, gap, consequences, successor, capstone, campaign, campaign_inventory, typed, roadmap)),
    }
    result = emit(3807, "Theory128-capstone", {
        "mode": "stable precommit/final current-state capstone", "works": [3728, 3807],
        "commit_count": 80, "prior_receipts": len(receipts), "frozen_inventory": INVENTORY.name,
        "grammar_manifest": GRAMMAR_MANIFEST, "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST, "atlas_counts": counts,
        "headline": "equivariant packet separation joins cartesian EML DAG recovery and bounded derived cyclicity, while incidence, motivic, nearby, and analytic residuals become explicit successor coordinates",
        "closed": [
            "canonical M--C_L dual edge and exact N character separator",
            "rank-543 response quotient and Morita matrix-copy obstruction",
            "bounded cartesian EML theory and canonical shared-DAG recovery",
            "guarded folded EML values, sheets, ambient two-jets, radicals, and cache separator",
            "bounded Hochschild shadow/coshadow and triangular separator",
            "eight-point SNC base and Z times F7 meridian word type",
            "non-torsion uniformizer source and nonzero known-plane boundary",
            "complete known-orbit matching incidence and rank-ten Gram channel",
            "formula-level scalar-12 analytic/cyclotomic Hessian comparison",
            "reflection, heldouts, independent reconstruction, Lean, and append-only integration",
        ],
        "open": [
            "geometrically canonical packet-incidence map",
            "changed perfect object with object-visible rank-543 cyclic receiver",
            "positive-degree Gorenstein Hochschild lift and unbounded cartesian-cyclic PROP",
            "resolved total-space nearby comparison and six monodromy commutators",
            "external primitive motivic boundary and remote incidence components",
            "characteristic-zero upper ranks and chain-level object/Kuranishi comparison",
            "one-instance certificate and unrestricted Hodge conjecture",
        ],
        "authority": "independent current-state capstone over exact receipts, standalone defining formulas, Lean, commit chain, and append-only storage",
    }, checks, write=write)
    if result["failures"]: raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--precommit", action="store_true")
    args = parser.parse_args(); run(args.write, args.precommit)
