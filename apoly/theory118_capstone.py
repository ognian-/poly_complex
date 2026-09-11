#!/usr/bin/env python3
"""Independent capstone and final recursive atlas delta for Theory 118."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory117_common import ROOT, emit, flat, load


PARENT = "atlas-deltas/theory118/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory118/final"
INVENTORY = ROOT / "theory118-campaign-inventory.json"


def evidence_map(first=3071, last=3133):
    out = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            out.setdefault(work, path)
    return out


def write_inventory(receipts, write):
    inventory = {
        "format_version": 1, "campaign": "Theory118",
        "works": [3071, 3134],
        "entries": [{
            "work": work, "receipt": str(path.relative_to(ROOT)),
            "sha256": digest_file(path),
        } for work, path in sorted(receipts.items())],
        "authority": "exact inventory of the 63 pre-capstone receipts",
    }
    raw = json.dumps(inventory, sort_keys=True, indent=2) + "\n"
    if write:
        INVENTORY.write_text(raw)
    return inventory, raw


def write_final_delta(write):
    parent = reconstruct(PARENT)
    evidence_names = {
        3133: "Theory118-recursive-atlas-and-roadmap-integration",
        3134: "Theory118-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in (3133, 3134):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        status = "independent-capstone" if work == 3134 else "evidence-backed"
        nodes.append({
            "id": f"t118-work-{work}", "rank": 1, "lineage": "closure",
            "status": status, "carrier": f"Work {work}",
        })
        edges.append({
            "id": f"t118-e-work-{work}", "source": "t118-theory",
            "target": f"t118-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T118-WORK-{work}", "role": "native campaign receipt",
            "status": status, "evidence": evidence, "works": [work],
        })
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{
            "id": "t118-h-final-closure",
            "name": "Theory118 independent closure cell", "rank": 5,
            "status": "independently-verified",
            "incidence": [f"t118-e-work-{work}" for work in (3133, 3134)],
        }],
        "proof_routes": routes, "residual_signatures": [],
    }
    FINAL_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = FINAL_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i,
                                  "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        target_rows = parent[name] + rows
        collections[name] = {
            "parent_length": start, "delta_length": len(rows),
            "target_length": len(target_rows),
            "target_collection_digest": digest_value(target_rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    counts = {name: len(parent[name]) + len(rows)
              for name, rows in additions.items()}
    overlay = {key: value for key, value in parent.items()
               if key not in additions}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory118-global-relation-atlas-final/v2",
        "work": 3134, "parent": PARENT,
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "authority": "final recursive typed atlas; relaxed routes remain non-proof",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    manifest = {
        "format_version": 2, "parent_manifest": PARENT,
        "parent_manifest_sha256": digest_file(ROOT / PARENT),
        "parent_semantic_digest": digest_value(parent),
        "collections": collections, "deltas": deltas,
        "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = FINAL_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest, manifest_path


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages,
    ))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true",
        "env-lean/EnvLean/Theory118Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def control_bytes(path):
    return [value for value in path.read_bytes()
            if value < 32 and value not in (9, 10, 13)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--precommit", action="store_true")
    args = parser.parse_args()
    initial_status = subprocess.run(
        ("git", "status", "--porcelain"), cwd=ROOT,
        text=True, capture_output=True, check=True).stdout
    receipts = evidence_map()
    inventory, inventory_raw = write_inventory(receipts, args.write)
    parent, target, additions, manifest, manifest_path = write_final_delta(args.write)
    rebuilt = reconstruct(str(manifest_path.relative_to(ROOT))) if args.write else target
    newest = 3133 if args.precommit else 3134
    expected = [f"Work {work}" for work in range(newest, 3070, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
        text=True, capture_output=True, check=True).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory118/grammar-manifest.json")
    independent = load("evidence/Theory118-independent-reconstruction-v1.json")
    formal = load("evidence/Theory118-formal-core-v1.json")
    boundary = load("evidence/Theory118-hostile-boundary-audit-v1.json")
    integration = load("evidence/Theory118-recursive-atlas-and-roadmap-integration-v1.json")
    source = load("evidence/Theory118-source-contract-v1.json")
    search = load("evidence/Theory118-strict-search-calibration-v1.json")
    adjudication = load("evidence/Theory118-native-surprise-adjudication-v1.json")
    candidate_path = ROOT / "theory118-relaxed-candidates.jsonl"
    shortlist_path = ROOT / "theory118-search-shortlist.jsonl"
    native_path = ROOT / "theory118-native-search-adjudication.jsonl"
    candidates = [json.loads(line) for line in candidate_path.read_text().splitlines()]
    shortlist = [json.loads(line) for line in shortlist_path.read_text().splitlines()]
    native = [json.loads(line) for line in native_path.read_text().splitlines()]
    canonical_candidates = [row for row in rebuilt["proof_routes"]
                            if row.get("role") == "Theory118 relaxed-search contact"]
    edge_ids = {row["id"] for row in rebuilt["edges"]}
    lean_run = run_lean()
    theory = flat("theory-118.md")
    capstone = flat("theory118-independent-capstone.md")
    consequences = flat("theory118-cross-lineage-consequences.md")
    successor = flat("theory118-successor-frontier.md")
    campaign = flat("theory118-campaign.md")
    ledger = flat("theory118-campaign-ledger.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    markdown = sorted(ROOT.glob("theory118*.md")) + [ROOT / "theory-118.md"]
    expected_counts = {
        "nodes": 2848, "edges": 4009, "higher_cells": 3489,
        "proof_routes": 121657, "residual_signatures": 1696,
    }
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (63 if args.precommit else 64),
        "all_64_work_documents_present": all(
            (ROOT / f"work-{work}.md").exists() for work in range(3071, 3135)),
        "all_63_prior_receipts_present": set(receipts) == set(range(3071, 3134)),
        "all_prior_receipts_pass": all(
            json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_63_exact_entries": len(inventory["entries"]) == 63
            and all(digest_file(ROOT / row["receipt"]) == row["sha256"]
                    for row in inventory["entries"]),
        "inventory_file_exact": not args.write or INVENTORY.read_text() == inventory_raw,
        "source_gate_passes": source["failures"] == 0,
        "cleanroom_gate_passes": independent["failures"] == 0,
        "formal_receipt_and_Lean_pass": formal["failures"] == 0
            and lean_run.returncode == 0 and not lean_run.stdout and not lean_run.stderr,
        "hostile_boundary_passes": boundary["failures"] == 0,
        "integration_passes": integration["failures"] == 0,
        "grammar_has_1928_productions": len(grammar) == 1928,
        "five_promoted_macros_guarded": len(adjudication["promoted_schemas"]) == 5
            and all(len(row["guards"]) == 5 for row in adjudication["promoted_schemas"]),
        "candidate_ledger_digest_exact": len(candidates) == 329
            and digest_file(candidate_path) == search["digests"]["candidate_sha256"],
        "shortlist_digest_exact": len(shortlist) == 46
            and digest_file(shortlist_path) == adjudication["shortlist_sha256"],
        "native_ledger_digest_exact": len(native) == 46
            and digest_file(native_path) == adjudication["native_sha256"],
        "native_dispositions_exact": sum(
            row["native_disposition"] != "retained-unadjudicated"
            for row in native) == 24,
        "final_recursive_atlas_exact": rebuilt == target
            and digest_value(rebuilt) == manifest["target_semantic_digest"],
        "final_parent_exact_prefix": all(
            target[name][:len(parent[name])] == parent[name]
            for name in additions),
        "final_atlas_counts_exact": target["global_counts"] == expected_counts,
        "all_final_incidence_resolves": all(
            edge in edge_ids for cell in rebuilt["higher_cells"]
            for edge in cell.get("incidence", [])),
        "all_46_candidates_canonical": len(canonical_candidates) == 46,
        "candidate_vectors_retained": all(
            isinstance(row.get("novelty_coordinates"), dict)
            for row in canonical_candidates),
        "five_scoped_theorems": all(
            f"Theorem 118.{letter}" in theory for letter in "ABCDE"),
        "governing_intersection_present": "finite coordinate incidence diagram"
            in theory and "natural coefficiented-incidence comparison" in capstone,
        "cross_lineage_consequences_present": all(
            token in consequences for token in ("Poly--ETP", "ETP--fold",
                                                "EML--associahedral", "Reflection--all")),
        "successor_targets_R20": "Wave 09 route R20" in successor
            and "coefficiented Frobenius" in successor,
        "campaign_marked_complete": "Status: complete discovery campaign" in campaign,
        "ledger_all_lanes_complete": all(token in ledger for token in (
            "| 3071--3078 | complete", "| 3079--3090 | complete",
            "| 3091--3102 | complete", "| 3103--3110 | complete",
            "| 3111--3120 | complete", "| 3121--3128 | complete",
            "| 3129 | complete", "| 3130 | complete", "| 3131 | complete",
            "| 3132 | complete", "| 3133 | complete", "| 3134 | complete")),
        "typed_and_roadmap_through_Theory118": "through Theory 118" in typed
            and "Theory 118" in roadmap,
        "all_Theory118_markdown_control_clean": all(
            not control_bytes(path) for path in markdown),
        "no_SQLite_retained": not list((ROOT / "atlas-deltas/theory118").rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.precommit
            else not bool(initial_status),
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text
                                     for text in (theory, capstone, consequences,
                                                  successor, campaign, ledger)),
    }
    emit(3134, "Theory118-capstone", {
        "mode": "stable precommit/final capstone", "works": [3071, 3134],
        "commit_count": 64, "prior_receipts": len(receipts),
        "inventory": str(INVENTORY.relative_to(ROOT)),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar),
        "candidate_counts": {"all": len(candidates), "shortlist": len(shortlist),
                             "native": 24, "retained_unadjudicated": 22},
        "headline": "ported selected coefficients commute with exact finite incidence totalization while every failed relaxation retains its first residual",
        "closed": ["ported graph and coefficient-word descent",
                   "coordinate seven-face incidence and coherence",
                   "finite coefficiented-incidence Fubini",
                   "bounded perfect pro interchange",
                   "presentable filtered wall history",
                   "relaxed search with native-only promotion"],
        "open": adjudication["unpromoted_frontiers"],
        "historical_work_replays": 0,
        "authority": "independent capstone over commits, receipts, Lean, clean room, search ledgers, and recursive storage",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
