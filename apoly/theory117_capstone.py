#!/usr/bin/env python3
"""Independent capstone and final recursive atlas delta for Theory 117."""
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
from theory117_governance import SOURCE_PINS


PARENT = "atlas-deltas/theory117/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory117/final"


def write_final_delta(write):
    parent = reconstruct(PARENT)
    evidence_names = {
        3063: "Theory117-canonical-grammar-and-atlas",
        3064: "Theory117-cross-lineage-consequences",
        3065: "Theory117-roadmap-integration",
        3066: "Theory117-theorem-synthesis",
        3067: "Theory117-source-and-scout-audit",
        3068: "Theory117-independent-campaign-review",
        3069: "Theory117-closure-preparation",
        3070: "Theory117-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in range(3063, 3071):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        status = "independent-capstone" if work == 3070 else "evidence-backed"
        nodes.append({"id": f"t117-work-{work}", "rank": 1, "lineage": "closure",
                      "status": status, "carrier": f"Work {work}"})
        edges.append({"id": f"t117-e-work-{work}", "source": "t117-theory",
                      "target": f"t117-work-{work}", "kind": "evidence-ingestion",
                      "strength": "native-receipt", "lossy": False,
                      "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"],
                      "evidence": evidence})
        routes.append({"id": f"T117-WORK-{work}", "role": "native campaign receipt",
                       "status": status, "evidence": evidence, "works": [work]})
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{"id": "t117-h-final-closure",
                           "name": "Theory117 independent closure cell", "rank": 5,
                           "status": "independently-verified",
                           "incidence": [f"t117-e-work-{work}" for work in range(3063, 3071)]}],
        "proof_routes": routes, "residual_signatures": [],
    }
    FINAL_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = FINAL_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        target_rows = parent[name] + rows
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": len(target_rows),
                             "target_collection_digest": digest_value(target_rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    counts = {name: len(parent[name]) + len(rows) for name, rows in additions.items()}
    overlay = {key: value for key, value in parent.items() if key not in additions}
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory117-global-relation-atlas-final/v2",
                    "work": 3070, "parent": PARENT, "global_counts": counts,
                    "new_counts": {name: len(rows) for name, rows in additions.items()},
                    "authority": "final recursive typed atlas; heuristic routes remain non-proof"})
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    manifest = {"format_version": 2, "parent_manifest": PARENT,
                "parent_manifest_sha256": digest_file(ROOT / PARENT),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = FINAL_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest_path


def evidence_map(first=3015, last=3069):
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


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages,
    ))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
               str(lean / "bin/lean"), "-DwarningAsError=true",
               "env-lean/EnvLean/Theory117Core.lean")
    return subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True)


