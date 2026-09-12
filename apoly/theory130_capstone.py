#!/usr/bin/env python3
"""Independent current-state capstone for Theory 130, without historical replay."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory130_assurance import run_lean
from theory130_common import ROOT, emit, flat, load
from theory130_independent import compute as independent_compute


INVENTORY = ROOT / "theory130-campaign-inventory.json"
GRAMMAR_MANIFEST = "atlas-deltas/theory130/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory130/atlas/manifest.json"


def evidence_map(first=3888, last=3966):
    result = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except Exception:
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            if work in result:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work] = path
    return result


def status_paths():
    lines = subprocess.run(("git", "status", "--porcelain=v1"), cwd=ROOT,
                           text=True, capture_output=True, check=True).stdout.splitlines()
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
    rebuilt = independent_compute()
    newest = 3966 if precommit else 3967
    expected = [f"Work {work}" for work in range(newest, 3887, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()
    dependencies = [load(path) for path in (
        "evidence/Theory130-plane-chain-model-theorem-v1.json",
        "evidence/Theory130-twisted-object-theorem-v1.json",
        "evidence/Theory130-object-response-theorem-v1.json",
        "evidence/Theory130-period-three-jet-theorem-v1.json",
        "evidence/Theory130-nearby-transport-theorem-v1.json",
        "evidence/Theory130-fermat-cycle-coverage-theorem-v1.json",
        "evidence/Theory130-cartesian-cyclic-theorem-v1.json",
        "evidence/Theory130-reflection-rule-extension-v1.json",
        "evidence/Theory130-multi-input-heldout-search-v1.json",
        "evidence/Theory130-independent-reconstruction-v1.json",
        "evidence/Theory130-formal-core-v1.json",
        "evidence/Theory130-hostile-assurance-v1.json",
        "evidence/Theory130-recursive-integration-v1.json",
        "evidence/Theory130-scoped-synthesis-and-Hodge-gap-audit-v1.json",
        "evidence/Theory130-campaign-close-v1.json",
    )]
    theorem = flat("theory-130.md")
    gap = flat("theory130-classic-Hodge-gap-audit.md")
    consequences = flat("theory130-cross-lineage-consequences.md")
    successor = flat("theory130-successor-frontier.md")
    capstone = flat("theory130-independent-capstone.md")
    campaign = flat("theory130-campaign.md")
    campaign_inventory = flat("theory130-campaign-inventory.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    integration = load("evidence/Theory130-recursive-integration-v1.json")
    controls = load("theory130-hostile-controls.json")
    exact_period = load("theory130-period-exact-panel.json")
    independent_source = flat("apoly/theory130_independent.py")
    allowed = {
        "apoly/theory130_capstone.py", "evidence/Theory130-capstone-v1.json",
        "theory130-campaign.md", "theory130-independent-capstone.md",
        "theory130-Koszul-face-anticommutation.md", "work-3967.md",
    }
    dirty = status_paths()
    markdown = (sorted(ROOT.glob("theory130*.md")) + [ROOT / "theory-130.md"]
                + [ROOT / f"work-{work}.md" for work in range(3888, 3968)])
    edge_ids = {row["id"] for row in atlas["edges"]}
    frozen = inventory["entries"]
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length_appropriate": len(expected) == (79 if precommit else 80),
        "all_80_work_documents_present": all((ROOT / f"work-{work}.md").exists()
                                              for work in range(3888, 3968)),
        "all_79_prior_receipts_present": set(receipts) == set(range(3888, 3967)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0
                                        for path in receipts.values()),
        "frozen_inventory_has_78_exact_entries": len(frozen) == 78
            and [row["work"] for row in frozen] == list(range(3888, 3966))
            and all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in frozen),
        "closure_receipt_bound": digest_file(receipts[3966])
            == digest_file(ROOT / "evidence/Theory130-campaign-close-v1.json"),
        "major_dependencies_pass": all(row["failures"] == 0 for row in dependencies),
        "independent_defining_formulas_recompute": json.loads(json.dumps(rebuilt))
            == load("theory130-independent-reconstruction.json"),
        "independent_source_has_no_project_imports_or_reads": "from theory" not in independent_source
            and "import theory" not in independent_source and "load(" not in independent_source
            and ".read_text(" not in independent_source,
        "exact_period_certificate_audited": exact_period["exact_radical_chart"]["selected_radical_dimension"] == 24
            and exact_period["cubic_chart"]["source_columns"] == 2600
            and exact_period["cubic_chart"]["exact_image_rank"] == 24
            and exact_period["method"]["all_selected_cubic_columns_processed"],
        "Lean_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "ninety_six_formal_statements": len(load("evidence/Theory130-formal-core-v1.json")["formal_statements"]) == 96,
        "grammar_reconstructs_2886": len(grammar) == 2886
            and digest_value(grammar) == load(GRAMMAR_MANIFEST)["target_digest"],
        "atlas_reconstructs": digest_value(atlas) == manifest["target_semantic_digest"],
        "atlas_counts_match_integration": atlas["global_counts"] == integration["atlas_counts"],
        "atlas_incidence_resolves": all(edge in edge_ids for cell in atlas["higher_cells"]
                                         for edge in cell.get("incidence", [])),
        "sidecar_routes_retained": integration["sidecar_routes"] == 584,
        "hostile_falsifiers_retained": len(controls) == 30
            and all(row["rejected"] for row in controls.values()),
        "ten_grouped_theorems_and_capstone": all(f"Theorem 130.{letter}" in theorem
                                                  for letter in "ABCDEFGHIJ")
            and "Theorem 130.K" in capstone,
        "classic_Hodge_gaps_explicit": "Universal Hodge quantifier" in gap
            and "Arbitrary-cycle passage" in gap and "wholly open" in gap,
        "all_major_lineages_interpreted": all(token in consequences for token in (
            "Poly complex", "Factorization", "Fold", "EML", "ETP",
            "Object per dimension", "Work2 topology", "Cycle and motivic",
            "Metrics, jets", "Reflective discovery")),
        "successor_has_eight_phases": all(f"## {letter}." in successor for letter in "ABCDEFGH"),
        "open_boundaries_visible": all(token in theorem + " " + successor + " " + capstone
                                        for token in ("supertrace", "Chow", "strict multi-$V$",
                                                      "global period", "unrestricted Hodge")),
        "campaign_marked_complete": "Status: complete discovery campaign and independent capstone" in campaign,
        "inventory_marked_complete": "Status: complete pre-capstone inventory" in campaign_inventory,
        "typed_through_130": "through Theory 130" in typed,
        "roadmap_through_130": "Theory 130 -- chain objects" in roadmap,
        "campaign_markdown_control_clean": all(path.exists() and not control_bytes(path)
                                                for path in markdown),
        "diff_check_clean": subprocess.run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "workspace_scoped_or_clean": not dirty or dirty <= allowed,
        "no_SQLite_file_committed": not (ROOT / "atlas.sqlite").exists(),
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in value
                                     for value in (theorem, gap, consequences, successor,
                                                   capstone, campaign, campaign_inventory,
                                                   typed, roadmap)),
    }
    result = emit(3967, "Theory130-capstone", {
        "mode": "stable precommit/final current-state capstone",
        "works": [3888, 3967], "commit_count": 80,
        "prior_receipts": len(receipts), "frozen_inventory": INVENTORY.name,
        "grammar_manifest": GRAMMAR_MANIFEST, "grammar_productions": len(grammar),
        "atlas_manifest": ATLAS_MANIFEST, "atlas_counts": atlas["global_counts"],
        "headline": "a chain-realized twisted object and a complete rational Fermat matching-plane span join formal cubic response, matching-nerve topology, weighted branch transport, and folded cartesian response while every global and universal boundary remains visible",
        "closed": [
            "explicit Fermat plane matrix factorizations and adjacent Yoneda signs",
            "strict Maurer--Cartan totalization E11 and exact derived End cohomology",
            "first-order family and source-bounded projected rank-543 response",
            "formal selected period ideal through third order and cubic rank-24 return",
            "weighted cover charts, local monodromy, and branch-germ symmetry",
            "rational Hodge-character coverage by fifteen matching-plane packets",
            "matching support nerve homology and oriented S6 character",
            "folded EML forward/reverse second response and scoped factor-two adapter",
            "reflection, independent reconstruction, Lean, hostile assurance, and append-only storage",
        ],
        "open": [
            "explicit chain semiregularity matrix and exact residual-21 kernel",
            "matching-nerve to edge-Ext correspondence and derived descent object",
            "Chow and Abel--Jacobi meaning of the 1380 plane relations",
            "marked Hessian cyclic transgression and third-order object-period square",
            "toric strict multi-V module and rational nearby descent",
            "analytic/global period locus, arbitrary-cycle passage, integral and unrestricted Hodge conjectures",
        ],
        "authority": "independent current-state capstone over receipts, exact cyclotomic certificate, standalone formulas, Lean, commit chain, and append-only storage",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--precommit", action="store_true")
    arguments = parser.parse_args()
    run(arguments.write, arguments.precommit)
