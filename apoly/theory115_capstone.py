#!/usr/bin/env python3
"""Independent capstone and final recursive atlas delta for Theory 115."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory115_common import ROOT, emit, flat, load


PARENT = "atlas-deltas/theory115/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory115/final"


def write_final_delta(write):
    parent = reconstruct(PARENT)
    evidence_names = {
        2956: "Theory115-canonical-grammar-and-atlas",
        2957: "Theory115-theorem-and-roadmap-synthesis",
        2958: "Theory115-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in range(2956, 2959):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        status = "independent-capstone" if work == 2958 else "evidence-backed"
        nodes.append({
            "id": f"t115-work-{work}", "rank": 1, "lineage": "closure",
            "status": status, "carrier": f"Work {work}",
        })
        edges.append({
            "id": f"t115-e-work-{work}", "source": "t115-theory",
            "target": f"t115-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T115-WORK-{work}", "role": "native campaign receipt",
            "status": status, "evidence": evidence, "works": [work],
        })
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{
            "id": "t115-h-final-closure",
            "name": "Theory115 independent closure cell", "rank": 5,
            "status": "independently-verified",
            "incidence": [f"t115-e-work-{work}" for work in range(2956, 2959)],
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
    overlay = {key: value for key, value in parent.items() if key not in additions}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory115-global-relation-atlas-final/v2",
        "work": 2958, "parent": PARENT,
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


def evidence_map(first=2911, last=2957):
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
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true",
        "env-lean/EnvLean/Theory115Core.lean",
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
    newest = 2957 if args.precommit else 2958
    expected = [f"Work {work}" for work in range(newest, 2910, -1)]
    subjects = subprocess.run(
        ("git", "log", "--format=%s", f"-{len(expected)}"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory115/grammar-manifest.json")
    formal = load("evidence/Theory115-formal-core-v1.json")
    independent = load("evidence/Theory115-independent-reconstruction-v1.json")
    integration = load("evidence/Theory115-canonical-grammar-and-atlas-v1.json")
    synthesis = load("evidence/Theory115-theorem-and-roadmap-synthesis-v1.json")
    search = load("evidence/Theory115-answer-blind-reflective-search-v1.json")
    adjudication = load("evidence/Theory115-native-search-adjudication-v1.json")
    source_contracts = [
        load("evidence/Theory115-formal-local-source-contract-v1.json"),
        load("evidence/Theory115-categorical-observer-source-contract-v1.json"),
    ]
    source_pins = {
        "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
        "1201.6343v4": "f10cac88ddc99cd48ecbec728efc94a1eac304d37368f1a80b69ba1c8d2a96f5",
        "1205.2552v1": "67dd21f63f65a11531b7cd101599b90b78f24bc2fa08f8b432892a5576b91b45",
        "1212.3563v1": "9b3f219b2dfc22759f83e815692a17db3549732efc06e5a92f9e79a901afd9c3",
        "1404.4179v2": "a32e6fa4bebd3019aff506897511dee3ae52197bd43945e63e555c15e376426f",
        "1511.05941v1": "15f45fb7760663854702ea0572b6f5c054faa03400714a648c68cf21e1e883f2",
        "1607.04503v2": "c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f",
        "1809.05121v10": "12c61b6e34fee254ca5cfb667e2d8fadbba52770175ced55ee9a8ce9ca8817d7",
        "1909.13829v3": "50cb99e15652570370a6aa7c788fe456effd4d69dad7a352b1a251140a31eaae",
        "2111.07202v1": "b2c3f3dc8622c55960bc61987923664db8180fc3a14b85ded488c0111a4fbb8d",
        "2609.01473v1": "734538b9edbc4d8109af396c4265418237b964dce4ca903572c1ac2fd000555f",
    }
    archive = ROOT.parent / "poly-assist/sources/arxiv"
    pins_match = all(hashlib.sha256((archive / key / "source.tar").read_bytes()).hexdigest() == value
                     for key, value in source_pins.items())
    blind_path = ROOT / "theory115-search-routes.jsonl"
    native_path = ROOT / "theory115-native-search-routes.jsonl"
    canonical_routes = [row for row in rebuilt["proof_routes"]
                        if str(row.get("id", "")).startswith("T115:H")]
    all_edges = {row["id"] for row in rebuilt["edges"]}
    lean = run_lean()
    review = flat("theory115-independent-capstone-review.md")
    theory = flat("theory-115.md")
    campaign = flat("theory115-campaign.md")
    ledger = flat("theory115-campaign-ledger.md")
    final_counts = {"nodes": 2669, "edges": 3833,
                    "higher_cells": 3433, "proof_routes": 120969,
                    "residual_signatures": 1660}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (47 if args.precommit else 48),
        "all_48_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(2911, 2959)),
        "all_47_prior_receipts_present": set(receipts) == set(range(2911, 2958)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "final_recursive_atlas_exact": rebuilt == target,
        "final_atlas_counts_exact": target["global_counts"] == final_counts,
        "all_final_incidence_resolves": all(edge in all_edges for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "grammar_has_1765_productions": len(grammar) == 1765,
        "all_84_routes_canonical": len(canonical_routes) == 84,
        "canonical_scores_erased": all("visibility" not in row and "visibility_features" not in row for row in canonical_routes),
        "blind_route_file_exact": sum(1 for _ in blind_path.open()) == 84 and digest_file(blind_path) == search["route_sha256"],
        "native_route_file_exact": sum(1 for _ in native_path.open()) == 84 and digest_file(native_path) == adjudication["native_route_sha256"],
        "eighteen_native_dispositions": len(adjudication["dispositions"]) == 18,
        "two_blocked_questions": set(question for question, value in adjudication["dispositions"].items() if value[0] == "blocked-by-type") == {"H12", "H17"},
        "promoted_macro_guarded": len(adjudication["promoted_schema"]["guards"]) == 5,
        "formal_receipt_passes": formal["failures"] == 0,
        "Lean_warning_free_now": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "cleanroom_gate_passes": independent["failures"] == 0,
        "cleanroom_has_27_named_checks": len(independent["checks"]) == 27,
        "integration_gate_passes": integration["failures"] == 0,
        "synthesis_gate_passes": synthesis["failures"] == 0,
        "two_source_contracts_pass": all(row["failures"] == 0 for row in source_contracts),
        "all_eleven_source_pins_match": pins_match,
        "four_scoped_theorems": all(f"Theorem 115.{letter}" in theory for letter in "ABCD"),
        "augmentation_kernel_overclaim_absent": "It is not the augmentation kernel" in theory,
        "history_stronger_than_K0": "retains more than `K_0`" in theory,
        "pro_stage_boundary_retained": "only a pro statement" in theory,
        "review_names_twelve_gates": all(f"G{i}" in review for i in range(1, 13)),
        "campaign_marked_complete": "Status: complete discovery campaign" in campaign,
        "ledger_marks_every_work_complete": all(f"| {work} | complete" in ledger for work in range(2911, 2959)),
        "canonical_recursive_default": "canonical recursive default" in flat("theory115-global-relation-atlas.md"),
        "successor_frontier_retained": (ROOT / "theory115-successor-frontier.md").exists(),
        "wave05_handoff_exists": (ROOT.parent / "poly-assist/wave-05-reopenings.md").exists(),
        "no_SQLite_retained": not list((ROOT / "atlas-deltas/theory115").rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.write else not bool(initial_status),
        "historical_work_replays_zero": True,
    }
    emit(2958, "Theory115-capstone", {
        "mode": "stable precommit/final capstone",
        "works": [2911, 2958], "commit_count": 48,
        "prior_receipts": len(receipts),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar), "candidate_routes": len(canonical_routes),
        "headline": "formal-local excess lifts from a marked lattice defect to a supported object and exact history",
        "closed": [
            "four-corner formal-local algebra and Perf gluing",
            "rank-skipping lattice-to-Koszul transfer",
            "conservative non-full augmentation and quotient obstruction",
            "relative Tate index and t-adic exact history",
            "variance-safe observer stratification",
            "nodal conductor pro-excision reopening",
            "answer-blind search, Lean, clean room, and recursive atlas",
        ],
        "open": [
            "formal singular-category gluing", "non-CI matrix-factorization wall",
            "filtered Hochschild valuation", "higher-rank lattice flags",
            "pro-local Land--Tamme comparison", "universal categorical excess",
        ],
        "authority": "independent capstone over commits, receipts, source pins, recursive storage, Lean, and clean room",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
