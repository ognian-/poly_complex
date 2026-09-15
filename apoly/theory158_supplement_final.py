#!/usr/bin/env python3
"""Publication synthesis and actual closure for Theory 158, Works 8359--8360.

This module does not generate the prose documents: they are deliberately
hand-written cumulative statements.  It verifies those statements against
the frozen receipts, source pins, independent reconstructions, formal
panels, append-only grammar/atlas, and current multiscale federation.
"""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory158_assurance import (
    formal as original_formal,
    independent_audit as original_independent_audit,
)
from theory158_common import ASSIST, ROOT, emit, flat, phase_common, sha256
from theory158_independent import compute as original_independent_compute
from theory158_supplement_assurance import (
    chain,
    formal as supplement_formal,
    independent_audit as supplement_independent_audit,
    python_compile,
)
from theory158_supplement_documents import roadmap_state, typed_state
from theory158_supplement_independent import compute as supplement_independent_compute
from theory158_supplement_multiscale import compute as multiscale_compute


ENTRIES = {
    8359: ("theory158-completion-synthesis.md", "Theory 158 completion synthesis"),
    8360: ("theory158-actual-closure.md", "Theory 158 actual closure"),
}
SLUGS = {
    8359: "Theory158-completion-synthesis",
    8360: "Theory158-actual-closure",
}
PANELS = {
    8359: ROOT / "theory158-completion-synthesis-panel.json",
    8360: ROOT / "theory158-actual-closure-panel.json",
}
GRAMMAR_MANIFEST = "atlas-deltas/theory158-supplement/grammar-manifest.json"
ATLAS_MANIFEST = "atlas-deltas/theory158-supplement/atlas/manifest.json"
EXPECTED_COUNTS = {
    "nodes": 8910,
    "edges": 10272,
    "higher_cells": 4680,
    "proof_routes": 153358,
    "residual_signatures": 2385,
}
SOURCES = (
    (
        ASSIST / "sources/arxiv/2609.14435v1/source.tar",
        "483f9d2173cbbdc726859d950064a9a37951739d264da4bb39f66c4d52b5a11b",
    ),
    (
        ASSIST / "sources/arxiv/2609.14315v1/source.tar",
        "6f1b4e74f07a7448d27bd576b6c1787c1ab261b6b4ed71c227ff18c777f89d7e",
    ),
)


def load(path: str):
    return json.loads((ROOT / path).read_text())


def all_markers(path: str, markers) -> bool:
    text = flat(path)
    return all(marker in text for marker in markers)


def source_state():
    return [
        {
            "path": str(path),
            "expected": expected,
            "sha256": sha256(path),
            "exact": path.exists() and sha256(path) == expected,
        }
        for path, expected in SOURCES
    ]


def grammar_state(reconstruct: bool = True):
    manifest = load(GRAMMAR_MANIFEST)
    rows = reconstruct_grammar(GRAMMAR_MANIFEST) if reconstruct else None
    return {
        "parent": manifest["parent_length"],
        "delta": manifest["delta_length"],
        "target": manifest["target_length"],
        "manifest_sha256": digest_file(ROOT / GRAMMAR_MANIFEST),
        "parent_manifest_exact": digest_file(ROOT / manifest["parent_manifest"])
        == manifest["parent_manifest_sha256"],
        "delta_exact": digest_file(ROOT / manifest["delta_path"])
        == manifest["delta_sha256"],
        "recursive_exact": rows is not None
        and len(rows) == manifest["target_length"]
        and digest_value(rows) == manifest["target_digest"],
    }


def atlas_manifest_state():
    manifest = load(ATLAS_MANIFEST)
    panel = load("theory158-supplement-atlas-integration-panel.json")["atlas"]
    file_exact = {
        name: digest_file(ROOT / row["path"]) == row["file_sha256"]
        for name, row in manifest["deltas"].items()
    }
    target_counts = {
        name: row["target_length"] for name, row in manifest["collections"].items()
    }
    delta_counts = {
        name: row["delta_length"] for name, row in manifest["collections"].items()
    }
    return {
        "counts": target_counts,
        "records": sum(target_counts.values()),
        "delta_counts": delta_counts,
        "supplement_records": sum(delta_counts.values()),
        "manifest_sha256": digest_file(ROOT / ATLAS_MANIFEST),
        "parent_manifest_exact": digest_file(ROOT / manifest["parent_manifest"])
        == manifest["parent_manifest_sha256"],
        "delta_files_exact": file_exact,
        "panel_exact": panel["global_counts"] == target_counts
        and panel["digest"] == manifest["target_semantic_digest"],
        "target_semantic_digest": manifest["target_semantic_digest"],
    }


