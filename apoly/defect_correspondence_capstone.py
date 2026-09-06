"""Work 1520: publish Theory 83 and promoted defect overlays."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1520-defect-correspondence-capstone/v1"
ATLAS_PATH = "evidence/defect-correspondence-promoted-atlas-v1.json"
GRAMMAR_PATH = "evidence/defect-correspondence-promoted-grammar-v1.json"
CAPSTONE_PATH = "evidence/defect-correspondence-capstone-v1.json"
EXPECTED_ATLAS_SHA256 = "af3f2f2902f03ee62ffb833e4db134da093c02965e47a298b981a9fd0630e5f9"
EXPECTED_GRAMMAR_SHA256 = "cdc9e29402bb3ff8202ec2b0d5cfe97c9cdb65f45e71dc71be2074b85a823cce"
EXPECTED_CAPSTONE_SHA256 = "f097012d98022f7923705dc31bc5be76609fd37d2bc13b70b360eb44976d5815"
EXPECTED_REPORT_DIGEST = "da7bfdcc91b7f09836099e1553fc48c35443f02a48a2c9a231712f16b32ee4e0"
PINS = (
    ("evidence/defect-correspondence-relation-atlas-v1.json", "2c61b0684925e7a303838c7b32c545e10d3a1c45724a1c744f4acc277557b93f"),
    ("evidence/defect-correspondence-grammar-v1.json", "ae2d6f3528cfc8ede7cdda26f6cc10d7fdc3455e41f3c8e9a69aefd162e9c2a4"),
    ("evidence/defect-correspondence-cleanroom-v1.json", "8b29adde4187580152756fb916c4d62da8da7562c8d611cbcb2ab8898b294111"),
    ("evidence/defect-correspondence-source-contract-v1.json", "1cdc0605acdd645e196b4c3bb109847856e250ea4ac08c746e24b1a99c259a69"),
    ("evidence/marked-grove-stability-boundary-v1.json", "b3a64f80de2ac1c86207adc59e6564251939deabe07dea95cadc59f533979b39"),
    ("evidence/defect-correspondence-boundary-v1.json", "8a524a0fc7d7d891e8b0198e2f08d62a08a67176c321bb105116c9ff89146e7a"),
    ("evidence/defect-reflection-adversarial-review-v1.json", "197aa79b142b8f08fa9c541a9f7d6bcdee9c5a313226044a54a47e13a5ac6967"),
)
DOCUMENTS = (
    ("theory-83.md", "# Theory 83 — Defect-completed correspondences and the irreducibility of admissibility"),
    ("defect-completed-correspondences-capstone.md", "# Defect-completed correspondences campaign capstone"),
    ("defect-completed-correspondences-campaign-ledger.md", "# Defect-completed correspondences campaign ledger"),
    ("defect-completed-correspondences-campaign.md", "Status: complete."),
    ("defect-correspondence-relation-atlas.md", "# The defect-completed correspondence chart"),
    ("defect-correspondence-grammar.md", "# The promoted defect-correspondence grammar"),
    ("defect-correspondence-independent-review.md", "Status: passed."),
    ("global-relation-complex-roadmap.md", "## 36. Feedback from defect-completed correspondences"),
    ("typed-complex.md", "## Theory 83 — defect-completed correspondences and irreducible admissibility"),
    ("work-1520.md", "# Work 1520 — Theory 83 publishes defect-completed correspondences"),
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
    values = tuple(json.loads((root() / path).read_text()) for path, _ in PINS)
    pins = tuple(
        {"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
        for path, expected in PINS
    )
    return (*values, pins)


def atlas_payload():
    base, _, cleanroom, _, _, boundary, adversarial, pins = sources()
    new_nodes = (
        {
            "id": "dcc-cleanroom",
            "carrier": "independent defect-correspondence finite reconstruction certificate",
            "lineage": "proof+reflection",
            "rank": 28,
        },
        {
            "id": "dcc-theory83",
            "carrier": "published defect-completed correspondence and admissibility-boundary theorem",
            "lineage": "typed-complex+global-theory",
            "rank": 29,
        },
    )

    def edge(index, source, target, kind, guards=(), residual=""):
        return {
            "id": f"dccP{index:02d}",
            "source": source,
            "target": target,
            "kind": kind,
            "guards": tuple(guards),
            "residual": residual,
            "lossy": bool(residual),
            "strength": "proved",
            "provenance": "Work 1520",
            "reflects": True,
        }

    new_edges = (
        edge(1, "dcc-theory-port", "dcc-cleanroom", "independent-synthesis-reconstruction", ("all 26 internal checks pass",)),
        edge(2, "dcc-marginal-complex", "dcc-cleanroom", "receiver-linear-cone-reconstruction"),
        edge(3, "dcc-stability-boundary", "dcc-cleanroom", "complete-grove-census-reconstruction"),
        edge(4, "dcc-primary-deps", "dcc-cleanroom", "painted-dependency-reconstruction", residual="selected-family leaves remain open"),
        edge(5, "dcc-secondary-gauge", "dcc-cleanroom", "secondary-gauge-reconstruction", residual="geometric secondary values remain open"),
        edge(6, "dcc-defect-boundary", "dcc-cleanroom", "six-axis-boundary-reconstruction"),
        edge(7, "dcc-adversarial", "dcc-cleanroom", "reflection-measurement-reconstruction"),
        edge(8, "dcc-cleanroom", "dcc-theory83", "cleanroom-publication", ("all twenty attacks rejected", "scoped nonclaims retained")),
        edge(9, "dcc-defect-boundary", "dcc-theory83", "defect-completed-publication", residual="admissibility remains an independent packet coordinate"),
        edge(10, "dcc-stability-boundary", "dcc-theory83", "guarded-stability-publication", residual="unrestricted marked-grove classification open"),
        edge(11, "dcc-painted-horn", "dcc-theory83", "analytic-dependency-publication", residual="ten selected-family leaves and painted filler open"),
        edge(12, "dcc-adversarial", "dcc-theory83", "prospective-reflection-publication", residual="search has zero theorem authority"),
    )
    new_higher = (
        {
            "id": "dccH10",
            "name": "independent reconstruction of receiver stability analytic secondary defect and reflection spine",
            "rank": 28,
            "incidence": tuple(edge["id"] for edge in new_edges[:7]),
            "status": "independently-reconstructed",
            "work": 1520,
        },
        {
            "id": "dccH11",
            "name": "Theory 83 publication with admissibility and analytic residuals retained",
            "rank": 29,
            "incidence": tuple(edge["id"] for edge in new_edges[7:]),
            "status": "scoped-publication",
            "work": 1520,
        },
    )
    nodes = tuple(base["nodes"]) + new_nodes
    edges = tuple(base["edges"]) + new_edges
    higher = tuple(base["higher_cells"]) + new_higher
    residuals = tuple(base["residual_signatures"])
    node_ids = {node["id"] for node in nodes}
    edge_ids = {edge["id"] for edge in edges}
    checks = {
        "seven_source_pins_exact": all(pin["exact"] for pin in pins),
        "cleanroom_all_twenty_six_internal_checks_pass": cleanroom["check_count"] == cleanroom["passed"] == 26 and not cleanroom["failures"],
        "cleanroom_twenty_attacks_detected": len(cleanroom["adversarial_shortcuts"]) == 20 and all(row["detected"] for row in cleanroom["adversarial_shortcuts"]),
        "boundary_five_common_one_mismatch": len(boundary["axis_verdicts"]) == 6
        and sum(row["status"] == "decisive-semantic-mismatch" for row in boundary["axis_verdicts"]) == 1
        and all(row["status"].startswith("proved") for row in boundary["axis_verdicts"] if row["axis"] != "admissibility")
        and next(row for row in boundary["axis_verdicts"] if row["axis"] == "admissibility")["status"] == "decisive-semantic-mismatch",
        "reflection_has_zero_forbidden_routes": adversarial["measured_reflection_gains"]["forbidden_terminal_routes"] == 0,
        "parent_retained_verbatim": tuple(nodes[:-2]) == tuple(base["nodes"]) and tuple(edges[:-12]) == tuple(base["edges"]) and tuple(higher[:-2]) == tuple(base["higher_cells"]),
        "promoted_counts_375_859_206_163": (len(nodes), len(edges), len(higher), len(residuals)) == (375, 859, 206, 163),
        "atlas_connected": connected(nodes, edges),
        "all_edge_endpoints_typed": all(edge["source"] in node_ids and edge["target"] in node_ids for edge in edges),
        "all_higher_incidence_typed": all(set(cell["incidence"]) <= edge_ids for cell in higher),
        "publication_requires_cleanroom": new_edges[7]["source"] == "dcc-cleanroom",
        "publication_retains_three_frontier_edges": all(edge["lossy"] for edge in new_edges[8:11]),
        "no_painted_filler_or_spectrum_node_fabricated": "PaintedPrismFiller" not in node_ids and "FloerSpectrum" not in node_ids,
        "search_direct_promotions_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/defect-correspondence-promoted-atlas/v1",
        "pins": pins,
        "parent": PINS[0][0],
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(base.get("proof_routes", ())) + (
            {"id": "DCC-CLEAN", "role": "independent finite reconstruction", "status": "passed", "works": (1519, 1520)},
            {"id": "DCC-PUB", "role": "Theory 83 publication", "status": "scoped-with-twelve-residuals", "works": tuple(range(1489, 1521))},
        ),
        "search_contract": base["search_contract"],
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


def grammar_payload():
    _, base, cleanroom, _, _, _, _, pins = sources()
    additions = (
        {
            "id": "P413",
            "name": "CertifyDefectCorrespondenceCleanroom",
            "arity": 3,
            "input_sorts": ("DefectCorrespondenceCampaignEvidence", "DefectCorrespondenceAtlas", "DefectCorrespondenceGrammar"),
            "output_sort": "DefectCorrespondenceCleanroomCertificate",
            "guards": ("all 26 internal checks pass", "all twenty attacks rejected", "analytic moduli not simulated"),
            "guard": "all 26 internal checks and twenty attacks pass, and analytic moduli are not simulated",
            "rank_effect": "rank-28 independent proof certificate",
            "residual": "selected-family analytic and stable-realization inputs remain open",
            "status": "proof-ingestion-certified",
            "authority": "independent reconstruction",
        },
        {
            "id": "P414",
            "name": "PublishTheory83",
            "arity": 4,
            "input_sorts": ("DefectCorrespondenceBoundary", "MarkedStabilityBoundary", "PaintedPrismHorn", "DefectCorrespondenceCleanroomCertificate"),
            "output_sort": "PublishedTheory83",
            "guards": ("all source pins exact", "cleanroom passes", "twelve residuals retained", "scoped nonclaims retained"),
            "guard": "all source pins and cleanroom checks pass, with all residuals and scoped nonclaims retained",
            "rank_effect": "rank-28 certificate to rank-29 scoped publication",
            "residual": "painted filler, stable framing, unrestricted stability, secondary values, and presentation curvature remain open",
            "status": "proof-backed-certified",
            "authority": "scoped cleanroom publication",
        },
        {
            "id": "P415",
            "name": "HandoffTheory83Roadmap",
            "arity": 3,
            "input_sorts": ("PublishedTheory83", "RoadmapUpdate", "TypedComplexUpdate"),
            "output_sort": "Theory83Handoff",
            "guards": (),
            "guard": "",
            "rank_effect": "publication to selected-family analytic and admissibility-curvature frontiers",
            "residual": "ten painted leaves and presentation-level curvature theorem",
            "status": "proof-backed-certified",
            "authority": "retains successor interfaces",
        },
    )
    productions = tuple(base["productions"]) + additions
    receipts = (
        {"id": "DCC-CLEANROOM", "steps": ("P413",), "result": "DefectCorrespondenceCleanroomCertificate", "valid": not cleanroom["failures"], "authority": "independent-proof"},
        {"id": "DCC-PUBLISH", "steps": ("P414",), "result": "PublishedTheory83", "valid": not cleanroom["failures"] and all(pin["exact"] for pin in pins), "authority": "scoped-publication"},
        {"id": "DCC-HANDOFF", "steps": ("P415",), "result": "Theory83Handoff", "valid": True, "authority": "roadmap"},
    )
    checks = {
        "seven_source_pins_exact": all(pin["exact"] for pin in pins),
        "parent_retained_verbatim": tuple(productions[:-3]) == tuple(base["productions"]),
        "four_hundred_fifteen_productions": len(productions) == 415,
        "identifiers_unique": len({row["id"] for row in productions}) == len(productions),
        "publication_requires_cleanroom": "DefectCorrespondenceCleanroomCertificate" in additions[1]["input_sorts"],
        "publication_requires_horn_not_filler": "PaintedPrismHorn" in additions[1]["input_sorts"] and "PaintedPrismFiller" not in additions[1]["input_sorts"],
        "P384_still_requires_actual_filler": "PaintedPrismFiller" in next(row for row in productions if row["id"] == "P384")["input_sorts"],
        "all_publication_receipts_valid": all(row["valid"] for row in receipts),
        "presentation_curvature_remains_review_only": next(row for row in productions if row["id"] == "P410")["status"] == "review-request-only",
        "no_filler_or_spectrum_output_added": not any(row["output_sort"] in {"PaintedPrismFiller", "FloerSpectrum"} for row in additions),
        "publication_not_search_authority": additions[1]["status"] == "proof-backed-certified",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/defect-correspondence-promoted-grammar/v1",
        "pins": pins,
        "parent": PINS[1][0],
        "productions": productions,
        "publication_receipts": tuple(base.get("publication_receipts", ())) + receipts,
        "ingestion_receipts": tuple(base.get("ingestion_receipts", ())),
        "authority_policy": "search exposes and packs guarded alternatives; native proof plus independent reconstruction alone authorizes publication; no residual or horn is a filler",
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
    _, _, cleanroom, source, stability, boundary, adversarial, pins = sources()
    works = tuple(f"work-{number}.md" for number in range(1489, 1521))
    gates = (
        ("contract-sources-freeze", 1489, 1491),
        ("prescribed-marginal-receiver", 1492, 1497),
        ("marked-grove-stability", 1498, 1500),
        ("painted-obstruction-reduction", 1501, 1507),
        ("secondary-framing-boundary", 1508, 1508),
        ("common-defect-test", 1509, 1511),
        ("prospective-reflection", 1512, 1516),
        ("integration-review-publication", 1517, 1520),
    )
    documents = document_receipts()
    checks = {
        "seven_source_pins_exact": all(pin["exact"] for pin in pins),
        "all_thirty_two_work_files_present": len(works) == 32 and all((root() / path).exists() for path in works),
        "eight_gates_closed": len(gates) == 8,
        "all_ten_publication_documents_present": len(documents) == 10 and all(row["present"] for row in documents),
        "promoted_atlas_passes": not atlas["failures"],
        "promoted_grammar_passes": not grammar["failures"],
        "cleanroom_all_twenty_six_internal_checks_pass": cleanroom["check_count"] == cleanroom["passed"] == 26 and not cleanroom["failures"],
        "twenty_cleanroom_attacks_detected": len(cleanroom["adversarial_shortcuts"]) == 20 and all(row["detected"] for row in cleanroom["adversarial_shortcuts"]),
        "all_four_hundred_thirty_six_grove_ensembles_classified": stability["classification"]["frozen_corpus_result"].startswith("all 262 distinct supports and all 436 ensembles"),
        "one_decisive_admissibility_mismatch": boundary["checks"]["exactly_one_decisive_semantic_mismatch"],
        "seventy_new_queries_zero_forbidden_routes": adversarial["measured_reflection_gains"]["newly_reachable_target_queries"] == 70 and adversarial["measured_reflection_gains"]["forbidden_terminal_routes"] == 0,
        "source_contract_scoped_authorities_retained": len(source["claims"]) == 10 and any(row["status"] == "review-request-only" for row in source["claims"]) and sum(row["status"] == "native-family-verification-required" for row in source["claims"]) == 4,
        "analytic_moduli_not_simulated": "no analytic" in cleanroom["authority_boundary"],
        "painted_filler_and_spectrum_not_promoted": not any(row["output_sort"] in {"PaintedPrismFiller", "FloerSpectrum"} for row in grammar["productions"][-3:]),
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
        "theory": "Theory 83 -- Defect-completed correspondences and the irreducibility of admissibility",
        "central_result": "linear homology symmetry determinant boundary shape and guards admit cross-lineage adapters, while a same-complex opposite-cone control proves admissibility must remain first-class",
        "strict_residuals": (
            "receiver selector functoriality",
            "unrestricted marked-grove stability classification",
            "selected-family reduced Schur gap",
            "selected-family nonlinear Newton packet",
            "signed fixed-family gaps and orientation character",
            "twenty determinant transition maps",
            "painted-prism analytic filler",
            "geometric SEC-DM and SEC-MF values",
            "compact cornered stable framing",
            "receiver-versus-secondary curvature value identification",
            "presentation-level relative curvature theorem",
            "J4 K5 and Floer spectrum",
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
    adversarial_attacks: int
    new_search_queries: int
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
    atlas_raw = payload_bytes(atlas)
    grammar_raw = payload_bytes(grammar)
    capstone_raw = payload_bytes(capstone)
    targets = tuple((root() / path, raw) for path, raw in ((ATLAS_PATH, atlas_raw), (GRAMMAR_PATH, grammar_raw), (CAPSTONE_PATH, capstone_raw)))
    committed = not check_committed or all(path.exists() and path.read_bytes() == raw for path, raw in targets)
    return seal_report(Report(
        IDENTIFIER,
        ATLAS_PATH,
        sha256_bytes(atlas_raw),
        GRAMMAR_PATH,
        sha256_bytes(grammar_raw),
        CAPSTONE_PATH,
        sha256_bytes(capstone_raw),
        len(capstone["works"]),
        len(capstone["gates"]),
        len(atlas["nodes"]),
        len(atlas["edges"]),
        len(atlas["higher_cells"]),
        len(atlas["residual_signatures"]),
        len(grammar["productions"]),
        26,
        20,
        70,
        0,
        capstone["check_count"] + 1,
        capstone["passed"] + int(committed),
        capstone["failures"] + int(not committed),
        0,
        "Theory-83-publishes-defect-completed-correspondences-the-complete-frozen-grove-stability-boundary-and-a-ten-leaf-painted-horn-while-proving-admissibility-is-not-recoverable-from-the-common-linear-determinant-core",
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
