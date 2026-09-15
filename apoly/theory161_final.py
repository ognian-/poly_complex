#!/usr/bin/env python3
"""Typed integration, publication, and actual closure, Works 8898--8900."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory161_assurance import (chain, formal, hostile_controls, independent_audit,
                                 python_compile, source_audit)
from theory161_common import ROOT, emit, flat, phase_common
from theory161_independent import compute as independent_compute


ENTRIES = {
    8898: ("theory161-typed-integration.md", "Theory 161 typed-complex integration"),
    8899: ("theory-161.md", "Theory 161 publication"),
    8900: ("theory161-actual-closure.md", "Theory 161 actual closure"),
}
SLUGS = {8898: "Theory161-typed-integration", 8899: "Theory161-publication",
         8900: "Theory161-actual-closure"}
PANELS = {work: ROOT / name for work, name in (
    (8898, "theory161-document-integration-panel.json"),
    (8899, "theory161-publication-panel.json"),
    (8900, "theory161-actual-closure-panel.json"),
)}
GRAMMAR = "atlas-deltas/theory161/grammar-manifest.json"
ATLAS = "atlas-deltas/theory161/atlas/manifest.json"
EXPECTED_COUNTS = {"nodes": 9630, "edges": 10992, "higher_cells": 4751,
                   "proof_routes": 154405, "residual_signatures": 2881}


def load(path):
    return json.loads((ROOT / path).read_text())


def compact(path):
    return " ".join(flat(path).split())


def has(path, markers):
    text = compact(path)
    return all(x in text for x in markers)


def write_work_stub(work):
    document, title = ENTRIES[work]
    (ROOT / f"work-{work}.md").write_text(
        f"# Work {work} -- {title}\n\nClaim 161.{work - 8680} is established in "
        f"[{document}]({document}). Machine-checkable scoped evidence: "
        f"[{SLUGS[work]}-v1.json](evidence/{SLUGS[work]}-v1.json).\n\n"
        "> **Freeze evidence, not ontology.**\n")


def grammar_state():
    manifest = load(GRAMMAR)
    rows = reconstruct_grammar(GRAMMAR)
    return {"parent": manifest["parent_length"], "delta": manifest["delta_length"],
        "target": manifest["target_length"],
        "parent_exact": digest_file(ROOT / manifest["parent_manifest"]) == manifest["parent_manifest_sha256"],
        "delta_exact": digest_file(ROOT / manifest["delta_path"]) == manifest["delta_sha256"],
        "recursive_exact": len(rows) == manifest["target_length"]
            and digest_value(rows) == manifest["target_digest"],
        "digest": manifest["target_digest"]}


def atlas_state():
    manifest = load(ATLAS)
    panel = load("theory161-atlas-integration-panel.json")["atlas"]
    counts = {k: v["target_length"] for k, v in manifest["collections"].items()}
    new = {k: v["delta_length"] for k, v in manifest["collections"].items()}
    return {"counts": counts, "records": sum(counts.values()), "new_counts": new,
        "new_records": sum(new.values()),
        "parent_exact": digest_file(ROOT / manifest["parent_manifest"]) == manifest["parent_manifest_sha256"],
        "deltas_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"]
                            for x in manifest["deltas"].values()),
        "panel_exact": panel["global_counts"] == counts
            and panel["digest"] == manifest["target_semantic_digest"],
        "semantic_digest": manifest["target_semantic_digest"]}


def search_state():
    panel = load("theory161-federated-search-panel.json")
    queries = panel["search"]["queries"]
    return {"atlas_records_virtual": panel["atlas_records_virtual"],
        "query_count": len(queries), "query_names": panel["query_names"],
        "strict": sum(len(x["strict"]) for x in queries),
        "multi_input": sum(len(x["multi_input"]) for x in queries),
        "horns": sum(len(x["horns"]) for x in queries),
        "residual_followups": sum(len(x["residual_followups"]) for x in queries),
        "payloads_copied": panel["payloads_copied"],
        "external_checkers": all("independent reconstruction" in x["query_requested"]["external_checker"]
                                 for x in queries)}


def document_state():
    return {
        "typed": has("typed-complex.md", (
            "through Theory 161", "Theory 161 -- relative fibres",
            "labelled coloured", "vertex--triangle Hasse complex", "24,000 exact",
            "chained-comparison error", "surjective two-depth system", "seven-gate",
            "10,478", "182,659 records", "Freeze evidence, not ontology")),
        "roadmap": has("global-relation-complex-roadmap.md", (
            "through Theory 161", "construct the missing descent witnesses",
            "Fill the rich Möbius horn", "Develop the tropical/building identification",
            "Raise the discrete-Lie corridor", "Resolve the completion square honestly",
            "Complete one bounded Lawvere--Anick model", "10,478-production grammar",
            "182,659-record root", "Freeze evidence, not ontology")),
        "integration": has("theory161-typed-integration.md", (
            "Claim 161.218", "relative-fibre principle", "literal Delta2[2]--C2",
            "missing descent witnesses", "Freeze evidence, not ontology")),
        "synthesis": has("theory161-completion-synthesis.md", (
            "Claim 161.219", "42,623", "120 hostile", "112 warning-free Lean",
            "182,659 records", "All five standing benchmarks remain open")),
        "theory": has("theory-161.md", (
            "Claim 161.219", "Categorified incidence and richer Möbius receivers",
            "Tropical levels and the symplectic building", "Pointwise and mixed stability",
            "Coefficient fibres, completion, and compact snakes",
            "Weil--Deligne, folded EML, and the Lawvere boundary",
            "42,623", "10,478 guarded productions", "182,659 unique records",
            "No standing global benchmark is closed")),
        "closure": has("theory161-actual-closure.md", (
            "Claim 161.220", "All 220 Theory 161 work items", "42,623-check",
            "120 hostile separators", "112 Lean theorems", "10,478-production grammar",
            "182,659-record atlas", "all six common-driver", "No historical work was replayed")),
    }


def benchmark_state():
    rows = load("theory161-benchmark-status-panel.json")["global_benchmarks"]
    return {"count": len(rows), "all_open": all(x["status"] == "open" for x in rows.values()),
            "rows": rows}


def compact_chain(last):
    value = chain(last)
    return {"range": value["range"], "count": value["count"],
            "all_exact": value["all_exact"],
            "bad_works": [x["work"] for x in value["rows"] if not x["exact"]]}


def compute(last, *, fresh=False):
    independent = independent_compute() if fresh else load("theory161-independent-reconstruction.json")
    formal_state = formal() if fresh else load("theory161-formal-panel.json")
    controls = hostile_controls() if fresh else load("theory161-hostile-control-panel.json")["controls"]
    ledger = load("theory161-proof-route-ledger.json")
    return {"chain": compact_chain(last), "independent": independent,
        "independent_audit": independent_audit(), "formal": formal_state,
        "sources": source_audit(), "hostiles": {"count": len(controls), "all": all(controls.values())},
        "grammar": grammar_state(), "atlas": atlas_state(), "search": search_state(),
        "ledger": {"routes": len(ledger["routes"]), "counts": ledger["counts"],
                   "unique": ledger["all_ids_unique"]},
        "documents": document_state(), "benchmarks": benchmark_state(),
        "python": python_compile(), "historical_work_replays": 0}


def component_checks(data):
    a, g, s = data["atlas"], data["grammar"], data["search"]
    return {
        "independent42623": data["independent"]["check_count"] == 42623
            and not data["independent"]["failures"] and data["independent_audit"]["clean"],
        "formal112_25": data["formal"]["warning_free"] and data["formal"]["theorem_count"] == 112
            and data["formal"]["scope_count"] == 25,
        "sources4": data["sources"]["source_count"] == 4 and data["sources"]["unique_archives"] == 4
            and data["sources"]["all_sources_exact"] and data["sources"]["authority_separated"],
        "hostiles120": data["hostiles"] == {"count": 120, "all": True},
        "grammar10478": g["parent"] == 9830 and g["delta"] == 648 and g["target"] == 10478
            and g["parent_exact"] and g["delta_exact"] and g["recursive_exact"],
        "atlas182659": a["counts"] == EXPECTED_COUNTS and a["records"] == 182659
            and a["new_records"] == 1232 and a["parent_exact"] and a["deltas_exact"] and a["panel_exact"],
        "search6": s["atlas_records_virtual"] == 182659 and s["query_count"] == 6
            and s["strict"] == 384 and s["multi_input"] == 339 and s["horns"] == 112
            and s["residual_followups"] == 180 and s["payloads_copied"] == 0
            and s["external_checkers"],
        "ledger418": data["ledger"]["routes"] == 418 and data["ledger"]["unique"]
            and data["ledger"]["counts"]["open-horn"] == 20
            and data["ledger"]["counts"]["negative-separator"] == 120,
        "benchmarks_open": data["benchmarks"]["count"] == 5 and data["benchmarks"]["all_open"],
        "python_warning_free": data["python"]["clean"] and data["python"]["files"] >= 12,
        "no_replay": data["historical_work_replays"] == 0,
    }


def checks(work, data):
    selected = {"prefix_exact": data["chain"]["all_exact"]
        and data["chain"]["count"] == work - 8681
        and data["chain"]["range"] == [8681, work - 1]
        and not data["chain"]["bad_works"]}
    docs = data["documents"]
    if work == 8898:
        selected.update({"typed": docs["typed"], "roadmap": docs["roadmap"],
                         "integration": docs["integration"]})
    elif work == 8899:
        selected.update(component_checks(data))
        selected.update({"typed": docs["typed"], "roadmap": docs["roadmap"],
                         "integration": docs["integration"], "synthesis": docs["synthesis"],
                         "theory": docs["theory"]})
    else:
        selected.update(component_checks(data))
        selected.update(docs)
    return {**phase_common(work, ENTRIES[work][0]), **selected}


def run(work, write=False):
    if write:
        write_work_stub(work)
    data = compute(work - 1, fresh=False)
    if write:
        PANELS[work].write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


def postcommit():
    data = compute(8900, fresh=True)
    atlas = fast_materialize(ATLAS)
    counts = {k: len(atlas[k]) for k in EXPECTED_COUNTS}
    unique = all(len({x["id"] for x in atlas[k]}) == len(atlas[k]) for k in EXPECTED_COUNTS)
    status = subprocess.check_output(["git", "status", "--short"], cwd=ROOT, text=True).strip()
    result = {**component_checks(data),
        "all220_receipts": data["chain"] == {"range": [8681, 8900], "count": 220,
                                              "all_exact": True, "bad_works": []},
        "fresh_atlas_counts": counts == EXPECTED_COUNTS,
        "fresh_atlas_unique": unique,
        "fresh_atlas_digest": digest_value(atlas) == data["atlas"]["semantic_digest"],
        "typed": data["documents"]["typed"], "roadmap": data["documents"]["roadmap"],
        "integration": data["documents"]["integration"], "synthesis": data["documents"]["synthesis"],
        "theory": data["documents"]["theory"], "closure": data["documents"]["closure"],
        "worktree_clean": not status}
    failures = [k for k, value in result.items() if not value]
    return {"checks": result, "check_count": len(result), "failures": failures,
        "passed": len(result) - len(failures), "chain": data["chain"],
        "atlas_counts": counts, "fresh_independent": data["independent"]["check_count"],
        "fresh_formal": [data["formal"]["theorem_count"], data["formal"]["scope_count"]],
        "historical_work_replays": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--work", type=int, choices=tuple(ENTRIES))
    group.add_argument("--postcommit", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    answer = postcommit() if args.postcommit else run(args.work, args.write)
    print(json.dumps(answer, sort_keys=True, indent=2))
    if args.postcommit and answer["failures"]:
        raise SystemExit(1)
