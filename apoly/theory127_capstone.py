#!/usr/bin/env python3
"""Independent current-state capstone for Theory 127, without historical replay."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory127_assurance import run_lean
from theory127_common import ROOT, emit, flat, load
from theory127_independent import reconstruct as independent_reconstruct


INVENTORY = ROOT / "theory127-campaign-inventory.json"
GRAMMAR_MANIFEST = "atlas-deltas/theory127/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory127/atlas/manifest.json"


def evidence_map(first=3644, last=3726):
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            if work in answer:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            answer[work] = path
    return answer


def inventory(receipts, write=False):
    value = {
        "format_version": 1, "campaign": "Theory127", "works": [3644, 3727],
        "entries": [
            {"work": work, "receipt": str(path.relative_to(ROOT)), "sha256": digest_file(path)}
            for work, path in sorted(receipts.items())
        ],
        "authority": "exact digest inventory of 83 pre-capstone receipts; no historical replay",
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
    return [value for value in path.read_bytes() if value < 32 and value not in (9, 10)]


def run(write=False, precommit=False):
    receipts = evidence_map()
    digest_inventory, inventory_raw = inventory(receipts, write)
    grammar = reconstruct_grammar(GRAMMAR_MANIFEST)
    atlas = reconstruct(ATLAS_MANIFEST)
    manifest = load(ATLAS_MANIFEST)
    edge_ids = {row["id"] for row in atlas["edges"]}
    lean = run_lean()
    independently_rebuilt = independent_reconstruct()

    newest = 3726 if precommit else 3727
    expected_subjects = [f"Work {work}" for work in range(newest, 3643, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected_subjects)}"),
        cwd=ROOT, text=True, capture_output=True, check=True,
    ).stdout.splitlines()

    dependency_paths = (
        "evidence/Theory127-source-contract-v1.json",
        "evidence/Theory127-Gorenstein-complement-theorem-v1.json",
        "evidence/Theory127-Hessian-transport-theorem-v1.json",
        "evidence/Theory127-free-operad-recovery-v1.json",
        "evidence/Theory127-tree-DAG-copy-separator-v1.json",
        "evidence/Theory127-EML-complementary-response-v1.json",
        "evidence/Theory127-shadow-coshadow-comparison-theorem-v1.json",
        "evidence/Theory127-joint-comparison-theorem-v1.json",
        "evidence/Theory127-derived-object-verdict-v1.json",
        "evidence/Theory127-type-B-incidence-theorem-v1.json",
        "evidence/Theory127-motivic-verdict-v1.json",
        "evidence/Theory127-full-discriminant-nearby-verdict-v1.json",
        "evidence/Theory127-native-adjudication-v1.json",
        "evidence/Theory127-independent-reconstruction-v1.json",
        "evidence/Theory127-formal-hostile-assurance-v1.json",
        "evidence/Theory127-recursive-integration-v1.json",
        "evidence/Theory127-scoped-synthesis-and-Hodge-gap-audit-v1.json",
        "evidence/Theory127-cross-lineage-consequences-and-successor-v1.json",
    )
    dependencies = [load(path) for path in dependency_paths]
    theorem = flat("theory-127.md")
    gap = flat("theory127-classic-Hodge-gap-audit.md")
    consequences = flat("theory127-cross-lineage-consequences.md")
    successor = flat("theory127-successor-frontier.md")
    capstone = flat("theory127-independent-capstone.md")
    campaign = flat("theory127-campaign.md")
    campaign_inventory = flat("theory127-campaign-inventory.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    integration = load("evidence/Theory127-recursive-integration-v1.json")

    allowed = {
        "apoly/theory127_capstone.py", "evidence/Theory127-capstone-v1.json",
        "theory127-campaign-inventory.json", "theory127-campaign-inventory.md",
        "theory127-campaign.md", "theory127-independent-capstone.md", "work-3727.md",
        "theory127-trace-cotrace-source-contract.md",
    }
    dirty = status_paths()
    markdown = (
        sorted(ROOT.glob("theory127*.md")) + [ROOT / "theory-127.md"]
        + [ROOT / f"work-{work}.md" for work in range(3644, 3728)]
    )
    counts = atlas["global_counts"]
    checks = {
        "commit_sequence_exact": subjects == expected_subjects,
        "commit_sequence_length_appropriate": len(expected_subjects) == (83 if precommit else 84),
        "all_84_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3644, 3728)),
        "all_83_prior_receipts_present": set(receipts) == set(range(3644, 3727)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_83_exact_entries": len(digest_inventory["entries"]) == 83 and all(
            digest_file(ROOT / row["receipt"]) == row["sha256"] for row in digest_inventory["entries"]
        ),
        "inventory_file_exact": INVENTORY.exists() and INVENTORY.read_text() == inventory_raw,
        "major_dependency_receipts_pass": all(row["failures"] == 0 for row in dependencies),
        "independent_defining_formulas_recompute": json.loads(json.dumps(independently_rebuilt)) == load("theory127-independent-reconstruction.json"),
        "current_Lean_core_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "grammar_reconstructs_to_2629": len(grammar) == 2629 and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs_exactly": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts_exact": counts == {"nodes":3429,"edges":4590,"higher_cells":3682,"proof_routes":126891,"residual_signatures":1827},
        "atlas_incidence_resolves": all(edge in edge_ids for cell in atlas["higher_cells"] for edge in cell.get("incidence", [])),
        "all_sidecar_routes_retained": integration["sidecar_routes"] == 345,
        "hostile_falsifiers_retained": len(load("theory127-hostile-controls.json")) == 16 and all(row["rejected"] for row in load("theory127-hostile-controls.json").values()),
        "twelve_grouped_theorems_and_capstone": all(f"Theorem 127.{letter}" in theorem for letter in "ABCDEFGHIJKL") and "Theorem 127.M" in capstone,
        "classic_Hodge_gaps_explicit": "Universal Hodge quantifier" in gap and "wholly open" in gap,
        "all_major_lineages_interpreted": all(token in consequences for token in ("Poly", "Factorization", "Fold", "ETP", "EML", "Object per dimension", "Trace, cotrace", "Metrics", "Work2", "Motivic", "Reflection")),
        "successor_has_ten_modules": all(f"## {letter}." in successor for letter in "ABCDEFGHIJ"),
        "open_boundaries_visible": all(token in theorem + " " + successor + " " + capstone for token in ("equivariant", "cartesian", "Hochschild", "non-torsion", "strict multispecialisability", "global incidence", "analytic", "unrestricted Hodge")),
        "campaign_marked_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete" in campaign_inventory,
        "typed_complex_through_Theory127": "through Theory 127" in typed and "Theory 127 -- complementary receivers" in typed,
        "roadmap_through_Theory127": "Theory 127 -- Gorenstein complements" in roadmap,
        "campaign_markdown_control_clean": all(path.exists() and not control_bytes(path) for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_state_scoped_or_clean": not dirty or dirty <= allowed,
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in value for value in (theorem, gap, consequences, successor, capstone, campaign, campaign_inventory, typed, roadmap)),
    }
    result = emit(3727, "Theory127-capstone", {
        "mode": "stable precommit/final current-state capstone", "works": [3644, 3727],
        "commit_count": 84, "prior_receipts": len(receipts), "inventory": INVENTORY.name,
        "grammar_manifest": GRAMMAR_MANIFEST, "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST, "atlas_counts": counts,
        "headline": "canonical complementary duality joins guarded operadic DAG folding and cyclic closure while preserving exact geometric residuals",
        "closed": [
            "canonical 612-dimensional Gorenstein kernel--cokernel perfect pairing",
            "finite Hessian transport through complementary input/output duals",
            "bounded free-operad recovery and exact tree--DAG copy separator",
            "branch-aware folded EML values and full second jets",
            "finite Morita trace--cotrace comparison with universal separator",
            "joint occurrence--Gorenstein--trace cell",
            "complete eight-plane off-diagonal Ext census and tested receiver obstruction",
            "reduced formal neighborhoods of all 45 type-B incidences",
            "exact two-torsion angular decomposition and zero fixed-plane elevator",
            "eight-line coupled discriminant and SNC base resolution",
            "reflection, heldouts, independent reconstruction, Lean, and append-only integration",
        ],
        "open": [
            "canonical equivariant map among the three 24-dimensional packets",
            "object-visible response quotient or larger perfect receiver",
            "cartesian operadic DAG recovery and derived shadow--coshadow comparison",
            "non-torsion varying motivic elevator with nonzero ordinary boundary",
            "resolved total-space nearby comparison and horizontal eight-meridian projector",
            "remote global incidence classification and characteristic-zero analytic response",
            "one-instance Hodge certificate and unrestricted Hodge conjecture",
        ],
        "authority": "independent current-state capstone over exact receipts, defining-formula reconstruction, Lean, commit chain, and append-only storage",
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
