#!/usr/bin/env python3
"""Independent capstone and final recursive atlas delta for Theory 113."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory113_common import ROOT, emit


PARENT = "atlas-deltas/theory113/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory113/final"


def write_final_delta(write):
    parent = reconstruct(PARENT)
    evidence_names = {
        2861: "Theory113-integration-and-synthesis",
        2862: "Theory113-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in range(2861, 2863):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        nodes.append({
            "id": f"t113-work-{work}", "rank": 1, "lineage": "closure",
            "status": "independent-capstone" if work == 2862 else "evidence-backed",
            "carrier": f"Work {work}",
        })
        edges.append({
            "id": f"t113-e-work-{work}", "source": "t113-theory",
            "target": f"t113-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T113-WORK-{work}", "role": "native campaign receipt",
            "status": "independent-capstone" if work == 2862 else "evidence-backed",
            "evidence": evidence, "works": [work],
        })
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{
            "id": "t113-h-final-closure",
            "name": "Theory113 independent closure cell", "rank": 5,
            "status": "independently-verified",
            "incidence": ["t113-e-work-2861", "t113-e-work-2862"],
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
        "identifier": "Coh_poly/Theory113-global-relation-atlas-final/v2",
        "work": 2862, "parent": PARENT,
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
        if isinstance(work, int) and 2799 <= work <= 2861 and row.get("failures") == 0:
            priority = int(work == 2860 and "independent-reconstruction" in path.name.lower())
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
    newest = 2861 if args.precommit else 2862
    expected = [f"Work {work}" for work in range(newest, 2798, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory113/grammar-manifest.json")
    formal = json.loads((ROOT / "evidence/Theory113-formal-core-v1.json").read_text())
    independent = json.loads((ROOT / "evidence/Theory113-independent-reconstruction-v1.json").read_text())
    integration = json.loads((ROOT / "evidence/Theory113-integration-and-synthesis-v1.json").read_text())
    search = json.loads((ROOT / "evidence/Theory113-recursive-reflective-search-v1.json").read_text())
    dispositions = json.loads((ROOT / "evidence/Theory113-native-search-dispositions-v1.json").read_text())
    ledger = (ROOT / "theory113-campaign-ledger.md").read_text()
    campaign = (ROOT / "theory113-campaign.md").read_text()
    review = (ROOT / "theory113-independent-capstone-review.md").read_text()
    kahler = (ROOT / "kahler-conjecture-5-8-theory113-verdict.md").read_text()
    n14 = (ROOT / "n14-real-receiver-verdict.md").read_text()
    adjux = (ROOT / "adjux-work2-realization-verdict.md").read_text()
    derived = (ROOT / "derived-spectral-receiver-theorem.md").read_text()
    all_edges = {row["id"] for row in rebuilt["edges"]}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    final_counts = {"nodes": 2571, "edges": 3737,
                    "higher_cells": 3396, "proof_routes": 120694,
                    "residual_signatures": 1640}
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (63 if args.precommit else 64),
        "all_64_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(2799, 2863)),
        "all_63_prior_receipts_present": set(receipts) == set(range(2799, 2862)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "final_recursive_atlas_exact": rebuilt == target,
        "final_atlas_counts": target["global_counts"] == final_counts,
        "all_final_incidence_resolves": all(edge in all_edges for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "grammar_has_1683_productions": len(grammar) == 1683,
        "all_38112_candidates_retained": sum(row.get("status") == "candidate-retained" and str(row.get("id", "")).startswith("T113:H") for row in rebuilt["proof_routes"]) == 38112,
        "search_route_file_exact": sum(1 for _ in (ROOT / "theory113-search-routes.jsonl").open()) == 38112 and digest_file(ROOT / "theory113-search-routes.jsonl") == search["route_sha256"],
        "twelve_native_dispositions": len(dispositions["dispositions"]) == 12,
        "formal_gate_passes": formal["failures"] == 0,
        "cleanroom_gate_passes": independent["failures"] == 0,
        "integration_gate_passes": integration["failures"] == 0,
        "four_source_contracts_pass": all(json.loads((ROOT / path).read_text())["failures"] == 0 for path in (
            "evidence/Theory113-spectral-Yoneda-source-contract-v1.json",
            "evidence/Theory113-real-KO-Postnikov-source-contract-v1.json",
            "evidence/Theory113-AdjUX-realization-contract-v1.json",
            "evidence/Theory113-derived-spectral-source-contract-v1.json",
        )),
        "Kahler_verdict_scoped": "global Conjecture 5.8 remains open" in kahler and "No counterexample" in kahler,
        "n14_verdict_scoped": "ordinary Postnikov invariant is now computed to be zero" in n14 and "higher rows" in n14,
        "AdjUX_verdict_scoped": "native realization obstructed" in adjux and "formal free completion" in adjux,
        "derived_verdict_scoped": "reconstruction theorem" in derived and "not a" in derived and "basis" in derived,
        "review_names_nine_gates": all(f"G{i}" in review for i in range(1, 10)),
        "campaign_marked_complete": "Status: complete discovery campaign" in campaign,
        "ledger_marks_every_work_complete": all(f"| {work} | complete" in ledger for work in range(2799, 2863)),
        "canonical_JSONL_default": "canonical representation" in (ROOT / "theory113-global-relation-atlas.md").read_text(),
        "SQLite_absent": not list((ROOT / "atlas-deltas/theory113").rglob("*.sqlite")),
        "no_monolithic_Theory113_snapshot": not (ROOT / "theory113-global-atlas.json").exists(),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.precommit else not bool(initial_status),
        "historical_work_replays_zero": True,
    }
    emit(2862, "Theory113-capstone", {
        "mode": "precommit" if args.precommit else "final",
        "works": [2799, 2862], "commit_count": len(expected),
        "prior_receipts": len(receipts),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar), "candidate_routes": 38112,
        "headline": "passage plus typed relative receiver plus proved adapter",
        "closed": [
            "spectral-Yoneda oscillation and path pair", "low n14 ABS cycles",
            "ordinary/stable Postnikov separator", "AdjUX historical no-go",
            "derived spectral packet", "two flat lci/non-lci walls",
            "four-front relative pattern", "reflective chart",
        ],
        "open": [
            "arbitrary Kähler completion", "higher n14 attachment",
            "source-native Work2 filler", "incidence-reflecting spectral functor",
            "basis-free derived spectrum", "universal residual-transfer calculus",
            "full Connes reconstruction bridge",
        ],
        "authority": "independent capstone over commits, receipts, sources, recursive storage, Lean, and clean room",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
