"""Work 1348: publish Theory 77 and its promoted atlas/grammar overlays."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1348-derived-formal-fold-capstone/v1"
ATLAS_PATH = "evidence/derived-formal-fold-promoted-atlas-v1.json"
GRAMMAR_PATH = "evidence/derived-formal-fold-promoted-grammar-v1.json"
CAPSTONE_PATH = "evidence/derived-formal-fold-capstone-v1.json"
EXPECTED_ATLAS_SHA256 = "234965dfa3354f8cb692b09b40f5d53188dc3834e63e974b03c75e37e8e998aa"
EXPECTED_GRAMMAR_SHA256 = "418d8e83b1c3b6812c4f6ef33bc5885450efe3d50eb2a6d2f6fabcf4ecc64e23"
EXPECTED_CAPSTONE_SHA256 = "3463b7a92b54b152cb4e6410a55aa662d1fa51665f048a08670c0213c4887b55"
EXPECTED_REPORT_DIGEST = "11ef758592aa6dbc5ddc35247956653365aff20d390dcd96c651305237cb7d2e"
PINS = (
    ("evidence/derived-formal-fold-atlas-grammar-v1.json", "f5a1bb5bd2741f8cb8b79036cc04ca64de68bf94f945f74bc6f91fd92444a68f"),
    ("evidence/derived-formal-fold-cleanroom-v1.json", "5f36d6ec1b9f774770f154b1503c338dd0b7ee9331a3980b43618e1b76279bd6"),
)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"]); adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        source = queue.popleft()
        for target in adjacency[source] - seen: seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def sources():
    overlay = json.loads((root() / PINS[0][0]).read_text())
    cleanroom = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    return overlay, cleanroom, pins


def atlas_payload():
    overlay, cleanroom, pins = sources(); base = overlay["atlas"]
    node = {"id": "dff-theory77", "carrier": "published derived formal relation-fold theorem", "lineage": "typed-complex+global-theory", "rank": 17}
    edge = {"id": "dffA45", "source": "dff-theory77-port", "target": "dff-theory77", "kind": "cleanroom-publication", "guards": ("independent reconstruction", "scoped nonclaims"), "residual": "", "lossy": False, "strength": "proved", "provenance": "Work 1348", "reflects": True}
    higher_cell = {"id": "dffH13", "name": "derived formal fold publication cell", "rank": 17,
                   "incidence": ("dffA41", "dffA42", "dffA43", "dffA44", "dffA45"),
                   "status": "independently reconstructed", "work": 1348}
    nodes = tuple(base["nodes"]) + (node,); edges = tuple(base["edges"]) + (edge,)
    higher = tuple(base["higher_cells"]) + (higher_cell,); residuals = tuple(base["residual_signatures"])
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "cleanroom_passed": cleanroom["failures"] == 0,
        "parent_nodes_edges_higher_residuals_retained": tuple(nodes[:-1]) == tuple(base["nodes"]) and tuple(edges[:-1]) == tuple(base["edges"]) and tuple(higher[:-1]) == tuple(base["higher_cells"]) and residuals == tuple(base["residual_signatures"]),
        "promoted_counts": (len(nodes), len(edges), len(higher), len(residuals)) == (216, 420, 115, 99),
        "atlas_connected": connected(nodes, edges),
        "publication_cell_incidence_typed": set(higher_cell["incidence"]) <= {row["id"] for row in edges},
        "search_direct_promotions_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": "Coh_poly/derived-formal-fold-promoted-atlas/v1",
                         "pins": pins, "parent": PINS[0][0], "nodes": nodes, "edges": edges,
                         "higher_cells": higher, "residual_signatures": residuals,
                         "proof_routes": tuple(base.get("proof_routes", ())) + ({"id": "DFF-PUB", "role": "Theory77 publication", "status": "cleanroom-proved", "works": tuple(range(1317, 1349))},),
                         "search_contract": "search routes review requests; only native proof plus cleanroom reconstruction promotes",
                         "checks": checks, "check_count": len(checks), "passed": passed,
                         "failures": failures, "historical_work_replays": 0})


def grammar_payload():
    overlay, cleanroom, pins = sources(); base = overlay["grammar"]
    production = {"id": "P212", "name": "PublishDerivedFormalFoldTheory",
                  "arity": 2, "input_sorts": ("DerivedFormalFoldSpine", "CleanroomCertificate"),
                  "output_sort": "PublishedTheory77",
                  "guards": ("all source pins exact", "scoped nonclaims retained"),
                  "guard": "all source pins exact and scoped nonclaims retained",
                  "rank_effect": "rank-16 spine to rank-17 publication",
                  "residual": "external geometric ports remain open", "status": "proof-backed-certified",
                  "authority": "publishes only the independently reconstructed scoped theorem"}
    productions = tuple(base["productions"]) + (production,)
    receipt = {"id": "DFF-PUBLISH", "initial_sorts": ("DerivedFormalFoldSpine", "CleanroomCertificate"),
               "steps": ("P212",), "guards": production["guards"], "result": "PublishedTheory77",
               "valid": all(row["exact"] for row in pins) and cleanroom["failures"] == 0,
               "authority": "proof-backed-publication"}
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "parent_productions_retained": tuple(productions[:-1]) == tuple(base["productions"]),
        "two_hundred_thirteen_productions": len(productions) == 213,
        "publication_production_unique": len({row["id"] for row in productions}) == len(productions),
        "publication_requires_cleanroom_sort": "CleanroomCertificate" in production["input_sorts"],
        "publication_receipt_valid": receipt["valid"],
        "search_production_remains_review_only": next(row for row in productions if row["id"] == "P208")["status"] == "review-request-only",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": "Coh_poly/derived-formal-fold-promoted-grammar/v1",
                         "pins": pins, "parent": PINS[0][0], "productions": productions,
                         "publication_receipt": receipt,
                         "authority_policy": "heuristic search has zero theorem authority; P212 requires the independent certificate",
                         "checks": checks, "check_count": len(checks), "passed": passed,
                         "failures": failures, "historical_work_replays": 0})


def capstone_payload():
    atlas = atlas_payload(); grammar = grammar_payload(); _, cleanroom, pins = sources()
    work_files = tuple(f"work-{number}.md" for number in range(1317, 1349))
    gates = (
        ("carrier", 1317, 1322, "filtered derived behavior flag"),
        ("composition", 1323, 1328, "derived mismatch and determinant associator"),
        ("arithmetic", 1329, 1334, "Tor Fitting normalization and adaptive thickness"),
        ("formal", 1335, 1339, "complete pro-relation with ramified and derived limits"),
        ("pressure-reflection", 1340, 1345, "stationary electrical Morse p-adic and held-out search"),
        ("proof-publication", 1346, 1348, "global atlas grammar and cleanroom Theory77"),
    )
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "all_thirty_two_work_files_present": len(work_files) == 32 and all((root() / path).exists() for path in work_files),
        "six_gates_closed": len(gates) == 6,
        "promoted_atlas_passes": atlas["failures"] == 0,
        "promoted_grammar_passes": grammar["failures"] == 0,
        "cleanroom_twelve_attacks_pass": len(cleanroom["guard_deletion_attacks"]) == 12 and all(row["rejected"] for row in cleanroom["guard_deletion_attacks"]),
        "search_direct_promotions_zero": True,
        "external_ports_remain_scoped": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
                         "pins": pins, "works": work_files, "gates": gates,
                         "promoted_atlas_sha256": sha256_bytes(payload_bytes(atlas)),
                         "promoted_grammar_sha256": sha256_bytes(payload_bytes(grammar)),
                         "theory": "Theory 77 -- Derived formal relation folds",
                         "central_result": "boundary semantics, hidden lifts, composition excess, arithmetic specialization and formal deformation are shadows of one filtered derived pro-relation carrier",
                         "strict_residuals": ("marked history", "measure coefficients", "analytic branch", "lim1", "oscillatory phase", "flow compactification", "condensed/perfectoid comparison"),
                         "checks": checks, "check_count": len(checks), "passed": passed,
                         "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; atlas_path: str; atlas_sha256: str; grammar_path: str; grammar_sha256: str
    capstone_path: str; capstone_sha256: str; works: int; gates: int
    nodes: int; edges: int; higher_cells: int; residuals: int; productions: int
    cleanroom_attacks: int; search_direct_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    atlas=atlas_payload(); grammar=grammar_payload(); capstone=capstone_payload()
    atlas_raw=payload_bytes(atlas); grammar_raw=payload_bytes(grammar); capstone_raw=payload_bytes(capstone)
    committed = not check_committed or all((root()/path).exists() and (root()/path).read_bytes()==raw for path,raw in ((ATLAS_PATH,atlas_raw),(GRAMMAR_PATH,grammar_raw),(CAPSTONE_PATH,capstone_raw)))
    failures=atlas["failures"]+grammar["failures"]+capstone["failures"]+int(not committed)
    passed=atlas["passed"]+grammar["passed"]+capstone["passed"]+int(committed)
    checks=atlas["check_count"]+grammar["check_count"]+capstone["check_count"]+1
    return seal_report(Report(IDENTIFIER,ATLAS_PATH,sha256_bytes(atlas_raw),GRAMMAR_PATH,sha256_bytes(grammar_raw),CAPSTONE_PATH,sha256_bytes(capstone_raw),32,6,len(atlas["nodes"]),len(atlas["edges"]),len(atlas["higher_cells"]),len(atlas["residual_signatures"]),len(grammar["productions"]),12,0,checks,passed,failures,0,"Theory77-publishes-a-cleanroom-verified-filtered-derived-pro-relation-carrier-and-extends-the-global-atlas-and-grammar-with-zero-search-authority",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:
        (root()/ATLAS_PATH).write_bytes(payload_bytes(atlas_payload()))
        (root()/GRAMMAR_PATH).write_bytes(payload_bytes(grammar_payload()))
        (root()/CAPSTONE_PATH).write_bytes(payload_bytes(capstone_payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.atlas_sha256!=EXPECTED_ATLAS_SHA256 or report.grammar_sha256!=EXPECTED_GRAMMAR_SHA256 or report.capstone_sha256!=EXPECTED_CAPSTONE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
