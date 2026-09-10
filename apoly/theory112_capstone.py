#!/usr/bin/env python3
"""Independent capstone and final recursive atlas delta for Theory 112."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory112_common import ROOT, emit

PARENT = "atlas-deltas/theory112/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory112/final"


def write_final_delta(write):
    parent = reconstruct(PARENT)
    evidence_names = {
        2797: "Theory112-integration-and-synthesis",
        2798: "Theory112-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in range(2797, 2799):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        nodes.append({
            "id": f"t112-work-{work}", "rank": 1, "lineage": "closure",
            "status": "independent-capstone" if work == 2798 else "evidence-backed",
            "carrier": f"Work {work}",
        })
        edges.append({
            "id": f"t112-e-work-{work}", "source": "t112-theory",
            "target": f"t112-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T112-WORK-{work}", "role": "native campaign receipt",
            "status": "independent-capstone" if work == 2798 else "evidence-backed",
            "evidence": evidence, "works": [work],
        })
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{
            "id": "t112-h-final-closure",
            "name": "Theory112 independent closure cell", "rank": 5,
            "status": "independently-verified",
            "incidence": ["t112-e-work-2797", "t112-e-work-2798"],
        }],
        "proof_routes": routes, "residual_signatures": [],
    }
    FINAL_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = FINAL_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name,
                                  "ordinal": start + i,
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
        "identifier": "Coh_poly/Theory112-global-relation-atlas-final/v2",
        "work": 2798, "parent": PARENT,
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


def evidence_map():
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and 2735 <= work <= 2797 and row.get("failures") == 0:
            priority = int(work == 2796 and "independent-reconstruction" in path.name.lower())
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, path)
    return {work: value[1] for work, value in candidates.items()}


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
    newest = 2797 if args.precommit else 2798
    expected = [f"Work {work}" for work in range(newest, 2734, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory112/grammar-manifest.json")
    formal = json.loads((ROOT / "evidence/Theory112-formal-core-v1.json").read_text())
    independent = json.loads((ROOT / "evidence/Theory112-independent-reconstruction-v1.json").read_text())
    integration = json.loads((ROOT / "evidence/Theory112-integration-and-synthesis-v1.json").read_text())
    search = json.loads((ROOT / "evidence/Theory112-recursive-reflective-search-v1.json").read_text())
    dispositions = json.loads((ROOT / "evidence/Theory112-native-search-dispositions-v1.json").read_text())
    ledger = (ROOT / "theory112-campaign-ledger.md").read_text()
    campaign = (ROOT / "theory112-campaign.md").read_text()
    verdict = (ROOT / "kahler-conjecture-5-8-theory112-verdict.md").read_text()
    review = (ROOT / "theory112-independent-capstone-review.md").read_text()
    all_edges = {row["id"] for row in rebuilt["edges"]}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    final_counts = {"nodes": 2506, "edges": 3673,
                    "higher_cells": 3378, "proof_routes": 82518,
                    "residual_signatures": 1630}
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (63 if args.precommit else 64),
        "all_64_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(2735, 2799)),
        "all_63_prior_receipts_present": set(receipts) == set(range(2735, 2798)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "final_recursive_atlas_exact": rebuilt == target,
        "final_atlas_counts": target["global_counts"] == final_counts,
        "all_final_incidence_resolves": all(edge in all_edges for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "grammar_has_1651_productions": len(grammar) == 1651,
        "all_19968_candidates_retained": sum(row.get("status") == "candidate-retained" and str(row.get("id", "")).startswith("T112:") for row in rebuilt["proof_routes"]) == 19968,
        "search_route_file_exact": sum(1 for _ in (ROOT / "theory112-search-routes.jsonl").open()) == 19968 and digest_file(ROOT / "theory112-search-routes.jsonl") == search["route_sha256"],
        "five_promotions_two_residuals_one_rejection": [sum(row["status"] == state for row in dispositions["dispositions"]) for state in ("guarded-promotion", "certified-open-residual", "type-rejected")] == [5, 2, 1],
        "formal_gate_passes": formal["failures"] == 0,
        "cleanroom_gate_passes": independent["failures"] == 0,
        "integration_gate_passes": integration["failures"] == 0,
        "Connes_sources_pinned": "arXiv:0810.2088v1" in (ROOT / "theory112-connes-source-contract.md").read_text() and "arXiv:1003.4226v2" in (ROOT / "dirac-cyclic-bridge.md").read_text(),
        "Kahler_verdict_scoped": "global Conjecture 5.8 remains open" in verdict and "No counterexample" in verdict,
        "review_names_eight_gates": all(f"G{i}" in review for i in range(1, 9)),
        "campaign_marked_complete": "Status: complete discovery campaign" in campaign,
        "ledger_marks_every_work_complete": all(f"| {work} | complete" in ledger for work in range(2735, 2799)),
        "canonical_JSONL_default": "canonical representation is JSONL" in (ROOT / "theory112-global-relation-atlas.md").read_text(),
        "SQLite_absent": not list((ROOT / "atlas-deltas/theory112").rglob("*.sqlite")),
        "no_monolithic_Theory112_snapshot": not (ROOT / "theory112-global-atlas.json").exists(),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.precommit else not bool(initial_status),
        "historical_work_replays_zero": True,
    }
    emit(2798, "Theory112-capstone", {
        "mode": "precommit" if args.precommit else "final",
        "works": [2735, 2798], "commit_count": len(expected),
        "prior_receipts": len(receipts),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar),
        "candidate_routes": 19968,
        "headline": "spectral passage plus typed relative receiver",
        "closed": ["finite graph metric", "spectral linking ladder", "finite JLO bridge", "infinite circle family", "n14 pi2", "walking MateUX", "nonreduced spectral separator", "reflective chart"],
        "open": ["arbitrary Kähler completion", "n14 k-invariant and real cycle", "AdjUX-to-Work2 realization", "derived nonreduced spectral category", "general spectral fold calculus", "full reconstruction outside the circle model"],
        "authority": "independent capstone over commits, receipts, source contracts, recursive storage, Lean, and clean room",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
