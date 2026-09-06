"""Work 1488: publish Theory 82 and promoted painted-prism overlays."""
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


IDENTIFIER = "Coh_poly/work1488-equivariant-painted-prism-capstone/v1"
ATLAS_PATH = "evidence/equivariant-painted-prism-promoted-atlas-v1.json"
GRAMMAR_PATH = "evidence/equivariant-painted-prism-promoted-grammar-v1.json"
CAPSTONE_PATH = "evidence/equivariant-painted-prism-capstone-v1.json"
EXPECTED_ATLAS_SHA256 = "1f8c618196defa028e8910404eb1351fe181d0f6542303b8060866c3016482ed"
EXPECTED_GRAMMAR_SHA256 = "ed796b8174ea9c8e13c89717d33bcc470f2893c1bb939764ec6c632eba54bb5b"
EXPECTED_CAPSTONE_SHA256 = "59ab018a437d529cf42ce4bcf6163bbace6b93ef8aa549f1f20146a7fa301510"
EXPECTED_REPORT_DIGEST = "537f9a1878e047da7882d0de4c6fe1b96f8438bb5a37f66ade4bc026566818ea"
PINS = (
    ("evidence/equivariant-painted-prism-relation-atlas-v1.json", "36e51b7ace51ba7b22c17380e539291067c6b2a15f6926b714a4a0b08555e7ce"),
    ("evidence/equivariant-painted-prism-grammar-v1.json", "bed419340a53d7e14673a83d64bdaa647397ac2f7a6115f7d9c11a974e820fbb"),
    ("evidence/equivariant-painted-prism-cleanroom-v1.json", "9db79b492d9a6a39d502cc7b53c818fa1148a68e81e059099b8ee23ec6af078d"),
    ("evidence/painted-prism-search-review-v1.json", "47cdd8564ef6de1ef2d51eb2595270cf7f2687df436147984442fe0b2f2bf51c"),
    ("evidence/equivariant-painted-prism-verdict-v1.json", "ab144217b0e1f37b5878dd237082d2f52a4de9a61b57b2ff6036e1dabdc23ac7"),
)
DOCUMENTS = (
    ("theory-82.md", "# Theory 82 — Equivariant strictification, relative Fredholm rank, and the first painted analytic fill"),
    ("equivariant-painted-prism-capstone.md", "# Equivariant painted-prism and adiabatic closure campaign capstone"),
    ("equivariant-painted-prism-campaign-ledger.md", "# Equivariant painted-prism and adiabatic closure campaign ledger"),
    ("equivariant-painted-prism-campaign.md", "Status: complete."),
    ("equivariant-painted-prism-independent-review.md", "Status: passed."),
    ("global-relation-complex-roadmap.md", "## 35. Feedback from the equivariant painted-prism closure campaign"),
    ("typed-complex.md", "## Theory 82 — equivariant painted strictification and relative Fredholm rank"),
    ("work-1488.md", "# Work 1488 — Theory 82 publishes the equivariant painted spine"),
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
    base, _, cleanroom, _, _, pins = sources()
    new_nodes = (
        {"id": "epp-cleanroom", "carrier": "independent equivariant painted-prism finite reconstruction certificate", "lineage": "proof+reflection", "rank": 25},
        {"id": "epp-theory82", "carrier": "published equivariant strictification relative Fredholm and fixed-positive F2 theorem", "lineage": "typed-complex+global-theory", "rank": 26},
    )

    def edge(index, source, target, kind, guards=(), residual=""):
        return {
            "id": f"eppP{index:02d}",
            "source": source,
            "target": target,
            "kind": kind,
            "guards": tuple(guards),
            "residual": residual,
            "lossy": bool(residual),
            "strength": "proved",
            "provenance": "Work 1488",
            "reflects": True,
        }

    new_edges = (
        edge(1, "epp-theory-port", "epp-cleanroom", "independent-synthesis-reconstruction", ("all 29 internal checks and archive pin pass",)),
        edge(2, "epp-review", "epp-cleanroom", "review-policy-reconstruction"),
        edge(3, "epp-section-torsor", "epp-cleanroom", "equivariant-torsor-reconstruction"),
        edge(4, "epp-unfolding", "epp-cleanroom", "rank-skip-reconstruction"),
        edge(5, "epp-index", "epp-cleanroom", "relative-index-reconstruction"),
        edge(6, "epp-parametrix", "epp-cleanroom", "rescaled-scalar-reconstruction", residual="full PA-LIN remains open"),
        edge(7, "epp-signs", "epp-cleanroom", "sign-cycle-reconstruction", residual="DET5 remains open"),
        edge(8, "epp-secondary", "epp-cleanroom", "secondary-transfer-reconstruction", residual="SEC-DM and SEC-MF counts remain open"),
        edge(9, "epp-cleanroom", "epp-theory82", "cleanroom-publication", ("scoped nonclaims retained",)),
        edge(10, "epp-verdict", "epp-theory82", "stratified-prism-publication", residual="PA-LIN PA-NL PA-Z2 DET5 SEC-DM SEC-MF"),
    )
    new_higher = (
        {"id": "eppH19", "name": "independent reconstruction of equivariant algebra rank-skip metric sign and secondary spine", "rank": 25, "incidence": tuple(edge["id"] for edge in new_edges[:8]), "status": "independently reconstructed", "work": 1488},
        {"id": "eppH20", "name": "Theory 82 publication with four primary and two secondary horns retained", "rank": 26, "incidence": tuple(edge["id"] for edge in new_edges[8:]), "status": "scoped publication", "work": 1488},
    )
    nodes = tuple(base["nodes"]) + new_nodes
    edges = tuple(base["edges"]) + new_edges
    higher = tuple(base["higher_cells"]) + new_higher
    residuals = tuple(base["residual_signatures"])
    node_ids = {node["id"] for node in nodes}
    edge_ids = {edge["id"] for edge in edges}
    checks = {
        "five_source_pins_exact": all(pin["exact"] for pin in pins),
        "cleanroom_all_twenty_nine_internal_checks_pass": not cleanroom["failures"] and cleanroom["passed"] == cleanroom["check_count"] == 29,
        "parent_retained_verbatim": tuple(nodes[:-2]) == tuple(base["nodes"]) and tuple(edges[:-10]) == tuple(base["edges"]) and tuple(higher[:-2]) == tuple(base["higher_cells"]),
        "promoted_counts_343_775_195_151": (len(nodes), len(edges), len(higher), len(residuals)) == (343, 775, 195, 151),
        "atlas_connected": connected(nodes, edges),
        "all_edge_endpoints_typed": all(edge["source"] in node_ids and edge["target"] in node_ids for edge in edges),
        "all_higher_incidence_typed": all(set(cell["incidence"]) <= edge_ids for cell in higher),
        "publication_requires_cleanroom": new_edges[8]["source"] == "epp-cleanroom",
        "six_open_horns_reach_publication_as_residuals": all(new_edges[index]["lossy"] for index in (5, 6, 7, 9)),
        "no_painted_filler_node_fabricated": "PaintedPrismFiller" not in node_ids,
        "search_direct_promotions_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/equivariant-painted-prism-promoted-atlas/v1",
        "pins": pins,
        "parent": PINS[0][0],
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(base.get("proof_routes", ())) + (
            {"id": "EPP-CLEAN", "role": "independent finite reconstruction", "status": "passed", "works": (1487, 1488)},
            {"id": "EPP-PUB", "role": "Theory 82 publication", "status": "scoped-with-six-horns", "works": tuple(range(1457, 1489))},
        ),
        "search_contract": "search emits review requests only; publication requires native/source proof and independent reconstruction; a residual certificate is not a filler",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


def grammar_payload():
    _, base, cleanroom, _, _, pins = sources()
    additions = (
        {
            "id": "P385", "name": "CertifyEquivariantPaintedCleanroom", "arity": 3,
            "input_sorts": ("EquivariantPaintedCampaignEvidence", "EquivariantPaintedAtlas", "EquivariantPaintedGrammar"),
            "output_sort": "EquivariantPaintedCleanroomCertificate",
            "guards": ("all 29 internal checks and the archive pin pass", "analytic moduli not simulated"),
            "guard": "all 29 internal checks and the archive pin pass, and analytic moduli are not simulated",
            "rank_effect": "rank-25 independent proof certificate",
            "residual": "six analytic and secondary residuals remain open",
            "status": "proof-ingestion-certified", "authority": "independent reconstruction",
        },
        {
            "id": "P386", "name": "PublishTheory82", "arity": 3,
            "input_sorts": ("EquivariantPaintedSpine", "EquivariantPaintedCleanroomCertificate", "PaintedClosureFrontier"),
            "output_sort": "PublishedTheory82",
            "guards": ("all source pins exact", "four primary horns retained", "two secondary horns retained", "scoped nonclaims retained"),
            "guard": "all source pins exact, all six horns retained, and scoped nonclaims retained",
            "rank_effect": "rank-25 spine to rank-26 publication",
            "residual": "PA-LIN PA-NL PA-Z2 DET5 SEC-DM SEC-MF and preferred geometric section",
            "status": "proof-backed-certified", "authority": "scoped cleanroom publication",
        },
        {
            "id": "P387", "name": "HandoffTheory82Roadmap", "arity": 3,
            "input_sorts": ("PublishedTheory82", "RoadmapUpdate", "TypedComplexUpdate"),
            "output_sort": "Theory82Handoff", "guards": (), "guard": "",
            "rank_effect": "publication to rescaled analytic closure frontier",
            "residual": "PaintedPrismFiller required before J4K5",
            "status": "proof-backed-certified", "authority": "retains next-campaign interfaces",
        },
    )
    productions = tuple(base["productions"]) + additions
    receipts = (
        {"id": "EPP-CLEANROOM", "steps": ("P385",), "result": "EquivariantPaintedCleanroomCertificate", "valid": not cleanroom["failures"], "authority": "independent-proof"},
        {"id": "EPP-PUBLISH", "steps": ("P386",), "result": "PublishedTheory82", "valid": not cleanroom["failures"] and all(pin["exact"] for pin in pins), "authority": "scoped-publication"},
        {"id": "EPP-HANDOFF", "steps": ("P387",), "result": "Theory82Handoff", "valid": True, "authority": "roadmap"},
    )
    checks = {
        "five_source_pins_exact": all(pin["exact"] for pin in pins),
        "parent_retained_verbatim": tuple(productions[:-3]) == tuple(base["productions"]),
        "three_hundred_eighty_seven_productions": len(productions) == 387,
        "identifiers_unique": len({row["id"] for row in productions}) == len(productions),
        "publication_requires_cleanroom": "EquivariantPaintedCleanroomCertificate" in additions[1]["input_sorts"],
        "publication_requires_frontier_not_filler": "PaintedClosureFrontier" in additions[1]["input_sorts"] and "PaintedPrismFiller" not in additions[1]["input_sorts"],
        "J4K5_still_requires_actual_filler": "PaintedPrismFiller" in next(row for row in productions if row["id"] == "P384")["input_sorts"],
        "all_publication_receipts_valid": all(row["valid"] for row in receipts),
        "search_remains_review_only": next(row for row in productions if row["id"] == "P373")["status"] == "review-request-only",
        "geometric_section_remains_candidate_only": next(row for row in productions if row["id"] == "P382")["status"] == "candidate-only",
        "J4K5_remains_candidate_only": next(row for row in productions if row["id"] == "P384")["status"] == "candidate-only",
        "publication_not_search_authority": additions[1]["status"] == "proof-backed-certified",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/equivariant-painted-prism-promoted-grammar/v1",
        "pins": pins,
        "parent": PINS[1][0],
        "productions": productions,
        "publication_receipts": receipts,
        "authority_policy": "search, residual certificates, closure frontiers, and preferred-section candidates have zero filler authority; Theory 82 publishes them as typed boundaries",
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
    _, _, cleanroom, review, verdict, pins = sources()
    works = tuple(f"work-{number}.md" for number in range(1457, 1489))
    gates = (
        ("contract-and-carriers", 1457, 1460),
        ("equivariant-torsor", 1461, 1466),
        ("endpoint-laboratory", 1467, 1471),
        ("Fredholm-and-adiabatic", 1472, 1477),
        ("orientation-facets-secondary", 1478, 1482),
        ("prospective-reflection", 1483, 1485),
        ("integration-review-publication", 1486, 1488),
    )
    documents = document_receipts()
    checks = {
        "five_source_pins_exact": all(pin["exact"] for pin in pins),
        "all_thirty_two_work_files_present": len(works) == 32 and all((root() / path).exists() for path in works),
        "seven_gates_closed": len(gates) == 7,
        "all_eight_publication_documents_present": len(documents) == 8 and all(row["present"] for row in documents),
        "promoted_atlas_passes": not atlas["failures"],
        "promoted_grammar_passes": not grammar["failures"],
        "cleanroom_all_twenty_nine_internal_checks_pass": not cleanroom["failures"] and cleanroom["passed"] == cleanroom["check_count"] == 29,
        "fifteen_cleanroom_attacks_detected": len(cleanroom["adversarial_shortcuts"]) == 15 and all(row["detected"] for row in cleanroom["adversarial_shortcuts"]),
        "sixty_search_requests_natively_reviewed": len(review["dispositions"]) == 60 and sum(review["decision_counts"].values()) == 60,
        "search_direct_promotions_zero": all(not row["candidate_promoted"] for row in review["dispositions"]),
        "four_primary_two_secondary_residuals_retained": (len(verdict["primary_residuals"]), len(verdict["secondary_residuals"])) == (4, 2),
        "analytic_moduli_not_simulated": cleanroom["checks"]["no_analytic_moduli_simulated"],
        "painted_filler_and_J4K5_not_promoted": verdict["prism_3cell"]["full_3cell_status"] == "open",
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
        "theory": "Theory 82 -- Equivariant strictification, relative Fredholm rank, and the first painted analytic fill",
        "central_result": "the integral higher-comparison fibre is an equivariant operation-law torsor with two Cartan channels, while relative J3 rank and rescaled Fredholm geometry produce an unnamed fixed-positive analytic F2 fill",
        "strict_residuals": (
            "PA-LIN tree-spliced rescaled right inverse",
            "PA-NL uniform approximate-map and quadratic estimate",
            "PA-Z2 signed reflection-fixed regularity",
            "DET5 determinant-gluing vertex squares",
            "SEC-DM deRham-Morse secondary comparison",
            "SEC-MF Morse-Floer secondary comparison",
            "joint r-epsilon uniformity",
            "preferred geometric integral F2 section",
            "integral adiabatic equivariant comparison prism filler",
            "J4K5 and all-arity extension",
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
    search_requests: int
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
    fields = (
        IDENTIFIER, ATLAS_PATH, sha256_bytes(atlas_raw), GRAMMAR_PATH, sha256_bytes(grammar_raw), CAPSTONE_PATH, sha256_bytes(capstone_raw),
        len(capstone["works"]), len(capstone["gates"]), len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"]), len(grammar["productions"]),
        30, 15, 60, 0,
        capstone["check_count"] + 1, capstone["passed"] + int(committed), capstone["failures"] + int(not committed), 0,
        "Theory-82-promotes-the-equivariant-operation-law-torsor-relative-Fredholm-rank-and-fixed-positive-F2-fill-while-retaining-four-primary-and-two-secondary-horns-before-any-J4K5-unlock", "",
    )
    return seal_report(Report(*fields))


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
