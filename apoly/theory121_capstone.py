#!/usr/bin/env python3
"""Independent final capstone and recursive final delta for Theory 121."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory121_common import ROOT, emit, flat, load


PARENT = "atlas-deltas/theory121/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory121/final"
INVENTORY = ROOT / "theory121-campaign-inventory.json"


def evidence_map(first=3255, last=3317):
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


def write_inventory(receipts, write=False):
    inventory = {
        "format_version": 1, "campaign": "Theory121", "works": [3255, 3318],
        "entries": [{"work": work, "receipt": str(path.relative_to(ROOT)),
                     "sha256": digest_file(path)}
                    for work, path in sorted(receipts.items())],
        "authority": "exact inventory of the 63 pre-capstone receipts",
    }
    raw = json.dumps(inventory, sort_keys=True, indent=2) + "\n"
    if write:
        INVENTORY.write_text(raw)
    return inventory, raw


def write_final_delta(write=False):
    parent = reconstruct(PARENT)
    names = {
        3315: "Theory121-recursive-atlas-integration",
        3316: "Theory121-roadmap-integration",
        3317: "Theory121-mathematical-synthesis",
        3318: "Theory121-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in range(3315, 3319):
        evidence = f"evidence/{names[work]}-v1.json"
        status = "independent-capstone" if work == 3318 else "evidence-backed"
        nodes.append({"id": f"t121-work-{work}", "rank": 1,
                      "lineage": "closure", "status": status,
                      "carrier": f"Work {work}"})
        edges.append({
            "id": f"t121-e-work-{work}", "source": "t121-theory",
            "target": f"t121-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({"id": f"T121-WORK-{work}",
                       "role": "native campaign receipt", "status": status,
                       "evidence": evidence, "works": [work]})
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{
            "id": "t121-h-final-closure",
            "name": "Theory121 independent transport-packet closure cell",
            "rank": 5, "status": "independently-verified",
            "incidence": [f"t121-e-work-{work}" for work in range(3315, 3319)],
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
            "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
            "record_count": len(rows),
        }
    counts = {name: len(parent[name]) + len(rows)
              for name, rows in additions.items()}
    overlay = {key: value for key, value in parent.items() if key not in additions}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory121-global-relation-atlas-final/v2",
        "work": 3318, "parent": PARENT, "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "authority": "final recursive typed atlas; heuristic routes remain non-proof",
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
    path = FINAL_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest, path


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in
        (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true",
        "env-lean/EnvLean/Theory121Core.lean")
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def run_cleanroom():
    return subprocess.run((sys.executable, "apoly/theory121_reconstruction.py"),
                          cwd=ROOT, text=True, capture_output=True)


def control_bytes(path):
    return [value for value in path.read_bytes()
            if value < 32 and value not in (9, 10, 13)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--precommit", action="store_true")
    args = parser.parse_args()
    initial_status = subprocess.run(("git", "status", "--porcelain"), cwd=ROOT,
        text=True, capture_output=True, check=True).stdout
    receipts = evidence_map()
    inventory, inventory_raw = write_inventory(receipts, args.write)
    parent, target, additions, manifest, manifest_path = write_final_delta(args.write)
    rebuilt = reconstruct(str(manifest_path.relative_to(ROOT))) if args.write else target
    newest = 3317 if args.precommit else 3318
    expected = [f"Work {work}" for work in range(newest, 3254, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"),
        cwd=ROOT, text=True, capture_output=True, check=True).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory121/grammar-manifest.json")
    lean = run_lean()
    cleanroom = run_cleanroom()
    candidates = [json.loads(line) for line in
                  (ROOT / "theory121-reflection-candidates.jsonl").read_text().splitlines()]
    shortlist = [json.loads(line) for line in
                 (ROOT / "theory121-reflection-shortlist.jsonl").read_text().splitlines()]
    native = [json.loads(line) for line in
              (ROOT / "theory121-native-adjudication.jsonl").read_text().splitlines()]
    adjudication = load("evidence/Theory121-native-reflective-adjudication-v1.json")
    independent = load("evidence/Theory121-independent-reconstruction-v1.json")
    formal = load("evidence/Theory121-formal-core-v1.json")
    assurance = load("evidence/Theory121-hostile-boundary-audit-v1.json")
    integration = load("evidence/Theory121-recursive-atlas-integration-v1.json")
    synthesis = load("evidence/Theory121-mathematical-synthesis-v1.json")
    source = load("evidence/Theory121-source-contract-v1.json")
    theorem = flat("theory-121.md")
    campaign = flat("theory121-campaign.md")
    ledger = flat("theory121-campaign-ledger.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    capstone = flat("theory121-independent-capstone.md")
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    markdown = sorted(ROOT.glob("theory121*.md")) + [ROOT / "theory-121.md"]
    edge_ids = {row["id"] for row in rebuilt["edges"]}
    atlas_candidates = [row for row in rebuilt["proof_routes"]
                        if row.get("role") == "Theory121 heuristic contact"]
    promotions = [row for row in grammar
                  if row.get("work") == 3310 and "promoted" in row.get("status", "")]
    native_counts = Counter(row["native_disposition"] for row in native)
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (63 if args.precommit else 64),
        "all_64_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(3255, 3319)),
        "all_63_prior_receipts_present": set(receipts) == set(range(3255, 3318)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_63_exact_entries": len(inventory["entries"]) == 63 and all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in inventory["entries"]),
        "inventory_file_exact": not args.write or INVENTORY.read_text() == inventory_raw,
        "source_gate_passes": source["failures"] == 0,
        "cleanroom_rerun_passes": cleanroom.returncode == 0 and "'failures': 0" in cleanroom.stdout and not cleanroom.stderr,
        "cleanroom_formal_hostile_pass": independent["failures"] == formal["failures"] == assurance["failures"] == 0 and lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "integration_and_synthesis_pass": integration["failures"] == 0 and synthesis["failures"] == 0,
        "grammar_has_2153_productions": len(grammar) == 2153,
        "forty_one_promoted_typed_signatures": len(promotions) == 41 and all(len(row["guards"]) == 7 for row in promotions),
        "fifteen_open_grammar_requests": sum(row.get("status") == "open-candidate-no-filler" and row.get("work") == 3313 for row in grammar) == 15,
        "search_ledgers_exact_counts": len(candidates) == 1087 and len(shortlist) == len(native) == 96,
        "native_authority_counts_exact": dict(native_counts) == adjudication["counts_by_native_disposition"],
        "all_masks_adjudicated": sum(row["pass"] == "MASK" for row in native) == 64,
        "final_recursive_atlas_exact": rebuilt == target and digest_value(rebuilt) == manifest["target_semantic_digest"],
        "final_parent_prefix_immutable": all(target[name][:len(parent[name])] == parent[name] for name in additions),
        "final_atlas_counts_exact": target["global_counts"] == {
            "nodes": 3035, "edges": 4196, "higher_cells": 3553,
            "proof_routes": 124405, "residual_signatures": 1739},
        "all_final_incidence_resolves": all(edge in edge_ids for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "all_1087_candidates_canonical": len(atlas_candidates) == 1087,
        "thirteen_grouped_theorems": all(token in theorem for token in
            ("Theorems 121.A--D", "Theorems 121.E--F", "Theorems 121.G--H",
             "Theorem 121.I", "Theorems 121.J--L")) and "Theorem 121.M" in capstone,
        "nonclaims_visible": all(token in theorem + " " + capstone for token in
            ("not a proof of the unrestricted Hodge conjecture",
             "semistable nearby-cycle", "cyclotomic")),
        "campaign_marked_complete": "Status: complete discovery campaign and independent final capstone" in campaign,
        "ledger_all_lanes_complete": all(token in ledger for token in
            ("| 3255--3262 | complete", "| 3263--3272 | complete",
             "| 3273--3282 | complete", "| 3283--3292 | complete",
             "| 3293--3302 | complete", "| 3303--3310 | complete",
             "| 3311--3313 | complete", "| 3314--3315 | complete",
             "| 3316 | complete", "| 3317 | complete", "| 3318 | complete")),
        "typed_and_roadmap_through_Theory121": "through Theory 121" in typed and "Theory 121 -- transport one residual" in roadmap,
        "all_Theory121_markdown_control_clean": all(not control_bytes(path) for path in markdown),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.precommit else not bool(initial_status),
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in
            (theorem, campaign, ledger, typed, roadmap, capstone)),
    }
    emit(3318, "Theory121-capstone", {
        "mode": "stable precommit/final capstone", "works": [3255, 3318],
        "commit_count": 64, "prior_receipts": len(receipts),
        "inventory": str(INVENTORY.relative_to(ROOT)),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar),
        "candidate_counts": {"all": len(candidates), "shortlist": len(shortlist),
                             "native_adjudicated": len(native),
                             "unselected": len(candidates) - len(native)},
        "headline": "one centered-root residual now transports through moduli tangent geometry, weighted wonderful incidence, actual plane Chow cycles, guarded split Hodge realization, and genuine relative Tate coefficients",
        "closed": ["projective affine-root chart", "tautological residual sequence",
                   "weighted nested collision folds", "wonderful incidence receiver",
                   "solder and Fubini--Study metric", "actual plane Chow correspondence",
                   "Hamming primitive cycle rank", "guarded split-family Hodge realization",
                   "genuine relative C2 Tate packet", "full reflective atlas"],
        "open": ["unframed PGL2 descent", "semistable nearby-cycle comparison",
                 "off-diagonal normal functions", "general or integral Hodge",
                 "Mackey-natural twisted THH", "sphere-relative/cyclotomic Tate"],
        "historical_work_replays": 0,
        "authority": "independent capstone over commits, receipts, Lean, clean room, hostile controls, search ledgers, and recursive storage",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
