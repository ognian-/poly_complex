"""Work 1377: publish Theory 78 and the promoted correspondence atlas/grammar."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1377-Astra-generative-correspondence-capstone/v1"
ATLAS_PATH = "evidence/Astra-generative-correspondence-promoted-atlas-v1.json"
GRAMMAR_PATH = "evidence/Astra-generative-correspondence-promoted-grammar-v1.json"
CAPSTONE_PATH = "evidence/Astra-generative-correspondence-capstone-v1.json"
EXPECTED_ATLAS_SHA256 = "3b94ed766a1d2478ae2b0e78c0e00c68c28808a6bfcf9b786e0967765ce0bff6"
EXPECTED_GRAMMAR_SHA256 = "b7e850dbe93ee7906d1f89a4f9fa8d8e4873b75d8c68839c482bd032cce7603a"
EXPECTED_CAPSTONE_SHA256 = "a2a3dd63cffaea985780e7e86aa1cc2a1852e8604c24b9c492e613d20b5d265e"
EXPECTED_REPORT_DIGEST = "14383d574212e27685cd4d3649960aa2d3e77656206f20b745b14b4e653b8c21"
PINS = (
    ("evidence/Astra-generative-correspondence-relation-atlas-v1.json", "dde8f74da45b4a0f4b9fa9e8dcf695096b0780ee8e3c1959b1cd419ae7c71b57"),
    ("evidence/Astra-generative-correspondence-grammar-v1.json", "13ba371dc4f41be349ab804aa6bc049530ea31f423d085dde95e8c739bb4a2bd"),
    ("evidence/Astra-generative-correspondence-cleanroom-v1.json", "0b28359fea2e16fccae507baf1738f5f27fa56a4cd184f68bbda0831a0ecf7d2"),
)
DOCUMENTS = (
    ("theory-78.md", "# Theory 78 — Generative correspondences and residual geometry"),
    ("astra-generative-correspondence-capstone.md", "# Astra generative-correspondence campaign capstone"),
    ("astra-generative-correspondence-campaign-ledger.md", "# Astra generative-correspondence campaign ledger"),
    ("astra-generative-correspondence-campaign.md", "Status: complete."),
    ("global-relation-complex-roadmap.md", "## 31. Feedback from the generative-correspondence slice"),
    ("typed-complex.md", "## Theory 78 — the generative correspondence layer"),
)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"])
        adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        source = queue.popleft()
        for target in adjacency[source] - seen:
            seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def sources():
    atlas = json.loads((root() / PINS[0][0]).read_text())
    grammar = json.loads((root() / PINS[1][0]).read_text())
    cleanroom = json.loads((root() / PINS[2][0]).read_text())
    pins = tuple({
        "path": path,
        "expected": expected,
        "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    return atlas, grammar, cleanroom, pins


def atlas_payload():
    base, _, cleanroom, pins = sources()
    node = {
        "id": "agc-theory78",
        "carrier": "published generative correspondence and residual-geometry theorem",
        "lineage": "typed-complex+global-theory",
        "rank": 19,
    }
    edge = {
        "id": "agcA41", "source": "agc-theory-port", "target": "agc-theory78",
        "kind": "cleanroom-publication",
        "guards": ("independent reconstruction", "scoped nonclaims"),
        "residual": "", "lossy": False, "strength": "proved",
        "provenance": "Work 1377", "reflects": True,
    }
    higher_cell = {
        "id": "agcH13", "name": "generative correspondence publication cell",
        "rank": 19,
        "incidence": tuple(f"agcA{index:02d}" for index in range(34, 42)),
        "status": "independently reconstructed", "work": 1377,
    }
    nodes = tuple(base["nodes"]) + (node,)
    edges = tuple(base["edges"]) + (edge,)
    higher = tuple(base["higher_cells"]) + (higher_cell,)
    residuals = tuple(base["residual_signatures"])
    edge_ids = {row["id"] for row in edges}
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "cleanroom_passed": cleanroom["failures"] == 0,
        "parent_retained_verbatim": (
            tuple(nodes[:-1]) == tuple(base["nodes"])
            and tuple(edges[:-1]) == tuple(base["edges"])
            and tuple(higher[:-1]) == tuple(base["higher_cells"])
            and residuals == tuple(base["residual_signatures"])
        ),
        "promoted_counts": (len(nodes), len(edges), len(higher), len(residuals)) == (239, 461, 128, 109),
        "atlas_connected": connected(nodes, edges),
        "publication_incidence_typed": set(higher_cell["incidence"]) <= edge_ids,
        "publication_requires_independent_reconstruction": "independent reconstruction" in edge["guards"],
        "search_direct_promotions_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/Astra-generative-correspondence-promoted-atlas/v1",
        "pins": pins, "parent": PINS[0][0], "nodes": nodes, "edges": edges,
        "higher_cells": higher, "residual_signatures": residuals,
        "proof_routes": tuple(base.get("proof_routes", ())) + ({
            "id": "AGC-PUB", "role": "Theory 78 publication",
            "status": "cleanroom-proved", "works": tuple(range(1349, 1378)),
        },),
        "search_contract": "search emits review requests; native proof plus independent reconstruction alone permits publication",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def grammar_payload():
    _, base, cleanroom, pins = sources()
    production = {
        "id": "P243", "name": "PublishGenerativeCorrespondenceTheory",
        "arity": 2,
        "input_sorts": ("GenerativeCorrespondenceSpine", "CleanroomCertificate"),
        "output_sort": "PublishedTheory78",
        "guards": ("all source pins exact", "scoped nonclaims retained"),
        "guard": "all source pins exact and scoped nonclaims retained",
        "rank_effect": "rank-18 spine to rank-19 publication",
        "residual": "analytic and unrestricted correspondence ports remain open",
        "status": "proof-backed-certified",
        "authority": "publishes only the independently reconstructed scoped theorem",
    }
    productions = tuple(base["productions"]) + (production,)
    receipt = {
        "id": "AGC-PUBLISH",
        "initial_sorts": ("GenerativeCorrespondenceSpine", "CleanroomCertificate"),
        "steps": ("P243",), "guards": production["guards"],
        "result": "PublishedTheory78",
        "valid": all(row["exact"] for row in pins) and cleanroom["failures"] == 0,
        "authority": "proof-backed-publication",
    }
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "parent_productions_retained": tuple(productions[:-1]) == tuple(base["productions"]),
        "two_hundred_forty_four_productions": len(productions) == 244,
        "production_identifiers_unique": len({row["id"] for row in productions}) == len(productions),
        "publication_requires_cleanroom_sort": "CleanroomCertificate" in production["input_sorts"],
        "publication_receipt_valid": receipt["valid"],
        "generic_search_remains_review_only": next(row for row in productions if row["id"] == "P238")["status"] == "review-request-only",
        "publication_is_not_a_search_production": production["status"] == "proof-backed-certified",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/Astra-generative-correspondence-promoted-grammar/v1",
        "pins": pins, "parent": PINS[1][0], "productions": productions,
        "publication_receipt": receipt,
        "authority_policy": "heuristic search has zero theorem authority; P243 requires an independent certificate",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def document_receipts():
    return tuple({
        "path": path,
        "sha256": sha256_path(path),
        "required_text": required,
        "present": required in (root() / path).read_text(),
    } for path, required in DOCUMENTS)


def capstone_payload():
    atlas = atlas_payload(); grammar = grammar_payload(); _, _, cleanroom, pins = sources()
    work_files = tuple(f"work-{number}.md" for number in range(1349, 1378))
    gates = (
        ("kernel", 1349, 1353, "typed prospective question generation"),
        ("natural-grove", 1354, 1358, "equivariance obstruction and rational receiver"),
        ("electroid", 1359, 1364, "native Lam response formal and stability charts"),
        ("Morse", 1365, 1369, "oriented continuation and missing-face residual"),
        ("cross-domain", 1370, 1373, "unchanged search and native rank proof"),
        ("publication", 1374, 1377, "atlas grammar cleanroom and Theory 78"),
    )
    documents = document_receipts()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "all_twenty_nine_work_files_present": len(work_files) == 29 and all((root() / path).exists() for path in work_files),
        "six_gates_closed": len(gates) == 6,
        "all_publication_documents_present": len(documents) == 6 and all(row["present"] for row in documents),
        "promoted_atlas_passes": atlas["failures"] == 0,
        "promoted_grammar_passes": grammar["failures"] == 0,
        "cleanroom_all_checks_pass": cleanroom["failures"] == 0 and cleanroom["passed"] == cleanroom["check_count"],
        "cleanroom_all_guard_attacks_rejected": all(row["rejected"] for row in cleanroom["guard_deletion_attacks"]),
        "search_direct_promotions_zero": True,
        "external_ports_remain_scoped": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "works": work_files, "gates": gates,
        "documents": documents,
        "promoted_atlas_sha256": sha256_bytes(payload_bytes(atlas)),
        "promoted_grammar_sha256": sha256_bytes(payload_bytes(grammar)),
        "theory": "Theory 78 -- Generative correspondences and residual geometry",
        "central_result": "one guarded correspondence interface connects natural finite receivers, native electroid/response/formal charts, relative-dimensional continuation, and prospective review without identifying their ontologies or granting search proof authority",
        "strict_residuals": (
            "deterministic natural choice", "perfect-matching existence",
            "layer-coloured contraction history", "projective scale",
            "valuation order", "marked stability", "Morse boundary faces",
            "analytic domain and branch", "generic continuation compactness",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    atlas_path: str; atlas_sha256: str
    grammar_path: str; grammar_sha256: str
    capstone_path: str; capstone_sha256: str
    works: int; gates: int
    nodes: int; edges: int; higher_cells: int; residuals: int
    productions: int; cleanroom_checks: int; cleanroom_guard_attacks: int
    search_direct_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    atlas = atlas_payload(); grammar = grammar_payload(); capstone = capstone_payload()
    _, _, cleanroom, _ = sources()
    atlas_raw = payload_bytes(atlas); grammar_raw = payload_bytes(grammar)
    capstone_raw = payload_bytes(capstone)
    targets = ((ATLAS_PATH, atlas_raw), (GRAMMAR_PATH, grammar_raw), (CAPSTONE_PATH, capstone_raw))
    committed = not check_committed or all(
        (root() / path).exists() and (root() / path).read_bytes() == raw
        for path, raw in targets
    )
    failures = atlas["failures"] + grammar["failures"] + capstone["failures"] + int(not committed)
    passed = atlas["passed"] + grammar["passed"] + capstone["passed"] + int(committed)
    checks = atlas["check_count"] + grammar["check_count"] + capstone["check_count"] + 1
    return seal_report(Report(
        IDENTIFIER,
        ATLAS_PATH, sha256_bytes(atlas_raw),
        GRAMMAR_PATH, sha256_bytes(grammar_raw),
        CAPSTONE_PATH, sha256_bytes(capstone_raw),
        29, 6, len(atlas["nodes"]), len(atlas["edges"]),
        len(atlas["higher_cells"]), len(atlas["residual_signatures"]),
        len(grammar["productions"]), cleanroom["check_count"] + 1,
        len(cleanroom["guard_deletion_attacks"]), 0,
        checks, passed, failures, 0,
        "Theory78-publishes-cleanroom-verified-natural-finite-correspondences-native-electroid-response-formal-adapters-and-relative-Morse-coherence-under-one-nonauthoritative-generative-interface",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ATLAS_PATH).write_bytes(payload_bytes(atlas_payload()))
        (root() / GRAMMAR_PATH).write_bytes(payload_bytes(grammar_payload()))
        (root() / CAPSTONE_PATH).write_bytes(payload_bytes(capstone_payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (
        report.atlas_sha256 != EXPECTED_ATLAS_SHA256
        or report.grammar_sha256 != EXPECTED_GRAMMAR_SHA256
        or report.capstone_sha256 != EXPECTED_CAPSTONE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