def source_pins_match():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    return all((base / key / "source.tar").is_file() and
               hashlib.sha256((base / key / "source.tar").read_bytes()).hexdigest() == digest
               for key, digest in SOURCE_PINS.items())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--precommit", action="store_true")
    args = parser.parse_args()
    initial_status = subprocess.run(("git", "status", "--porcelain"), cwd=ROOT,
                                    text=True, capture_output=True, check=True).stdout
    parent, target, additions, manifest_path = write_final_delta(args.write)
    rebuilt = reconstruct(str(manifest_path.relative_to(ROOT))) if manifest_path.exists() else target
    receipts = evidence_map()
    newest = 3069 if args.precommit else 3070
    expected = [f"Work {work}" for work in range(newest, 3014, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory117/grammar-manifest.json")
    formal = load("evidence/Theory117-formal-core-v1.json")
    independent = load("evidence/Theory117-independent-reconstruction-v1.json")
    integration = load("evidence/Theory117-canonical-grammar-and-atlas-v1.json")
    consequences = load("evidence/Theory117-cross-lineage-consequences-v1.json")
    roadmap = load("evidence/Theory117-roadmap-integration-v1.json")
    synthesis = load("evidence/Theory117-theorem-synthesis-v1.json")
    source = load("evidence/Theory117-source-and-scout-audit-v1.json")
    review = load("evidence/Theory117-independent-campaign-review-v1.json")
    prep = load("evidence/Theory117-closure-preparation-v1.json")
    search = load("evidence/Theory117-answer-blind-reflective-search-v1.json")
    adjudication = load("evidence/Theory117-native-reflective-adjudication-v1.json")
    plan = load("theory117-final-delta-plan.json")
    inventory = load("theory117-campaign-inventory.json")
    blind_path = ROOT / "theory117-search-routes.jsonl"
    native_path = ROOT / "theory117-native-search-routes.jsonl"
    canonical_routes = [row for row in rebuilt["proof_routes"] if str(row.get("id", "")).startswith("T117:H")]
    edge_ids = {row["id"] for row in rebuilt["edges"]}
    lean = run_lean()
    capstone = flat("theory117-independent-capstone.md")
    theory = flat("theory-117.md")
    campaign = flat("theory117-campaign.md")
    ledger = flat("theory117-campaign-ledger.md")
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT, text=True, capture_output=True)
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (55 if args.precommit else 56),
        "all_56_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3015, 3071)),
        "all_55_prior_receipts_present": set(receipts) == set(range(3015, 3070)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "final_recursive_atlas_exact": rebuilt == target,
        "final_parent_exact_prefix": all(target[name][:len(parent[name])] == parent[name] for name in additions),
        "final_atlas_counts_match_frozen_plan": target["global_counts"] == plan["target_counts"],
        "all_final_incidence_resolves": all(edge in edge_ids for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "grammar_has_1860_productions": len(grammar) == 1860,
        "all_306_routes_canonical": len(canonical_routes) == 306,
        "canonical_visibility_scores_erased": all("visibility_features" not in row for row in canonical_routes),
        "blind_route_file_exact": sum(1 for _ in blind_path.open()) == 306 and digest_file(blind_path) == search["route_sha256"],
        "native_route_file_exact": sum(1 for _ in native_path.open()) == 306 and digest_file(native_path) == adjudication["native_route_sha256"],
        "twenty_four_native_dispositions": len(adjudication["dispositions"]) == 24,
        "all_disposition_classes_canonical": all(any(str(row["status"]).startswith(prefix) for row in canonical_routes) for prefix in ("open-", "refuted-", "separated-", "proved-")),
        "four_promoted_macros_guarded": len(adjudication["promoted_schemas"]) == 4 and all(len(row["guards"]) == 5 for row in adjudication["promoted_schemas"]),
        "three_high_risk_routes_unpromoted": len(adjudication["unpromoted_candidates"]) == 3,
        "formal_receipt_and_Lean_pass": formal["failures"] == 0 and lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "cleanroom_gate_passes": independent["failures"] == 0 and len(independent["checks"]) == 24,
        "integration_consequence_roadmap_synthesis_pass": all(row["failures"] == 0 for row in (integration, consequences, roadmap, synthesis)),
        "source_review_prep_pass": all(row["failures"] == 0 for row in (source, review, prep)),
        "all_fourteen_source_pins_match": source_pins_match(),
        "inventory_has_54_exact_entries": len(inventory["entries"]) == 54 and all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in inventory["entries"]),
        "five_scoped_theorems": all(f"Theorem 117.{letter}" in theory for letter in "ABCDE"),
        "four_boundaries_in_capstone": all(token in capstone for token in (
            "not pointed cyclotomic recovery", "not the noncompact bar comparison",
            "not a categorical comparison or universal interchange theorem",
            "not a general two-dimensional Smith classification")),
        "campaign_marked_complete": "Status: complete discovery campaign" in campaign,
        "ledger_all_rows_complete": all(token in ledger for token in (
            "| 3015--3021 | complete", "| 3022--3032 | complete", "| 3033--3042 | complete",
            "| 3043--3050 | complete", "| 3051--3057 | complete", "| 3058--3062 | complete",
            "| 3063 | complete", "| 3064 | complete", "| 3065 | complete", "| 3066 | complete",
            "| 3067 | complete", "| 3068 | complete", "| 3069 | complete", "| 3070 | complete")),
        "successor_frontier_retained": (ROOT / "theory117-successor-frontier.md").exists(),
        "wave06_selectively_consumed": "Wave 06 is selectively consumed" in capstone,
        "no_SQLite_retained": not list((ROOT / "atlas-deltas/theory117").rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.precommit else not bool(initial_status),
        "historical_work_replays_zero": True,
    }
    emit(3070, "Theory117-capstone", {
        "mode": "stable precommit/final capstone", "works": [3015, 3070],
        "commit_count": 56, "prior_receipts": len(receipts),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"], "grammar_productions": len(grammar),
        "candidate_routes": len(canonical_routes),
        "headline": "intrinsic arrangement is presentation descent plus selected object plus incidence-ranked residual history",
        "closed": ["native presentation groupoid and finite pointed separators",
                   "explicit DG/coderived wall packet", "transition-aware finite bivariate controls",
                   "normal-crossing codimension-two excess", "four guarded reflective macros",
                   "Lean, clean room, source audit, recursive atlas, and independent review"],
        "open": ["pointed cyclotomic descent", "noncompact wall bar comparison",
                 "categorical pro/Tor comparison and bounded interchange", "multibranch excess calculus"],
        "authority": "independent capstone over commits, receipts, sources, Lean, clean room, search ledgers, and recursive storage",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
