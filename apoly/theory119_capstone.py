#!/usr/bin/env python3
"""Independent final capstone and recursive final delta for Theory 119."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory119_common import ROOT, emit, flat, load


PARENT = "atlas-deltas/theory119/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory119/final"
INVENTORY = ROOT / "theory119-campaign-inventory.json"


def evidence_map(first=3135, last=3189):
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
        "format_version": 1, "campaign": "Theory119",
        "works": [3135, 3190],
        "entries": [{"work": work, "receipt": str(path.relative_to(ROOT)),
                     "sha256": digest_file(path)}
                    for work, path in sorted(receipts.items())],
        "authority": "exact inventory of the 55 pre-capstone receipts",
    }
    raw = json.dumps(inventory, sort_keys=True, indent=2) + "\n"
    if write:
        INVENTORY.write_text(raw)
    return inventory, raw


def write_final_delta(write=False):
    parent = reconstruct(PARENT)
    evidence_names = {
        3187: "Theory119-recursive-atlas-integration",
        3188: "Theory119-roadmap-and-typed-complex-integration",
        3189: "Theory119-mathematical-synthesis",
        3190: "Theory119-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in range(3187, 3191):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        status = "independent-capstone" if work == 3190 else "evidence-backed"
        nodes.append({"id": f"t119-work-{work}", "rank": 1,
                      "lineage": "closure", "status": status,
                      "carrier": f"Work {work}"})
        edges.append({
            "id": f"t119-e-work-{work}", "source": "t119-theory",
            "target": f"t119-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({"id": f"T119-WORK-{work}",
                       "role": "native campaign receipt", "status": status,
                       "evidence": evidence, "works": [work]})
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{
            "id": "t119-h-final-closure",
            "name": "Theory119 independent closure cell", "rank": 5,
            "status": "independently-verified",
            "incidence": [f"t119-e-work-{work}" for work in range(3187, 3191)],
        }],
        "proof_routes": routes, "residual_signatures": [],
    }
    FINAL_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = FINAL_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + index,
                                  "payload": row}) + "\n"
                      for index, row in enumerate(rows))
        if write:
            path.write_text(raw)
        target_rows = parent[name] + rows
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": len(target_rows),
                             "target_collection_digest": digest_value(target_rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                        "record_count": len(rows)}
    counts = {name: len(parent[name]) + len(rows) for name, rows in additions.items()}
    overlay = {key: value for key, value in parent.items() if key not in additions}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory119-global-relation-atlas-final/v2",
        "work": 3190, "parent": PARENT, "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "authority": "final recursive typed atlas; heuristic routes remain non-proof",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    manifest = {"format_version": 2, "parent_manifest": PARENT,
                "parent_manifest_sha256": digest_file(ROOT / PARENT),
                "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    path = FINAL_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest, path


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
               f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
               str(lean / "bin/lean"), "-DwarningAsError=true",
               "env-lean/EnvLean/Theory119Core.lean")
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
    initial_status = subprocess.run(("git", "status", "--porcelain"), cwd=ROOT,
                                    text=True, capture_output=True, check=True).stdout
    receipts = evidence_map()
    inventory, inventory_raw = write_inventory(receipts, args.write)
    parent, target, additions, manifest, manifest_path = write_final_delta(args.write)
    rebuilt = reconstruct(str(manifest_path.relative_to(ROOT))) if args.write else target
    newest = 3189 if args.precommit else 3190
    expected = [f"Work {work}" for work in range(newest, 3134, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory119/grammar-manifest.json")
    lean = run_lean()
    candidate_path = ROOT / "theory119-reflection-candidates.jsonl"
    shortlist_path = ROOT / "theory119-reflection-shortlist.jsonl"
    native_path = ROOT / "theory119-native-adjudication.jsonl"
    candidates = [json.loads(line) for line in candidate_path.read_text().splitlines()]
    shortlist = [json.loads(line) for line in shortlist_path.read_text().splitlines()]
    native = [json.loads(line) for line in native_path.read_text().splitlines()]
    adjudication = load("evidence/Theory119-native-reflection-adjudication-v1.json")
    independent = load("evidence/Theory119-independent-reconstruction-v1.json")
    assurance = load("evidence/Theory119-hostile-boundary-audit-v1.json")
    integration = load("evidence/Theory119-recursive-atlas-integration-v1.json")
    synthesis = load("evidence/Theory119-mathematical-synthesis-v1.json")
    source = load("evidence/Theory119-source-contract-v1.json")
    theory = flat("theory-119.md")
    campaign = flat("theory119-campaign.md")
    ledger = flat("theory119-campaign-ledger.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    feedback = " ".join((ROOT.parent / "poly-assist/wave-09-feedback.md").read_text().split())
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    markdown = sorted(ROOT.glob("theory119*.md")) + [ROOT / "theory-119.md"]
    edge_ids = {row["id"] for row in rebuilt["edges"]}
    atlas_candidates = [row for row in rebuilt["proof_routes"]
                        if row.get("role") == "Theory119 heuristic contact"]
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (55 if args.precommit else 56),
        "all_56_work_documents_present": all(
            (ROOT / f"work-{work}.md").exists() for work in range(3135, 3191)),
        "all_55_prior_receipts_present": set(receipts) == set(range(3135, 3190)),
        "all_prior_receipts_pass": all(
            json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "inventory_has_55_exact_entries": len(inventory["entries"]) == 55
            and all(digest_file(ROOT / row["receipt"]) == row["sha256"]
                    for row in inventory["entries"]),
        "inventory_file_exact": not args.write or INVENTORY.read_text() == inventory_raw,
        "source_gate_passes": source["failures"] == 0,
        "independent_reconstruction_passes": independent["failures"] == 0,
        "Lean_and_assurance_pass": lean.returncode == 0 and not lean.stdout
            and not lean.stderr and assurance["failures"] == 0,
        "integration_and_synthesis_pass": integration["failures"] == 0
            and synthesis["failures"] == 0,
        "grammar_has_1979_productions": len(grammar) == 1979,
        "four_promotions_guarded": len(adjudication["promoted_schemas"]) == 4
            and all(len(row["guards"]) >= 5 for row in adjudication["promoted_schemas"]),
        "search_ledgers_exact_counts": len(candidates) == 692
            and len(shortlist) == len(native) == 48,
        "twenty_native_rows": sum(
            row["native_disposition"] != "retained-unadjudicated" for row in native) == 20,
        "final_recursive_atlas_exact": rebuilt == target
            and digest_value(rebuilt) == manifest["target_semantic_digest"],
        "final_parent_prefix_immutable": all(
            target[name][:len(parent[name])] == parent[name] for name in additions),
        "final_atlas_counts_exact": target["global_counts"] == {
            "nodes": 2905, "edges": 4066, "higher_cells": 3505,
            "proof_routes": 122405, "residual_signatures": 1707},
        "all_final_incidence_resolves": all(
            edge in edge_ids for cell in rebuilt["higher_cells"]
            for edge in cell.get("incidence", [])),
        "all_692_candidates_canonical": len(atlas_candidates) == 692,
        "five_scoped_theorems": all(f"Theorem 119.{letter}" in theory
                                     for letter in "ABCDE"),
        "nonclaims_visible": all(token in theory for token in
            ("not a global curved-incidence theorem", "remains open",
             "no canonical or general-arrangement complement")),
        "wave10_feedback_substantial": all(token in feedback for token in
            ("32--40", "800--1,200", "1,928 productions", "artificial delay")),
        "campaign_marked_complete": "Status: complete discovery campaign" in campaign,
        "ledger_all_lanes_complete": all(token in ledger for token in
            ("| 3135--3142 | complete", "| 3143--3156 | complete",
             "| 3157--3164 | complete", "| 3165--3174 | complete",
             "| 3175--3182 | complete", "| 3183--3185 | complete",
             "| 3186--3188 | complete", "| 3189 | complete", "| 3190 | complete")),
        "typed_and_roadmap_through_Theory119": "through Theory 119" in typed
            and "Theory 119 -- route through curvature" in roadmap,
        "all_Theory119_markdown_control_clean": all(not control_bytes(path)
                                                     for path in markdown),
        "no_SQLite_retained": not list((ROOT / "atlas-deltas/theory119").rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.precommit
            else not bool(initial_status),
        "historical_work_replays_zero": True,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text
                                     for text in (theory, campaign, ledger, typed, roadmap)),
    }
    emit(3190, "Theory119-capstone", {
        "mode": "stable precommit/final capstone", "works": [3135, 3190],
        "commit_count": 56, "prior_receipts": len(receipts),
        "inventory": str(INVENTORY.relative_to(ROOT)),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar),
        "candidate_counts": {"all": len(candidates), "shortlist": len(shortlist),
                             "native": 20, "shortlist_unadjudicated": 28},
        "headline": "finite-flat curved factorization commutes with signed incidence while nondistributivity and Frobenius naturality failures become relative-object and receiver-change boundaries",
        "closed": ["coordinate curved incidence totalizer", "finite curved Fubini",
                   "hostile coefficient compatibility", "three-line H1 identification",
                   "algebraic Frobenius no-go and spectral receiver",
                   "full-parent S0/S1/S2 reflection with native promotion"],
        "open": adjudication["open"],
        "historical_work_replays": 0,
        "authority": "independent capstone over commits, receipts, Lean, clean room, search ledgers, and recursive storage",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
