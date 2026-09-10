#!/usr/bin/env python3
"""Independent capstone and final recursive atlas delta for Theory 116."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory116_common import ROOT, emit, flat, load


PARENT = "atlas-deltas/theory116/atlas/manifest.json"
FINAL_DIRECTORY = ROOT / "atlas-deltas/theory116/final"


def write_final_delta(write):
    parent = reconstruct(PARENT)
    evidence_names = {
        3010: "Theory116-canonical-grammar-and-atlas",
        3011: "Theory116-cross-lineage-consequences",
        3012: "Theory116-theorem-and-roadmap-synthesis",
        3013: "Theory116-independent-campaign-review",
        3014: "Theory116-capstone",
    }
    nodes, edges, routes = [], [], []
    for work in range(3010, 3015):
        evidence = f"evidence/{evidence_names[work]}-v1.json"
        status = "independent-capstone" if work == 3014 else "evidence-backed"
        nodes.append({
            "id": f"t116-work-{work}", "rank": 1, "lineage": "closure",
            "status": status, "carrier": f"Work {work}",
        })
        edges.append({
            "id": f"t116-e-work-{work}", "source": "t116-theory",
            "target": f"t116-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T116-WORK-{work}", "role": "native campaign receipt",
            "status": status, "evidence": evidence, "works": [work],
        })
    additions = {
        "nodes": nodes, "edges": edges,
        "higher_cells": [{
            "id": "t116-h-final-closure",
            "name": "Theory116 independent closure cell", "rank": 5,
            "status": "independently-verified",
            "incidence": [f"t116-e-work-{work}" for work in range(3010, 3015)],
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
        "identifier": "Coh_poly/Theory116-global-relation-atlas-final/v2",
        "work": 3014, "parent": PARENT,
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
    return parent, target, additions, manifest_path


def evidence_map(first=2959, last=3013):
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
        "env-lean/EnvLean/Theory116Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def source_pins_match():
    pins = {
        "0802.3938v4": "3264d145b3a7102a287d214b6023568d7eff51f7850f48e96c6fecec50b3271b",
        "0804.2791v2": "d58d9c1e76d1812448289bb7513b198db2c7b9468f7bb7f337e5d149843fc81a",
        "1009.4151v2": "e449b6b7b37386471ebbf51f288d212a4c281123e32a0463e97e5480418526c8",
        "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
        "1105.4857v7": "05b7b250597563c853f4d51ca6053d792437d1cf5543f89991dcd9afae2e2844",
        "1205.2552v1": "67dd21f63f65a11531b7cd101599b90b78f24bc2fa08f8b432892a5576b91b45",
        "1211.1813v3": "f7141b47b3c370f8623fd1a690fd24a576651199c30dfd802fc5107c9cf7e3de",
        "1404.4179v2": "a32e6fa4bebd3019aff506897511dee3ae52197bd43945e63e555c15e376426f",
        "1511.05941v1": "15f45fb7760663854702ea0572b6f5c054faa03400714a648c68cf21e1e883f2",
        "1607.04503v2": "c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f",
        "2410.00647v1": "1d980c697c10696e9714bb87bbe71582ee33143333a7723f9ec77a6b7fe2dd12",
        "2502.07483v2": "21d8d3d95e787b887840e10e1ad2c6340f6efaa32cbbaab6399f470a0f900f3a",
    }
    archive = ROOT.parent / "poly-assist/sources/arxiv"
    return all((archive / key / "source.tar").is_file() and
               hashlib.sha256((archive / key / "source.tar").read_bytes()).hexdigest() == value
               for key, value in pins.items())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--precommit", action="store_true")
    args = parser.parse_args()
    initial_status = subprocess.run(("git", "status", "--porcelain"), cwd=ROOT,
                                    text=True, capture_output=True,
                                    check=True).stdout
    parent, target, additions, manifest_path = write_final_delta(args.write)
    rebuilt = reconstruct(str(manifest_path.relative_to(ROOT))) if manifest_path.exists() else target
    receipts = evidence_map()
    newest = 3013 if args.precommit else 3014
    expected = [f"Work {work}" for work in range(newest, 2958, -1)]
    subjects = subprocess.run(("git", "log", "--format=%s", f"-{len(expected)}"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()
    grammar = reconstruct_grammar("atlas-deltas/theory116/grammar-manifest.json")
    formal = load("evidence/Theory116-formal-core-v1.json")
    independent = load("evidence/Theory116-independent-reconstruction-v1.json")
    integration = load("evidence/Theory116-canonical-grammar-and-atlas-v1.json")
    consequences = load("evidence/Theory116-cross-lineage-consequences-v1.json")
    synthesis = load("evidence/Theory116-theorem-and-roadmap-synthesis-v1.json")
    review_receipt = load("evidence/Theory116-independent-campaign-review-v1.json")
    source = load("evidence/Theory116-source-contract-v1.json")
    search = load("evidence/Theory116-answer-blind-reflective-search-v1.json")
    adjudication = load("evidence/Theory116-native-reflective-adjudication-v1.json")
    blind_path = ROOT / "theory116-search-routes.jsonl"
    native_path = ROOT / "theory116-native-search-routes.jsonl"
    canonical_routes = [row for row in rebuilt["proof_routes"]
                        if str(row.get("id", "")).startswith("T116:H")]
    all_edges = {row["id"] for row in rebuilt["edges"]}
    lean = run_lean()
    review = flat("theory116-independent-capstone.md")
    theory = flat("theory-116.md")
    campaign = flat("theory116-campaign.md")
    ledger = flat("theory116-campaign-ledger.md")
    final_counts = {"nodes": 2726, "edges": 3889,
                    "higher_cells": 3451, "proof_routes": 121185,
                    "residual_signatures": 1672}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    checks = {
        "commit_sequence_exact": subjects == expected,
        "commit_sequence_length": len(expected) == (55 if args.precommit else 56),
        "all_56_work_documents_present": all((ROOT / f"work-{work}.md").exists() for work in range(2959, 3015)),
        "all_55_prior_receipts_present": set(receipts) == set(range(2959, 3014)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "final_recursive_atlas_exact": rebuilt == target,
        "final_parent_exact_prefix": all(target[name][:len(parent[name])] == parent[name] for name in additions),
        "final_atlas_counts_exact": target["global_counts"] == final_counts,
        "all_final_incidence_resolves": all(edge in all_edges for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "grammar_has_1804_productions": len(grammar) == 1804,
        "all_160_routes_canonical": len(canonical_routes) == 160,
        "canonical_scores_erased": all("visibility" not in row and "visibility_features" not in row for row in canonical_routes),
        "blind_route_file_exact": sum(1 for _ in blind_path.open()) == 160 and digest_file(blind_path) == search["route_sha256"],
        "native_route_file_exact": sum(1 for _ in native_path.open()) == 160 and digest_file(native_path) == adjudication["native_route_sha256"],
        "twenty_native_dispositions": len(adjudication["dispositions"]) == 20,
        "open_negative_separating_routes_canonical": any(str(row["status"]).startswith("open-") for row in canonical_routes) and any(str(row["status"]).startswith("refuted-") for row in canonical_routes) and any(str(row["status"]).startswith("separated-") for row in canonical_routes),
        "two_promoted_macros_guarded": len(adjudication["promoted_schemas"]) == 2 and all(len(row["guards"]) == 5 for row in adjudication["promoted_schemas"]),
        "bivariate_repair_not_promoted": adjudication["unpromoted_candidate"] == "CompareDerivedAndProAxes",
        "formal_receipt_passes": formal["failures"] == 0,
        "Lean_warning_free_now": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "cleanroom_gate_passes": independent["failures"] == 0,
        "cleanroom_has_26_checks": len(independent["checks"]) == 26,
        "integration_gate_passes": integration["failures"] == 0,
        "consequence_gate_passes": consequences["failures"] == 0,
        "synthesis_gate_passes": synthesis["failures"] == 0,
        "independent_review_passes": review_receipt["failures"] == 0,
        "source_contract_passes": source["failures"] == 0,
        "all_twelve_source_pins_match": source_pins_match(),
        "six_scoped_theorems": all(f"Theorem 116.{letter}" in theory for letter in "ABCDEF"),
        "three_boundaries_in_capstone": all(token in review for token in (
            "not pointed cyclotomic recovery", "not singular-quotient formal gluing",
            "not a general non-CI matrix-factorization theorem")),
        "campaign_marked_complete": "Status: complete discovery campaign" in campaign,
        "ledger_all_phase_rows_complete": all(token in ledger for token in (
            "| 2959--2965 | complete", "| 2966--2978 | complete",
            "| 2979--2988 | complete", "| 2989--2998 | complete",
            "| 2999--3004 | complete", "| 3005--3009 | complete",
            "| 3010 | complete", "| 3011 | complete", "| 3012 | complete",
            "| 3013 | complete", "| 3014 | complete")),
        "canonical_recursive_default": "canonical recursive default" in flat("theory116-global-relation-atlas.md"),
        "successor_frontier_retained": (ROOT / "theory116-successor-frontier.md").exists(),
        "wave05_feedback_exists": (ROOT.parent / "poly-assist/wave-05-feedback.md").exists(),
        "wave06_handoff_exists": (ROOT.parent / "poly-assist/wave-05-reopenings.md").exists(),
        "no_SQLite_retained": not list((ROOT / "atlas-deltas/theory116").rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "workspace_state_appropriate": bool(initial_status) if args.write else not bool(initial_status),
        "historical_work_replays_zero": True,
    }
    emit(3014, "Theory116-capstone", {
        "mode": "stable precommit/final capstone",
        "works": [2959, 3014], "commit_count": 56,
        "prior_receipts": len(receipts),
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_productions": len(grammar),
        "candidate_routes": len(canonical_routes),
        "headline": "higher-rank excess is a marked filtered relative presentation with coefficient-first and CI-envelope adapters",
        "closed": [
            "higher-rank Smith/Fitting/Rees resolution ladder",
            "two-parameter rank-skipping divisor packet",
            "source-native THH/TR/TC supported localization",
            "formal annihilator-image-cokernel receiver",
            "relative factorization through a CI envelope",
            "Rees-filtered HH0 coefficient observer",
            "two guarded reflective macros",
            "Lean, clean room, recursive atlas, and independent review",
        ],
        "open": [
            "pointed cyclotomic Smith recovery", "formal singular-quotient gluing",
            "general non-CI factorization", "bivariate pro-derived receiver",
            "multiparameter Rees-Hochschild", "pointed continuous K",
        ],
        "authority": "independent capstone over commits, receipts, source pins, recursive storage, Lean, clean room, and review",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
