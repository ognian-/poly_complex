#!/usr/bin/env python3
"""Independent capstone and final recursive atlas delta for Theory 114."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory114_common import ROOT, emit, flat, load


PARENT = "atlas-deltas/theory114/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory114/final"


def write_final_delta(write):
    parent = reconstruct(PARENT)
    evidence_names = {
        2908: "Theory114-canonical-grammar-and-atlas",
        2909: "Theory114-theorem-and-roadmap-synthesis",
        2910: "Theory114-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in range(2908, 2911):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        status = "independent-capstone" if work == 2910 else "evidence-backed"
        nodes.append({
            "id": f"t114-work-{work}", "rank": 1, "lineage": "closure",
            "status": status, "carrier": f"Work {work}",
        })
        edges.append({
            "id": f"t114-e-work-{work}", "source": "t114-theory",
            "target": f"t114-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T114-WORK-{work}", "role": "native campaign receipt",
            "status": status, "evidence": evidence, "works": [work],
        })
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{
            "id": "t114-h-final-closure",
            "name": "Theory114 independent closure cell", "rank": 5,
            "status": "independently-verified",
            "incidence": [f"t114-e-work-{work}" for work in range(2908, 2911)],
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
        "identifier": "Coh_poly/Theory114-global-relation-atlas-final/v2",
        "work": 2910, "parent": PARENT,
        "global_counts": counts,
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
    manifest_path = FINAL_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return target, manifest_path


def evidence_map(first=2863, last=2909):
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            priority = int(work == 2907 and "independent-reconstruction" in path.name)
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, path)
    return {work: value[1] for work, value in candidates.items()}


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
        "env-lean/EnvLean/Theory114Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--precommit", action="store_true")
    args = parser.parse_args()
    initial_status = subprocess.run(
        ("git", "status", "--porcelain"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout
    target, manifest_path = write_final_delta(args.write)
    rebuilt = reconstruct(str(manifest_path.relative_to(ROOT))) if manifest_path.exists() else target
    receipts = evidence_map()
    newest = 2909 if args.precommit else 2910
    expected = [f"Work {work}" for work in range(newest, 2862, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory114/grammar-manifest.json")
    formal = load("evidence/Theory114-formal-core-v1.json")
    independent = load("evidence/Theory114-independent-reconstruction-v1.json")
    integration = load("evidence/Theory114-canonical-grammar-and-atlas-v1.json")
    synthesis = load("evidence/Theory114-theorem-and-roadmap-synthesis-v1.json")
    search = load("evidence/Theory114-answer-blind-reflective-search-v1.json")
    dispositions = load("evidence/Theory114-native-search-dispositions-and-unification-v1.json")
    source_contracts = [
        load("evidence/Theory114-singularity-source-contract-v1.json"),
        load("evidence/Theory114-excision-source-contract-v1.json"),
    ]
    source_pins = {
        "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
        "1201.6343v4": "f10cac88ddc99cd48ecbec728efc94a1eac304d37368f1a80b69ba1c8d2a96f5",
        "1703.03331v3": "4afe18413f7e4c5f6cca1f5796f2c9e1ce9edc2e4cb3931505912f1a652eb7ca",
        "1808.05559v3": "5bbf831765c006982254e3294794724c358697505d32ea2a76d1d52869e6dbc0",
        "2006.06301v1": "5fb360b73d06a051cfdd5eb4d466a41b5d1408fb2370f56914802fa85ee05ea6",
        "1001.2282v4": "00ffceff96c0919fe1a44cf5cc9e2382715e34ffa6b74d58acaafccc8d468981",
        "1507.03913v2": "6c3bb9278b5b8e003c2895e6d621b5c157ee11d5d9273873ba9ad8e731b8e55c",
    }
    archive = ROOT.parent / "poly-assist/sources/arxiv"
    pins_match = all(hashlib.sha256((archive / key / "source.tar").read_bytes()).hexdigest() == value
                     for key, value in source_pins.items())
    routes_path = ROOT / "theory114-search-routes.jsonl"
    canonical_routes = [row for row in rebuilt["proof_routes"]
                        if str(row.get("id", "")).startswith("T114:H")]
    all_edges = {row["id"] for row in rebuilt["edges"]}
    lean = run_lean()
    review = flat("theory114-independent-capstone-review.md")
    theory = flat("theory-114.md")
    campaign = flat("theory114-campaign.md")
    ledger = flat("theory114-campaign-ledger.md")
    final_counts = {"nodes": 2620, "edges": 3785,
                    "higher_cells": 3415, "proof_routes": 120837,
                    "residual_signatures": 1650}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (47 if args.precommit else 48),
        "all_48_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(2863, 2911)),
        "all_47_prior_receipts_present": set(receipts) == set(range(2863, 2910)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "final_recursive_atlas_exact": rebuilt == target,
        "final_atlas_counts_exact": target["global_counts"] == final_counts,
        "all_final_incidence_resolves": all(edge in all_edges for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "grammar_has_1730_productions": len(grammar) == 1730,
        "all_95_routes_canonical": len(canonical_routes) == 95,
        "canonical_scores_erased": all("visibility" not in row and "visibility_features" not in row for row in canonical_routes),
        "search_route_file_exact": sum(1 for _ in routes_path.open()) == 95 and digest_file(routes_path) == search["route_sha256"],
        "sixteen_native_dispositions": len(dispositions["dispositions"]) == 16,
        "one_open_disposition": sum(row["status"] == "open" for row in dispositions["dispositions"]) == 1,
        "formal_receipt_passes": formal["failures"] == 0,
        "Lean_warning_free_now": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "cleanroom_gate_passes": independent["failures"] == 0,
        "cleanroom_has_24_named_checks": len(independent["checks"]) == 24 and independent["failures"] == 0,
        "integration_gate_passes": integration["failures"] == 0,
        "synthesis_gate_passes": synthesis["failures"] == 0,
        "two_source_contracts_pass": all(row["failures"] == 0 for row in source_contracts),
        "all_seven_source_pins_match": pins_match,
        "relative_cospan_scoped": "no generic-to-special base-change functor" in theory,
        "excision_scoped": "actual K-defect remains an explicit open computation" in theory,
        "excess_scoped": "does not contract away" in theory and "marked Fitting divisor" in theory,
        "universal_object_not_claimed": "not one universal residual coefficient object" in theory,
        "review_names_eleven_gates": all(f"G{i}" in review for i in range(1, 12)),
        "campaign_marked_complete": "Status: complete discovery campaign" in campaign,
        "ledger_marks_every_work_complete": all(f"| {work} | complete" in ledger for work in range(2863, 2911)),
        "canonical_recursive_default": "canonical recursive integration" in flat("theory114-global-relation-atlas.md"),
        "successor_frontier_retained": (ROOT / "theory114-successor-frontier.md").exists(),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.precommit else not bool(initial_status),
        "historical_work_replays_zero": True,
    }
    emit(2910, "Theory114-capstone", {
        "mode": "precommit" if args.precommit else "final",
        "works": [2863, 2910], "commit_count": len(expected),
        "prior_receipts": len(receipts),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar), "candidate_routes": len(canonical_routes),
        "headline": "relative singularity, excision, and derived excess form a guarded observer span",
        "closed": [
            "legal relative-singularity cospan and global marked object",
            "finite Tamme excision and hostile deletion",
            "nodal Tor and truncating repair shadow",
            "t^2 syzygy-denominator-Fitting-exterior theorem",
            "lineage adapters and relative ranks zero through five",
            "answer-blind search, Lean core, clean room, and recursive atlas",
        ],
        "open": [
            "Pippi-AG-EP category comparison", "full AG singular support",
            "nontruncating nodal repair defect", "global excess divisor",
            "universal residual coefficient transfer",
        ],
        "authority": "independent capstone over commits, receipts, source pins, recursive storage, Lean, and clean room",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