def independent_state(fresh: bool = False):
    original = (
        original_independent_compute()
        if fresh
        else load("theory158-independent-reconstruction.json")
    )
    supplement = (
        supplement_independent_compute()
        if fresh
        else load("theory158-supplement-independent-reconstruction.json")
    )
    return {
        "original": {
            "checks": original["check_count"],
            "failures": list(original["failures"]),
            "sections": original["section_counts"],
            "audit": original_independent_audit(),
        },
        "supplement": {
            "checks": supplement["check_count"],
            "failures": list(supplement["failures"]),
            "sections": supplement["section_counts"],
            "audit": supplement_independent_audit(),
        },
    }


def formal_state(fresh: bool = False):
    original = original_formal() if fresh else load("theory158-formal-panel.json")
    supplement = supplement_formal() if fresh else load("theory158-supplement-formal-panel.json")
    return {
        "original": {
            "theorems": original["theorem_count"],
            "scope_separators": original["scope_count"],
            "warning_free": original["warning_free"],
            "sha256": original["sha256"],
        },
        "supplement": {
            "theorems": supplement["theorem_count"],
            "scope_separators": supplement["scope_count"],
            "warning_free": supplement["warning_free"],
            "sha256": supplement["sha256"],
        },
    }


def document_state(*, include_closure: bool):
    typed = typed_state()
    roadmap = roadmap_state()
    synthesis = all_markers(
        "theory158-completion-synthesis.md",
        (
            "Claim 158.259",
            "five smooth complete toric fixtures",
            "\\operatorname{Gr}(2,5)",
            "\\mathbb Z/5",
            "nine candidates",
            "179,605 unique records",
            "Work2 response complex",
            "Classic Hodge still lacks",
            "Freeze evidence, not ontology",
        ),
    )
    theory = all_markers(
        "theory-158.md",
        (
            "Completion supplement: finite receivers promised by the charter",
            "\\mathbb P^1\\times\\mathbb P^1",
            "A^*(\\operatorname{Gr}(2,5))",
            "storage-hostile algebra",
            "8,880 productions",
            "179,605 unique records",
            "Classic Hodge",
            "Freeze evidence, not ontology",
        ),
    )
    closure = None
    if include_closure:
        closure = all_markers(
            "theory158-actual-closure.md",
            (
                "Claim 158.260",
                "All 259 preceding Theory 158 receipts",
                "8,880-production",
                "179,605-record",
                "proves no global benchmark",
                "Freeze evidence, not ontology",
            ),
        )
    return {
        "typed": typed,
        "roadmap": roadmap,
        "synthesis": synthesis,
        "theory_appendix": theory,
        "closure": closure,
    }


def benchmark_gaps():
    return {
        "classic_Hodge_arbitrary_cycle_pass": False,
        "categorical_Kahler_all_Hilbert_dagger_comparison": False,
        "higher_rank_discrete_Lie_lattice_transfer": False,
        "singular_fan_Klyachko": False,
        "Work2_to_Gr25_chain_map": False,
        "measured_hardware_cost": False,
        "universal_residual_bicategory": False,
    }


def compact_chain(last: int):
    state = chain(last)
    return {
        "range": state["range"],
        "count": state["count"],
        "all_exact": state["all_exact"],
        "bad_works": [row["work"] for row in state["rows"] if not row["exact"]],
    }


def compute(last: int, *, fresh: bool = False):
    assurance = load("theory158-supplement-assurance-panel.json")
    reflection = load("theory158-supplement-reflection-panel.json")
    federation = (
        multiscale_compute(write=False)
        if fresh
        else load("theory158-supplement-multiscale-panel.json")
    )
    return {
        "chain": compact_chain(last),
        "sources": source_state(),
        "independent": independent_state(fresh=fresh),
        "formal": formal_state(fresh=fresh),
        "hostile": {
            "count": assurance["hostile_count"],
            "all_pass": assurance["all_hostile_pass"],
        },
        "grammar": grammar_state(reconstruct=True),
        "atlas": atlas_manifest_state(),
        "federation": federation,
        "reflection": {
            "candidates": len(reflection["loop"]["candidates"]),
            "macros": len(reflection["loop"]["macros"]),
            "round_layer_counts": [
                [len(layer) for layer in row["layers"]]
                for row in reflection["loop"]["rounds"]
            ],
            "promotions": reflection["loop"]["promotion_count"],
            "cap_contact": reflection["cap_contact"],
        },
        "documents": document_state(include_closure=last >= 8359),
        "benchmark_gaps": benchmark_gaps(),
        "python": python_compile(),
        "historical_work_replays": 0,
    }


