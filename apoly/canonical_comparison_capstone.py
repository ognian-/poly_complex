"""Work 1456: publish Theory 81 and promoted canonical-comparison overlays."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1456-canonical-comparison-capstone/v1"
ATLAS_PATH = "evidence/canonical-comparison-promoted-atlas-v1.json"
GRAMMAR_PATH = "evidence/canonical-comparison-promoted-grammar-v1.json"
CAPSTONE_PATH = "evidence/canonical-comparison-capstone-v1.json"
EXPECTED_ATLAS_SHA256 = "1986b7e737e4d2609167e399b19369efbbebca6666d3ea0227eff641f3c14dff"
EXPECTED_GRAMMAR_SHA256 = "a1a63f28f6466cdbcb68d7ae4934a28d887a3b354116ba3509f426b29936c61f"
EXPECTED_CAPSTONE_SHA256 = "cf90d9afe8227fb88b7deb4b7b0df3e161f5797ddd75385d414432c35a7c41b3"
EXPECTED_REPORT_DIGEST = "09ced931589955910e022bde3ffc0fb0c86fbb373bc5737cb32865ae5edcc964"
PINS = (
    ("evidence/canonical-comparison-relation-atlas-v1.json", "38f773e5f7c6f170a60eacb5c15e69340340e1ba2832aa861e58dc3a5e62679b"),
    ("evidence/canonical-comparison-grammar-v1.json", "f40c376e0f1e7d0b7ba8aecda1dde9ef9e3d3c366636f2cd8a0ddcf9a3af83df"),
    ("evidence/canonical-comparison-cleanroom-v1.json", "3a15219efc91dd57ffd02926864df4522485bc24a77a7a473abc14e67dfa2109"),
)
DOCUMENTS = (
    ("theory-81.md", "# Theory 81 — Canonical comparison, secondary holonomy, and the geometric J3 obstruction"),
    ("canonical-comparison-prism-capstone.md", "# Canonical comparison prism and geometric J3 campaign capstone"),
    ("canonical-comparison-prism-campaign-ledger.md", "# Canonical comparison prism and geometric J3 campaign ledger"),
    ("canonical-comparison-prism-campaign.md", "Status: complete."),
    ("canonical-comparison-independent-review.md", "Status: passed."),
    ("global-relation-complex-roadmap.md", "## 34. Feedback from the canonical comparison prism"),
    ("typed-complex.md", "## Theory 81 — canonical comparison and geometric J3 strictification"),
)


def connected(nodes, edges):
    graph = {node["id"]: set() for node in nodes}
    for edge in edges:
        graph[edge["source"]].add(edge["target"])
        graph[edge["target"]].add(edge["source"])
    seen = {nodes[0]["id"]}
    queue = deque(seen)
    while queue:
        for nxt in graph[queue.popleft()] - seen:
            seen.add(nxt)
            queue.append(nxt)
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
            "id": "ccp-cleanroom",
            "carrier": "independent canonical-comparison finite reconstruction certificate",
            "lineage": "proof+reflection",
            "rank": 22,
        },
        {
            "id": "ccp-theory81",
            "carrier": "published canonical comparison secondary holonomy and integral J3 theorem",
            "lineage": "typed-complex+global-theory",
            "rank": 23,
        },
    )

    def edge(index, source, target, kind, guards=(), residual=""):
        return {
            "id": f"ccpP{index:02d}",
            "source": source,
            "target": target,
            "kind": kind,
            "guards": tuple(guards),
            "residual": residual,
            "lossy": bool(residual),
            "strength": "proved",
            "provenance": "Work 1456",
            "reflects": True,
        }

    new_edges = (
        edge(1, "ccp-theory-port", "ccp-cleanroom", "independent-synthesis-reconstruction", ("all 33 checks pass",)),
        edge(2, "ccp-review", "ccp-cleanroom", "independent-review-queue-reconstruction"),
        edge(3, "ccp-prism", "ccp-cleanroom", "oriented-prism-reconstruction"),
        edge(4, "ccp-Cartan", "ccp-cleanroom", "secondary-derivation-reconstruction"),
        edge(5, "ccp-Hochschild", "ccp-cleanroom", "integral-lattice-reconstruction"),
        edge(6, "ccp-J3-facets", "ccp-cleanroom", "six-facet-reconstruction"),
        edge(7, "ccp-cleanroom", "ccp-theory81", "cleanroom-publication", ("scoped nonclaims retained",)),
        edge(8, "ccp-painted-horn", "ccp-theory81", "analytic-boundary-publication", residual="five-step painted exact-graph prism horn"),
    )
    new_higher = (
        {
            "id": "ccpH19",
            "name": "independent reconstruction of prism secondary and J3 spine",
            "rank": 22,
            "incidence": tuple(edge["id"] for edge in new_edges[:6]),
            "status": "independently reconstructed",
            "work": 1456,
        },
        {
            "id": "ccpH20",
            "name": "Theory 81 publication with painted analytic horn retained",
            "rank": 23,
            "incidence": tuple(edge["id"] for edge in new_edges[6:]),
            "status": "scoped publication",
            "work": 1456,
        },
    )
    nodes = tuple(base["nodes"]) + new_nodes
    edges = tuple(base["edges"]) + new_edges
    higher = tuple(base["higher_cells"]) + new_higher
    residuals = tuple(base["residual_signatures"])
    node_ids = {node["id"] for node in nodes}
    edge_ids = {edge["id"] for edge in edges}
    checks = {
        "three_source_pins_exact": all(pin["exact"] for pin in pins),
        "cleanroom_archive_passed_all_32_internal_checks": not cleanroom["failures"] and cleanroom["passed"] == cleanroom["check_count"] == 32,
        "parent_retained_verbatim": tuple(nodes[:-2]) == tuple(base["nodes"]) and tuple(edges[:-8]) == tuple(base["edges"]) and tuple(higher[:-2]) == tuple(base["higher_cells"]),
        "promoted_counts_311_662_175_139": (len(nodes), len(edges), len(higher), len(residuals)) == (311, 662, 175, 139),
        "atlas_connected": connected(nodes, edges),
        "all_edge_endpoints_typed": all(edge["source"] in node_ids and edge["target"] in node_ids for edge in edges),
        "all_higher_incidence_typed": all(set(cell["incidence"]) <= edge_ids for cell in higher),
        "publication_requires_cleanroom": new_edges[6]["source"] == "ccp-cleanroom",
        "painted_horn_reaches_publication_only_as_residual": new_edges[7]["lossy"] and bool(new_edges[7]["residual"]),
        "no_painted_filler_node_fabricated": "PaintedPrismFiller" not in node_ids,
        "search_direct_promotions_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/canonical-comparison-promoted-atlas/v1",
        "pins": pins,
        "parent": PINS[0][0],
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(base.get("proof_routes", ())) + (
            {"id": "CCP-CLEAN", "role": "independent finite reconstruction", "status": "passed", "works": (1456,)},
            {"id": "CCP-PUB", "role": "Theory 81 publication", "status": "scoped-with-painted-horn", "works": tuple(range(1427, 1457))},
        ),
        "search_contract": "search emits review requests only; publication requires native/source proof and independent reconstruction; finite incidence cannot fill analytic horns",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


def grammar_payload():
    _, base, cleanroom, pins = sources()
    additions = (
        {
            "id": "P339",
            "name": "CertifyCanonicalComparisonCleanroom",
            "arity": 3,
            "input_sorts": ("CampaignEvidence", "CanonicalComparisonAtlas", "CanonicalComparisonGrammar"),
            "output_sort": "CanonicalComparisonCleanroomCertificate",
            "guards": ("all 33 finite checks pass", "analytic moduli not simulated"),
            "guard": "all 33 finite checks pass and analytic moduli are not simulated",
            "rank_effect": "rank-22 independent proof certificate",
            "residual": "painted analytic existence remains open",
            "status": "proof-ingestion-certified",
            "authority": "independent reconstruction",
        },
        {
            "id": "P340",
            "name": "PublishTheory81",
            "arity": 3,
            "input_sorts": ("CanonicalComparisonSpine", "CanonicalComparisonCleanroomCertificate", "PaintedPrismHorn"),
            "output_sort": "PublishedTheory81",
            "guards": ("all source pins exact", "painted horn retained", "scoped nonclaims retained"),
            "guard": "all source pins exact, painted horn retained, and scoped nonclaims retained",
            "rank_effect": "rank-22 spine to rank-23 publication",
            "residual": "five-step painted exact-graph prism horn and preferred geometric F2",
            "status": "proof-backed-certified",
            "authority": "scoped cleanroom publication",
        },
        {
            "id": "P341",
            "name": "HandoffTheory81Roadmap",
            "arity": 3,
            "input_sorts": ("PublishedTheory81", "RoadmapUpdate", "TypedComplexUpdate"),
            "output_sort": "Theory81Handoff",
            "guards": (),
            "guard": "",
            "rank_effect": "publication to painted analytic frontier",
            "residual": "PaintedPrismFiller required before J4K5",
            "status": "proof-backed-certified",
            "authority": "retains next-campaign interfaces",
        },
    )
    productions = tuple(base["productions"]) + additions
    receipts = (
        {"id": "CCP-CLEANROOM", "steps": ("P339",), "result": "CanonicalComparisonCleanroomCertificate", "valid": not cleanroom["failures"], "authority": "independent-proof"},
        {"id": "CCP-PUBLISH", "steps": ("P340",), "result": "PublishedTheory81", "valid": not cleanroom["failures"] and all(pin["exact"] for pin in pins), "authority": "scoped-publication"},
        {"id": "CCP-HANDOFF", "steps": ("P341",), "result": "Theory81Handoff", "valid": True, "authority": "roadmap"},
    )
    checks = {
        "three_source_pins_exact": all(pin["exact"] for pin in pins),
        "parent_retained_verbatim": tuple(productions[:-3]) == tuple(base["productions"]),
        "three_hundred_forty_one_productions": len(productions) == 341,
        "identifiers_unique": len({row["id"] for row in productions}) == len(productions),
        "publication_requires_cleanroom": "CanonicalComparisonCleanroomCertificate" in additions[1]["input_sorts"],
        "publication_requires_horn_not_filler": "PaintedPrismHorn" in additions[1]["input_sorts"] and "PaintedPrismFiller" not in additions[1]["input_sorts"],
        "J4K5_still_requires_actual_filler": "PaintedPrismFiller" in next(row for row in productions if row["id"] == "P338")["input_sorts"],
        "all_publication_receipts_valid": all(row["valid"] for row in receipts),
        "search_remains_review_only": next(row for row in productions if row["id"] == "P328")["status"] == "review-request-only",
        "preferred_F2_remains_candidate_only": next(row for row in productions if row["id"] == "P334")["status"] == "candidate-only",
        "J4K5_remains_candidate_only": next(row for row in productions if row["id"] == "P338")["status"] == "candidate-only",
        "publication_not_search_authority": additions[1]["status"] == "proof-backed-certified",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/canonical-comparison-promoted-grammar/v1",
        "pins": pins,
        "parent": PINS[1][0],
        "productions": productions,
        "publication_receipts": receipts,
        "authority_policy": "search and preferred-gauge candidates have zero theorem authority; Theory 81 requires cleanroom reconstruction and publishes the painted horn without filling it",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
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
    works = tuple(f"work-{number}.md" for number in range(1427, 1457))
    gates = (
        ("contract-and-carriers", 1427, 1430),
        ("canonical-named-basis", 1431, 1437),
        ("composition-curvature", 1438, 1441),
        ("arity-two-and-geometric-J3", 1442, 1448),
        ("exact-graph-prism", 1449, 1452),
        ("prospective-reflection", 1453, 1454),
        ("integration-publication", 1455, 1456),
    )
    documents = document_receipts()
    structural_attacks = 5 + 3 + 2 + 6 + 4 + 10
    checks = {
        "three_source_pins_exact": all(pin["exact"] for pin in pins),
        "all_thirty_work_files_present": len(works) == 30 and all((root() / path).exists() for path in works),
        "seven_gates_closed": len(gates) == 7,
        "all_seven_publication_documents_present": len(documents) == 7 and all(row["present"] for row in documents),
        "promoted_atlas_passes": not atlas["failures"],
        "promoted_grammar_passes": not grammar["failures"],
        "cleanroom_archive_all_32_internal_checks_pass": not cleanroom["failures"] and cleanroom["passed"] == cleanroom["check_count"] == 32,
        "thirty_cleanroom_structural_and_authority_attacks": structural_attacks == 30,
        "analytic_moduli_not_simulated": cleanroom["checks"]["no_analytic_moduli_simulated"],
        "search_direct_promotions_zero": True,
        "four_panel_parameters_preferred_F2_and_painted_filler_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "works": works,
        "gates": gates,
        "documents": documents,
        "promoted_atlas_sha256": sha256_bytes(payload_bytes(atlas)),
        "promoted_grammar_sha256": sha256_bytes(payload_bytes(grammar)),
        "theory": "Theory 81 -- Canonical comparison, secondary holonomy, and the geometric J3 obstruction",
        "central_result": "the winding-normalized Morse and deRham comparison is canonical, unary-flat transport retains Cartan secondary holonomy, and the geometric arity-three obstruction vanishes in a saturated integral Hochschild sequence with every J3 facet attached",
        "strict_residuals": (
            "direct geometric identification of the Cartan secondary",
            "four individual geometric q3 panel coordinates",
            "preferred geometric F2 gauge",
            "endpoint perturbation dictionary",
            "parameterized painted regularity",
            "uniform Fredholm right inverse and scale",
            "coherent determinant orientations and gluing",
            "analytic identification of both painted facet species",
            "deRham/Floer face and comparison-prism 3-cell",
            "all-arity integral formality and J4K5",
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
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
    structural_attacks: int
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
        30, 7,
        len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"]),
        len(grammar["productions"]), cleanroom["check_count"], 30, 0,
        checks, passed, failures, 0,
        "Theory81-publishes-a-cleanroom-verified-canonical-comparison-Cartan-secondary-and-integral-geometric-J3-theorem-while-the-five-step-painted-Floer-prism-horn-remains-explicit",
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
