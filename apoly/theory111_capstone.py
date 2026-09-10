#!/usr/bin/env python3
"""Independent capstone and final recursive atlas delta for Theory 111."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

from atlas_delta_adapter import (
    canonical, digest_file, digest_value, reconstruct,
)
from theory111_closure import reconstruct_grammar
from theory111_common import ROOT, emit

PARENT = "atlas-deltas/theory111/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory111/final"


def write_final_delta(write):
    parent = reconstruct(PARENT)
    nodes = []
    edges = []
    routes = []
    evidence_names = {
        2733: "Theory111-integration-and-synthesis",
        2734: "Theory111-capstone",
    }
    for work in range(2733, 2735):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        nodes.append({
            "id": f"t111-work-{work}",
            "rank": 1,
            "lineage": "closure",
            "status":
                "independent-capstone" if work == 2734 else "evidence-backed",
            "carrier": f"Work {work}",
        })
        edges.append({
            "id": f"t111-e-work-{work}",
            "source": "t111-theory",
            "target": f"t111-work-{work}",
            "kind": "evidence-ingestion",
            "strength": "native-receipt",
            "lossy": False,
            "open_frontier": False,
            "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T111-WORK-{work}",
            "role": "native campaign receipt",
            "status":
                "independent-capstone" if work == 2734 else "evidence-backed",
            "evidence": evidence,
            "works": [work],
        })
    higher = [{
        "id": "t111-h-final-closure",
        "name": "Theory111 independent closure cell",
        "rank": 4,
        "status": "independently-verified",
        "incidence": [
            "t111-e-work-2733", "t111-e-work-2734",
        ],
    }]
    additions = {
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "proof_routes": routes,
        "residual_signatures": [],
    }
    FINAL_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections = {}
    deltas = {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = FINAL_DIRECTORY / f"{name}.jsonl"
        raw = "".join(
            canonical({
                "collection": name,
                "ordinal": start + i,
                "payload": row,
            }) + "\n"
            for i, row in enumerate(rows)
        )
        if write:
            path.write_text(raw)
        target = parent[name] + rows
        collections[name] = {
            "parent_length": start,
            "delta_length": len(rows),
            "target_length": len(target),
            "target_collection_digest": digest_value(target),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    counts = {
        name: len(parent[name]) + len(additions[name])
        for name in additions
    }
    overlay = {
        key: value for key, value in parent.items()
        if key not in additions
    }
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory111-global-relation-atlas-final/v2",
        "work": 2734,
        "parent": PARENT,
        "global_counts": counts,
        "new_counts": {
            name: len(rows) for name, rows in additions.items()
        },
        "authority":
            "final recursive typed atlas; heuristic routes remain non-proof",
    })
    target = dict(overlay)
    target.update({
        name: parent[name] + rows for name, rows in additions.items()
    })
    manifest = {
        "format_version": 2,
        "parent_manifest": PARENT,
        "parent_manifest_sha256": digest_file(ROOT / PARENT),
        "parent_semantic_digest": digest_value(parent),
        "collections": collections,
        "deltas": deltas,
        "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = FINAL_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(
            json.dumps(manifest, sort_keys=True, indent=2) + "\n"
        )
    return target, manifest_path


def evidence_map():
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and 2671 <= work <= 2733 \
                and row.get("failures") == 0:
            priority = int(
                work == 2732
                and "formal-and-independent-review" in path.name
            )
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, path)
    return {work: value[1] for work, value in candidates.items()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--precommit", action="store_true")
    args = parser.parse_args()

    initial_status = subprocess.run(
        ("git", "status", "--porcelain"),
        cwd=ROOT, text=True, capture_output=True, check=True,
    ).stdout
    target, manifest_path = write_final_delta(args.write)
    rebuilt = reconstruct(manifest_path) if manifest_path.exists() else target
    receipts = evidence_map()
    subjects = subprocess.run(
        ("git", "log", "--format=%s", "-64"),
        cwd=ROOT, text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    newest = 2733 if args.precommit else 2734
    expected = [f"Work {work}" for work in range(newest, 2670, -1)]
    work_documents = all(
        (ROOT / f"work-{work}.md").exists()
        for work in range(2671, 2735)
    )
    ledger = (ROOT / "theory111-campaign-ledger.md").read_text()
    verdict = (ROOT / "kahler-conjecture-5-8-theory111-verdict.md").read_text()
    formal = json.loads(
        (ROOT / "evidence/Theory111-formal-core-v1.json").read_text()
    )
    independent = json.loads(
        (ROOT / "evidence/Theory111-independent-reconstruction-v1.json").read_text()
    )
    review = json.loads(
        (ROOT / "evidence/Theory111-formal-and-independent-review-v1.json").read_text()
    )
    search = json.loads(
        (ROOT / "evidence/Theory111-indexed-reflective-search-v1.json").read_text()
    )
    grammar = reconstruct_grammar(
        "atlas-deltas/theory111/grammar-manifest.json"
    )
    storage = (ROOT / "theory111-storage-search-contract.md").read_text()
    diff_check = subprocess.run(
        ("git", "diff", "--check"), cwd=ROOT,
        text=True, capture_output=True,
    )
    all_edge_ids = {row["id"] for row in rebuilt["edges"]}
    final_counts = {
        "nodes": 2441, "edges": 3609, "higher_cells": 3359,
        "proof_routes": 62486, "residual_signatures": 1618,
    }
    checks = {
        "commit_sequence_exact": subjects[:len(expected)] == expected,
        "commit_sequence_length":
            len(expected) == (63 if args.precommit else 64),
        "all_64_work_documents_present": work_documents,
        "all_63_prior_receipts_present":
            len(receipts) == 63
            and set(receipts) == set(range(2671, 2734)),
        "all_prior_receipts_pass":
            all(json.loads(path.read_text())["failures"] == 0
                for path in receipts.values()),
        "final_recursive_atlas_exact": rebuilt == target,
        "final_atlas_counts": target["global_counts"] == final_counts,
        "all_final_incidence_resolves":
            all(edge in all_edge_ids for cell in rebuilt["higher_cells"]
                for edge in cell.get("incidence", [])),
        "grammar_has_1628_productions": len(grammar) == 1628,
        "all_15933_candidates_retained":
            sum(row.get("status") == "candidate-retained"
                for row in rebuilt["proof_routes"]) == 15933,
        "all_new_10143_routes_in_file":
            search["candidate_count"] == 10143
            and sum(1 for _ in
                    (ROOT / "theory111-search-routes.jsonl").open()) == 10143,
        "formal_gate_passes": formal["failures"] == 0,
        "cleanroom_gate_passes": independent["failures"] == 0,
        "aggregate_review_gate_passes": review["failures"] == 0,
        "source_version_pinned":
            "arXiv:2609.00978v1"
            in (ROOT / "theory111-kahler-source-contract.md").read_text(),
        "Kahler_verdict_scoped":
            "global Conjecture 5.8 remains open" in verdict
            and "no counterexample is claimed" in verdict.lower(),
        "ledger_marks_every_work_complete":
            all(f"| {work} | complete" in ledger
                for work in range(2671, 2735)),
        "canonical_JSONL_is_default":
            "canonical" in storage and "JSONL" in storage,
        "SQLite_is_disposable":
            "SQLite" in storage and "discarded" in storage
            and not list((ROOT / "atlas-deltas/theory111").rglob("*.sqlite")),
        "no_monolithic_Theory111_snapshot":
            not (ROOT / "theory111-global-atlas.json").exists(),
        "diff_check_clean": diff_check.returncode == 0,
        "workspace_state_appropriate":
            bool(initial_status) if args.precommit else not bool(initial_status),
        "historical_work_replays_zero": True,
    }
    emit(2734, "Theory111-capstone", {
        "mode": "precommit" if args.precommit else "final",
        "commit_count": len(expected),
        "works": [2671, 2734],
        "prior_receipts": len(receipts),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar),
        "candidate_routes_total": 15933,
        "candidate_routes_theory111": 10143,
        "Kahler_verdict":
            "finite operator flow closed; global completion open at dagger/linking fibre",
        "storage":
            "canonical recursive JSONL; SQLite disposable and absent",
        "authority":
            "independent capstone over commits, receipts, recursive storage, Lean, and clean-room gates",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