def component_checks(data):
    original = data["independent"]["original"]
    supplement = data["independent"]["supplement"]
    formal = data["formal"]
    atlas = data["atlas"]
    federation = data["federation"]
    documents = data["documents"]
    reflection = data["reflection"]
    return {
        "two_sources_exact": len(data["sources"]) == 2
        and all(row["exact"] for row in data["sources"]),
        "independent663": original["checks"] == 663
        and not original["failures"]
        and original["audit"]["clean"],
        "independent501": supplement["checks"] == 501
        and not supplement["failures"]
        and supplement["audit"]["clean"],
        "formal155_32": formal["original"]["theorems"] == 155
        and formal["original"]["scope_separators"] == 32
        and formal["original"]["warning_free"],
        "formal64_18": formal["supplement"]["theorems"] == 64
        and formal["supplement"]["scope_separators"] == 18
        and formal["supplement"]["warning_free"],
        "hostile134": data["hostile"]["count"] == 134
        and data["hostile"]["all_pass"],
        "grammar8880": data["grammar"]["parent"] == 8728
        and data["grammar"]["delta"] == 152
        and data["grammar"]["target"] == 8880
        and data["grammar"]["parent_manifest_exact"]
        and data["grammar"]["delta_exact"]
        and data["grammar"]["recursive_exact"],
        "atlas179605": atlas["counts"] == EXPECTED_COUNTS
        and atlas["records"] == 179605
        and atlas["supplement_records"] == 358
        and atlas["parent_manifest_exact"]
        and all(atlas["delta_files_exact"].values())
        and atlas["panel_exact"],
        "federation358": federation["atlas_records_virtual"] == 179605
        and federation["lazy_handles"] == 358
        and federation["payloads_copied"] == 0
        and federation["recursive_exact"]
        and federation["SQLite_exact"]
        and federation["default_driver"],
        "documents": all(
            value
            for section in (documents["typed"], documents["roadmap"])
            for key, value in section.items()
            if key != "digest"
        )
        and documents["synthesis"]
        and documents["theory_appendix"],
        "reflection_bounded": reflection["candidates"] == 9
        and reflection["macros"] == 15
        and reflection["round_layer_counts"] == [[4, 3, 1], [0, 0, 1], [0, 0, 0]]
        and reflection["promotions"] == 0
        and not any(reflection["cap_contact"].values()),
        "global_gaps_explicit": len(data["benchmark_gaps"]) == 7
        and not any(data["benchmark_gaps"].values()),
        "python_warning_free": data["python"]["clean"]
        and data["python"]["files"] >= 23,
        "no_replay": data["historical_work_replays"] == 0,
    }


def checks(work: int, data):
    selected = component_checks(data)
    selected.update(
        {
            "prefix_exact": data["chain"]["all_exact"]
            and data["chain"]["count"] == work - 8101
            and data["chain"]["range"] == [8101, work - 1]
            and not data["chain"]["bad_works"],
            "closure_document": work == 8359 or data["documents"]["closure"],
        }
    )
    return {**phase_common(work, ENTRIES[work][0]), **selected}


def run(work: int, write: bool = False):
    data = compute(work - 1, fresh=False)
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if write:
        PANELS[work].write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    if result["failures"]:
        raise SystemExit(result)
    return result


def postcommit():
    data = compute(8360, fresh=True)
    atlas = fast_materialize(ATLAS_MANIFEST)
    atlas_counts = {name: len(atlas[name]) for name in EXPECTED_COUNTS}
    atlas_unique = all(
        len({row["id"] for row in atlas[name]}) == len(atlas[name])
        for name in EXPECTED_COUNTS
    )
    status = subprocess.check_output(
        ["git", "status", "--short"], cwd=ROOT, text=True
    ).strip()
    final_checks = {
        **component_checks(data),
        "all260_receipts": data["chain"]["all_exact"]
        and data["chain"]["range"] == [8101, 8360]
        and data["chain"]["count"] == 260,
        "atlas_fresh_counts": atlas_counts == EXPECTED_COUNTS,
        "atlas_fresh_unique": atlas_unique,
        "atlas_fresh_digest": digest_value(atlas)
        == data["atlas"]["target_semantic_digest"],
        "closure_document": data["documents"]["closure"],
        "worktree_clean": not status,
    }
    failed = [name for name, passed in final_checks.items() if not passed]
    return {
        "checks": final_checks,
        "check_count": len(final_checks),
        "failures": failed,
        "passed": len(final_checks) - len(failed),
        "chain": data["chain"],
        "atlas_counts": atlas_counts,
        "fresh_independent_checks": [
            data["independent"]["original"]["checks"],
            data["independent"]["supplement"]["checks"],
        ],
        "fresh_formal_theorems": [
            data["formal"]["original"]["theorems"],
            data["formal"]["supplement"]["theorems"],
        ],
        "historical_work_replays": 0,
    }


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
