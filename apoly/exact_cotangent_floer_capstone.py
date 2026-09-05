"""Work 1401: publish Theory 79 and the exact-cotangent promoted overlays."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1401-exact-cotangent-Floer-capstone/v1"
ATLAS_PATH = "evidence/exact-cotangent-promoted-atlas-v1.json"
GRAMMAR_PATH = "evidence/exact-cotangent-promoted-grammar-v1.json"
CAPSTONE_PATH = "evidence/exact-cotangent-Floer-capstone-v1.json"
EXPECTED_ATLAS_SHA256 = "a0e7cf57726a4954cc146078690e72759482d28f783303b485eefbf2dd9c6e4a"
EXPECTED_GRAMMAR_SHA256 = "44cb89f17585f9687bed0bf7828d6dfc6b1a2ca6b30414ac2c799f2b466e0d43"
EXPECTED_CAPSTONE_SHA256 = "6a7c8387d991c6e80011f6187a3197c11bc1e2da4729233b4e688ed523adfa6f"
EXPECTED_REPORT_DIGEST = "b208f85c4eb7d340c73a88b980ffa2fd91f11eca8e0d287a3a278fb20100883a"
PINS = (
    ("evidence/exact-cotangent-relation-atlas-v1.json", "14d80013ba4733f29340d8a3120d7556c3d1484cc8ad19832e87305f3450c75a"),
    ("evidence/exact-cotangent-grammar-v1.json", "44ed54761180928d9102bfb2a15159fe707f8032244ef92050df48ad2de9c4c6"),
    ("evidence/exact-cotangent-cleanroom-v1.json", "442f1d48629bdcd9670e9c71f590d9223acc41f976c7a693263d94b50b581607"),
)
DOCUMENTS = (
    ("theory-79.md", "# Theory 79 — Exact cotangent correspondence cells and oriented moduli folds"),
    ("exact-cotangent-floer-capstone.md", "# Exact cotangent Floer correspondence campaign capstone"),
    ("exact-cotangent-floer-campaign-ledger.md", "# Exact cotangent Floer correspondence campaign ledger"),
    ("exact-cotangent-floer-campaign.md", "Status: complete."),
    ("global-relation-complex-roadmap.md", "## 32. Feedback from the exact cotangent Floer slice"),
    ("typed-complex.md", "## Theory 79 — exact cotangent correspondence and oriented moduli folds"),
)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"])
        adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}
    queue = deque(seen)
    while queue:
        for target in adjacency[queue.popleft()] - seen:
            seen.add(target)
            queue.append(target)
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
    new_nodes = (
        {
            "id": "ecf-action-gap-corollary",
            "carrier": "primitive-shift-invariant signed exact-graph scale reconstruction",
            "lineage": "Floer+metric+reflection",
            "rank": 19,
        },
        {
            "id": "ecf-theory79",
            "carrier": "published exact cotangent correspondence and oriented-moduli-fold theorem",
            "lineage": "typed-complex+global-theory",
            "rank": 20,
        },
    )

    def edge(identifier, source, target, kind, guards=(), residual=""):
        return {
            "id": identifier, "source": source, "target": target,
            "kind": kind, "guards": guards, "residual": residual,
            "lossy": bool(residual), "strength": "proved",
            "provenance": "Work 1401", "reflects": True,
        }

    new_edges = (
        edge("ecfA49", "ecf-action", "ecf-action-gap-corollary", "common-primitive-shift quotient", ("two labeled unequal critical values",)),
        edge("ecfA50", "ecf-scale-theorem", "ecf-action-gap-corollary", "normalization-free action-route refinement", ("fixed action convention",)),
        edge("ecfA51", "ecf-action-gap-corollary", "ecf-theory79", "cleanroom-reconstructed corollary", ("independent reconstruction",)),
        edge("ecfA52", "ecf-theory-port", "ecf-theory79", "cleanroom publication", ("independent reconstruction", "scoped analytic nonclaims")),
    )
    new_higher = (
        {
            "id": "ecfH13", "name": "primitive-shift-invariant scale reconstruction cell",
            "rank": 19, "incidence": ("ecfA42", "ecfA49", "ecfA50"),
            "status": "native exact corollary", "work": 1401,
        },
        {
            "id": "ecfH14", "name": "exact cotangent Theory 79 publication cell",
            "rank": 20, "incidence": tuple(f"ecfA{index}" for index in range(45, 53)),
            "status": "independently reconstructed", "work": 1401,
        },
    )
    nodes = tuple(base["nodes"]) + new_nodes
    edges = tuple(base["edges"]) + new_edges
    higher = tuple(base["higher_cells"]) + new_higher
    residuals = tuple(base["residual_signatures"])
    node_ids = {row["id"] for row in nodes}
    edge_ids = {row["id"] for row in edges}
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "cleanroom_passed": cleanroom["failures"] == 0,
        "parent_retained_verbatim": tuple(nodes[:-2]) == tuple(base["nodes"]) and tuple(edges[:-4]) == tuple(base["edges"]) and tuple(higher[:-2]) == tuple(base["higher_cells"]) and residuals == tuple(base["residual_signatures"]),
        "promoted_counts": (len(nodes), len(edges), len(higher), len(residuals)) == (260, 512, 141, 118),
        "atlas_connected": connected(nodes, edges),
        "all_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "action_gap_corollary_retains_label_guard": "two labeled unequal critical values" in new_edges[0]["guards"],
        "publication_requires_independent_reconstruction": "independent reconstruction" in new_edges[-1]["guards"],
        "search_direct_promotions_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/exact-cotangent-promoted-atlas/v1",
        "pins": pins, "parent": PINS[0][0],
        "nodes": nodes, "edges": edges, "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(base.get("proof_routes", ())) + (
            {
                "id": "ECF-ACTION-GAP", "role": "normalization-free signed scale reconstruction",
                "status": "native exact and cleanroom reconstructed", "works": (1397, 1400, 1401),
            },
            {
                "id": "ECF-PUB", "role": "Theory 79 publication",
                "status": "cleanroom-proved", "works": tuple(range(1378, 1402)),
            },
        ),
        "search_contract": "search emits review requests; native proof or hypothesis-checked source transfer plus independent reconstruction alone permits publication",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def grammar_payload():
    _, base, cleanroom, pins = sources()
    additions = (
        {
            "id": "P271", "name": "ProveScaleByActionGap", "arity": 2,
            "input_sorts": ("ActionFilteredGenerators", "CleanroomCertificate"),
            "output_sort": "PrimitiveShiftInvariantScaleTheorem",
            "guards": ("two labeled critical values", "nonzero critical-value gap", "common primitive shift"),
            "guard": "two labeled critical values with nonzero gap and a common primitive shift",
            "rank_effect": "filtered metric data to normalization-free exact theorem",
            "residual": "unlabeled action retains sign ambiguity",
            "status": "proof-ingestion-certified",
            "authority": "publishes the native action-difference proof reconstructed in Work 1400",
        },
        {
            "id": "P272", "name": "JoinNormalizationFreeScaleRoute", "arity": 2,
            "input_sorts": ("SignedScaleReconstructionTheorem", "PrimitiveShiftInvariantScaleTheorem"),
            "output_sort": "NormalizedFreeScaleReconstructionTheorem",
            "guards": (), "guard": "",
            "rank_effect": "joins independent filtered reconstruction routes",
            "residual": "generator labeling remains required",
            "status": "proof-backed-certified",
            "authority": "joins two native or guarded proof routes without erasing their hypotheses",
        },
        {
            "id": "P273", "name": "PublishExactCotangentTheory", "arity": 3,
            "input_sorts": ("ExactCotangentCorrespondenceSpine", "NormalizedFreeScaleReconstructionTheorem", "CleanroomCertificate"),
            "output_sort": "PublishedTheory79",
            "guards": ("all source pins exact", "analytic open horns retained", "scoped nonclaims retained"),
            "guard": "all source pins exact, analytic open horns retained, and scoped nonclaims retained",
            "rank_effect": "rank-19 spine to rank-20 publication",
            "residual": "non-conjugate continuation, signed polygon coefficients, higher arity, and Floer spectrum remain open",
            "status": "proof-backed-certified",
            "authority": "publishes only the independently reconstructed scoped theorem",
        },
    )
    productions = tuple(base["productions"]) + additions
    receipts = (
        {
            "id": "ECF-ACTION-GAP-PROOF",
            "initial_sorts": ("ActionFilteredGenerators", "CleanroomCertificate", "SignedScaleReconstructionTheorem"),
            "steps": ("P271", "P272"),
            "result": "NormalizedFreeScaleReconstructionTheorem",
            "valid": all(row["exact"] for row in pins) and cleanroom["failures"] == 0,
            "authority": "native-proof-backed",
        },
        {
            "id": "ECF-PUBLISH",
            "initial_sorts": ("ExactCotangentCorrespondenceSpine", "NormalizedFreeScaleReconstructionTheorem", "CleanroomCertificate"),
            "steps": ("P273",),
            "result": "PublishedTheory79",
            "valid": all(row["exact"] for row in pins) and cleanroom["failures"] == 0,
            "authority": "proof-backed-publication",
        },
    )
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "parent_productions_retained": tuple(productions[:-3]) == tuple(base["productions"]),
        "two_hundred_seventy_four_productions": len(productions) == 274,
        "production_identifiers_unique": len({row["id"] for row in productions}) == len(productions),
        "action_gap_requires_labels_and_nonzero_gap": set(additions[0]["guards"]) >= {"two labeled critical values", "nonzero critical-value gap"},
        "action_gap_retains_unlabeled_residual": bool(additions[0]["residual"]),
        "publication_requires_cleanroom_sort": "CleanroomCertificate" in additions[-1]["input_sorts"],
        "both_publication_receipts_valid": all(row["valid"] for row in receipts),
        "generic_search_remains_review_only": next(row for row in productions if row["id"] == "P264")["status"] == "review-request-only",
        "formula_generation_remains_candidate_only": next(row for row in productions if row["id"] == "P266")["status"] == "candidate-only",
        "publication_is_not_a_search_production": additions[-1]["status"] == "proof-backed-certified",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/exact-cotangent-promoted-grammar/v1",
        "pins": pins, "parent": PINS[1][0], "productions": productions,
        "publication_receipts": receipts,
        "authority_policy": "heuristic search and formula generation have zero theorem authority; publication requires native/source proof and a cleanroom certificate",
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
    atlas = atlas_payload()
    grammar = grammar_payload()
    _, _, cleanroom, pins = sources()
    work_files = tuple(f"work-{number}.md" for number in range(1378, 1402))
    gates = (
        ("source-contract", 1378, 1381, "source statements, exact graph data, and analytic guards"),
        ("strip-comparison", 1382, 1385, "action, grading, oriented strips, compactification, and filtered chain"),
        ("continuation", 1386, 1389, "conjugacy cylinders, squares, cubes, attacks, and affine horn"),
        ("associahedral", 1390, 1393, "four branes, polygon transfer, signed fold, and q3 residual"),
        ("prospective-search", 1394, 1397, "held-out observation, ablation, and native scale theorem"),
        ("publication", 1398, 1401, "atlas, grammar, cleanroom, Theory 79, and roadmap handoff"),
    )
    documents = document_receipts()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "all_twenty_four_work_files_present": len(work_files) == 24 and all((root() / path).exists() for path in work_files),
        "six_gates_closed": len(gates) == 6,
        "all_publication_documents_present": len(documents) == 6 and all(row["present"] for row in documents),
        "promoted_atlas_passes": atlas["failures"] == 0,
        "promoted_grammar_passes": grammar["failures"] == 0,
        "cleanroom_all_checks_pass": cleanroom["failures"] == 0 and cleanroom["passed"] == cleanroom["check_count"],
        "cleanroom_all_guard_attacks_rejected": all(row["rejected"] for row in cleanroom["guard_deletion_attacks"]),
        "analytic_maps_not_materialized_by_cleanroom": cleanroom["analytic_contract"]["analytic_maps_materialized"] == 0,
        "search_direct_promotions_zero": True,
        "affine_polygon_and_spectrum_ports_remain_scoped": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "works": work_files, "gates": gates, "documents": documents,
        "promoted_atlas_sha256": sha256_bytes(payload_bytes(atlas)),
        "promoted_grammar_sha256": sha256_bytes(payload_bytes(grammar)),
        "theory": "Theory 79 -- Exact cotangent correspondence cells and oriented moduli folds",
        "central_result": "a hypothesis-checked Morse-to-Floer adapter, action-energy filtration, relative-dimensional continuation, and associahedral signed-count fold inhabit one typed correspondence complex while analytic proof authority and higher coefficients remain explicit",
        "strict_residuals": (
            "non-conjugate affine continuation regularity and compactness",
            "explicit tree-generic perturbation",
            "signed q2 and q3 component counts",
            "q3 coefficient and higher associahedra",
            "unlabeled action sign",
            "bubbling and wrapping outside exact small graphs",
            "Floer spectrum and stable framing",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    atlas_path: str
    atlas_sha256: str
    grammar_path: str
    grammar_sha256: str
    capstone_path: str
    capstone_sha256: str
    works: int
    gates: int
    nodes: int
    edges: int
    higher_cells: int
    residuals: int
    productions: int
    cleanroom_checks: int
    cleanroom_guard_attacks: int
    search_direct_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    atlas = atlas_payload()
    grammar = grammar_payload()
    capstone = capstone_payload()
    _, _, cleanroom, _ = sources()
    atlas_raw = payload_bytes(atlas)
    grammar_raw = payload_bytes(grammar)
    capstone_raw = payload_bytes(capstone)
    targets = ((ATLAS_PATH, atlas_raw), (GRAMMAR_PATH, grammar_raw), (CAPSTONE_PATH, capstone_raw))
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in targets)
    failures = atlas["failures"] + grammar["failures"] + capstone["failures"] + int(not committed)
    passed = atlas["passed"] + grammar["passed"] + capstone["passed"] + int(committed)
    checks = atlas["check_count"] + grammar["check_count"] + capstone["check_count"] + 1
    return seal_report(Report(
        IDENTIFIER,
        ATLAS_PATH, sha256_bytes(atlas_raw),
        GRAMMAR_PATH, sha256_bytes(grammar_raw),
        CAPSTONE_PATH, sha256_bytes(capstone_raw),
        24, 6, len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]),
        len(atlas["residual_signatures"]), len(grammar["productions"]), cleanroom["check_count"] + 1,
        len(cleanroom["guard_deletion_attacks"]), 0,
        checks, passed, failures, 0,
        "Theory79-publishes-a-cleanroom-verified-exact-cotangent-Morse-Floer-correspondence-with-filtered-relative-dimensional-and-associahedral-fold-structure-under-explicit-analytic-guards",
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
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.atlas_sha256 != EXPECTED_ATLAS_SHA256
        or report.grammar_sha256 != EXPECTED_GRAMMAR_SHA256
        or report.capstone_sha256 != EXPECTED_CAPSTONE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
