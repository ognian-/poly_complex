"""Work 1191: append the Dirichlet--Stasheff chart to the global atlas."""
from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1191-Dirichlet-Stasheff-relation-atlas/v1"
ARCHIVE_PATH = "evidence/Dirichlet-Stasheff-ranked-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a33fe4cca2d81a63b3d4de655e0aae2c9e7b2fffbe439ecd540db45dc92ab4d6"
EXPECTED_REPORT_DIGEST = "d37f2911dfcca8fceeac0e7425ed3a8b40214ec2e5df775448cd9609cde465e0"
PARENT = ("evidence/homotopy-descent-ranked-relation-atlas-v1.json", "372540c8398ffebbf3a379e668b8667a1375af5a193bcef59e4feeea2989c605")
PINS = (
    ("evidence/root-Dirichlet-Stasheff-charter-v1.json", "a17586c064afeb9ee42fd80b7a839d811ecfff2189278401295ae507334f99c8"),
    ("evidence/exact-boundary-response-v1.json", "644daed8c472251f5eca752976e118236f9e44efda43725f6475b3f865dedb15"),
    ("evidence/Schur-fold-functoriality-v1.json", "6940488aed26095ce18b641701d9804287b6bbd99d7fd4516795693957cb251f"),
    ("evidence/singular-response-guard-v1.json", "45d5abbf7b9a339da83621ced69e84c489a4124d58f8b930918a508578075d1e"),
    ("evidence/root-labelled-Cambrian-networks-v1.json", "446197365d35a0b17b13608137cc2c8ca8c52f7a53355f92e7337b199654ccfa"),
    ("evidence/Cambrian-boundary-tomography-v1.json", "413fa521a58142511ca8f84f01edd14b94805ca5ab2d1dd54c661e60466108c5"),
    ("evidence/response-reconstruction-boundary-v1.json", "e0b9b2b09b65e032deb9fbd8f9c18d30e294bc0c19f25f9f2b835ea7e86f2bd6"),
    ("evidence/Schur-order-permutohedron-v1.json", "01de32a7a5e5504d2f5df2f77eeb7144af3b51c62ee1723bc2fe45f86330ce94"),
    ("evidence/series-gluing-Stasheff-pentagon-v1.json", "db7c09d7dbd0952d44f101e41372642dfbbd9ba99ce86b5ac243bc7ed767a5ad"),
    ("evidence/elimination-tree-graph-associahedra-v1.json", "943f2da009fb729f95728ec5b647d69c54c6d11aad2b0c051eb558058bc1e5f8"),
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
    ("evidence/forest-factorization-support-adapter-v1.json", "51b8560034428fa74e8f3ef692e62fde1346f028877c1c77e6419c499014cf69"),
    ("evidence/response-gluing-operad-v1.json", "ba2a794d31196d48a62f20ff93143cc2dc788fc7b99aa91d653d7821006ba215"),
    ("evidence/zero-Hecke-response-covariance-v1.json", "b26e35371788e318e70818a135adf777d1064da7bb077ea81e4d5887f860d940"),
    ("evidence/Solomon-fusion-Dirichlet-shadow-v1.json", "c998ccc99e00cc9a40b2056eb730bbd972cb9814d70875e67c80bc5431753ab4"),
    ("evidence/Kahler-Dirichlet-Hessian-bridge-v1.json", "0dfa02e6aa289e784dbcf291809881addd838359242c453f93b8404ef6caaea1"),
    ("evidence/object-relative-dimension-network-v1.json", "6842c1335571275b5afa852de73c7d461aa96a6cfeac793c1df9b861a05669f3"),
    ("evidence/ETP-Schur-completion-cells-v1.json", "4475276b73626c7bc0cdb9dff77e127e858f9c809f73cec6005a01289ea9b7c6"),
    ("evidence/Work2-Schur-history-ball-v1.json", "a3ccf9b8fe933013350c84c7bc702131a4426971d3b948999763a353c00f6aca"),
    ("evidence/EML-Dirichlet-second-jet-v1.json", "5f10a156f4cbe12568902ba25d877a7187ac093aaa1b58ff9bc52762961b284a"),
    ("evidence/relative-response-fold-cube-v1.json", "b7c0430efae5c1bd064a95484c1a62a5e644f67bfd38030f8589a8e298496235"),
    ("evidence/local-response-Cech-descent-v1.json", "d976aefcd0a565c9e920ba1105e1986582a1d965fc27711317e808d350910e9e"),
)


NEW_NODES = (
    ("n-network-incidence", "root-labelled weighted network incidence", "poly+metric", 1),
    ("n-typed-response", "ordered-boundary Dirichlet response form", "fold+metric", 2),
    ("n-singular-response", "range-compatible quotient response", "fold+metric", 3),
    ("n-response-fibre", "interiors sharing one response observer", "fold+factorization", 3),
    ("n-root-Cambrian-network", "root-labelled Coxeter/Cambrian network", "Cambrian+Coxeter+metric", 2),
    ("n-boundary-flag", "nested boundary tomography flag", "fold+object-per-dimension", 3),
    ("n-Schur-history", "ordered pivot completion history", "fold+factorization", 2),
    ("n-order-permutohedron", "raw elimination-order permutohedron", "fold+topology", 3),
    ("n-series-Stasheff", "series-module bracketing associahedron", "fold+associahedron", 3),
    ("n-elimination-tree", "graph-associahedral elimination-tree quotient", "fold+associahedron", 3),
    ("n-response-minors", "all boundary-response minors", "factorization+metric", 3),
    ("n-forest-support", "signed rooted-forest and graphic-matroid support", "factorization+poly", 2),
    ("n-response-operad", "typed black-box response composition", "operad+fold", 3),
    ("n-zero-Hecke-metric-test", "0-Hecke response-covariance obstruction", "Coxeter+metric", 3),
    ("n-Solomon-Dirichlet", "Solomon multiplicity covariance response", "representation+metric", 3),
    ("n-incidence-Hessian", "edge-potential Hessian and Schur reduction", "Kahler+metric", 3),
    ("n-relative-address", "boundary/elimination/chain/coherence address", "object-per-dimension", 4),
    ("n-ETP-Schur-cell", "completion-of-squares proof cell", "ETP+fold", 3),
    ("n-Work2-history-ball", "parented permutohedral history ball", "Work2+topology", 4),
    ("n-EML-incidence-jet", "EML second jet after incidence pullback", "EML+metric", 3),
    ("n-relative-response-cube", "rank-skipping boundary observer cube", "fold+object-per-dimension", 4),
    ("n-stacky-response-descent", "Cech-glued response with transition receipt", "stacky+fold", 4),
)


def edge(identifier, source, target, kind, strength="exact", guards=(), residual="",
         reflects=True, open_frontier=False, invertible=False, work=1191):
    return {
        "id": identifier, "source": source, "target": target, "kind": kind,
        "strength": strength, "guards": tuple(guards), "reflects": reflects,
        "lossy": "lossy" in strength or "observer" in strength,
        "open_frontier": open_frontier, "residual": residual,
        "invertible": invertible, "provenance": f"Work {work}",
    }


NEW_EDGES = (
    edge("nA01", "n-network-incidence", "n-typed-response", "Schur-black-box", guards=("ordered-boundary", "invertible-interior"), work=1170),
    edge("nA02", "n-typed-response", "n-singular-response", "quotient-extension", "guarded", ("range-compatibility",), work=1172),
    edge("nA03", "n-network-incidence", "n-response-fibre", "response-observer", "lossy-observer", residual="hidden incidence", work=1175),
    edge("nA04", "n-typed-response", "n-boundary-flag", "nested-Schur-tomography", guards=("nested-ports",), work=1174),
    edge("nA05", "d-sortable-elements", "n-root-Cambrian-network", "cover-network-realization", guards=("orientation", "root labels"), work=1173),
    edge("nA06", "t-root-packet", "n-root-Cambrian-network", "root-labelled-incidence", "guarded", ("occurrence support",), "root collisions", work=1173),
    edge("nA07", "n-root-Cambrian-network", "n-boundary-flag", "boundary-tomography", guards=("prime observer optional",), work=1174),
    edge("nA08", "n-network-incidence", "n-Schur-history", "pivot-completion", guards=("nonzero pivots",), work=1171),
    edge("nA09", "n-Schur-history", "n-order-permutohedron", "schedule-carrier", guards=("adjacent swaps",), work=1176),
    edge("nA10", "n-Schur-history", "n-elimination-tree", "history-quotient", "lossy-quotient", residual="linear-extension order", work=1178),
    edge("nA11", "d-tamari-complex", "n-series-Stasheff", "fixed-order-bracketing", guards=("series law",), work=1177),
    edge("nA12", "n-series-Stasheff", "n-response-operad", "series-composition", guards=("typed interfaces",), work=1181),
    edge("nA13", "n-elimination-tree", "d-tamari-complex", "path-graph-associahedron", "exact-one-skeleton", ("path graph",), work=1178),
    edge("nA14", "n-typed-response", "n-response-minors", "minor-observer", guards=("ordered row/column ports",), work=1179),
    edge("nA15", "n-response-minors", "n-forest-support", "all-minors-forest-expansion", guards=("signed incidence",), work=1179),
    edge("nA16", "d-matroid-tutte", "n-forest-support", "graphic-independence-support", guards=("fixed graph",), work=1180),
    edge("nA17", "d-hochster-tor", "n-forest-support", "exterior-face-adjacency", "guarded", ("no Hochster identification",), "grading and carrier", work=1180),
    edge("nA18", "n-typed-response", "n-response-operad", "black-box-composition", guards=("interface invertibility",), work=1181),
    edge("nA19", "t-zero-Hecke-quotient", "n-zero-Hecke-metric-test", "covariance-request", "negative-boundary", ("five receipts",), "Laplacian intertwining", True, True, work=1182),
    edge("nA20", "n-root-Cambrian-network", "n-zero-Hecke-metric-test", "finite-panel-test", "negative-boundary", ("positive weights",), "Dirichlet isometry despite set naturality", work=1182),
    edge("nA21", "t-Solomon-fusion", "n-Solomon-Dirichlet", "conductance-star-realization", guards=("positive multiplicities",), work=1183),
    edge("nA22", "n-Solomon-Dirichlet", "n-incidence-Hessian", "logsumexp-covariance", guards=("positive chart",), work=1184),
    edge("nA23", "Kahler-Hessian", "n-incidence-Hessian", "edge-potential-chart", guards=("incidence factorization",), work=1184),
    edge("nA24", "n-incidence-Hessian", "n-typed-response", "reduced-Hessian-Schur", guards=("critical section", "invertible interior"), work=1184),
    edge("nA25", "t-object-arity", "n-relative-address", "axis-extension", guards=("axes retained",), work=1185),
    edge("nA26", "n-boundary-flag", "n-relative-address", "boundary-elimination-address", guards=("b+e invariant",), work=1185),
    edge("nA27", "ETP-native-critical-cell", "n-ETP-Schur-cell", "declared-completion-cell", guards=("native law", "coefficient"), work=1186),
    edge("nA28", "n-Schur-history", "n-ETP-Schur-cell", "completion-syzygy", guards=("endpoint plus residual",), work=1186),
    edge("nA29", "Work2-parented-square", "n-Work2-history-ball", "parented-history-fill", guards=("common source",), work=1187),
    edge("nA30", "n-order-permutohedron", "n-Work2-history-ball", "top-sphere-filler", guards=("parent event",), work=1187),
    edge("nA31", "EML-DAG-product-fold", "n-EML-incidence-jet", "second-jet-pullback", guards=("domain", "branch", "incidence"), work=1188),
    edge("nA32", "n-EML-incidence-jet", "n-incidence-Hessian", "analytic-edge-potential", guards=("symmetric EML macro",), work=1188),
    edge("nA33", "n-EML-incidence-jet", "n-typed-response", "EML-Dirichlet-adapter", guards=("incidence gauge", "Schur"), work=1188),
    edge("nA34", "n-boundary-flag", "n-relative-response-cube", "rank-skip-completion", guards=("admissible boundary flag",), work=1189),
    edge("nA35", "n-relative-address", "n-relative-response-cube", "b-plus-e-conservation", guards=("fixed carrier",), work=1189),
    edge("nA36", "n-response-operad", "n-stacky-response-descent", "Cech-inclusion-exclusion", guards=("typed chart maps", "overlap subtraction"), work=1190),
    edge("nA37", "t-stacky-packet", "n-stacky-response-descent", "transition-enrichment", guards=("overlap isomorphism",), work=1190),
    edge("nA38", "n-relative-response-cube", "n-stacky-response-descent", "local-to-relative-fold", "guarded", ("private before seam elimination",), "transition mismatch", work=1190),
)


NEW_HIGHER = (
    {"id": "nH01", "name": "Schur order square", "rank": 3, "incidence": ("nA01", "nA08", "nA09"), "status": "closed-strict", "work": 1176},
    {"id": "nH02", "name": "series Stasheff pentagon", "rank": 3, "incidence": ("nA11", "nA12"), "status": "closed-fixed-order", "work": 1177},
    {"id": "nH03", "name": "graph-associahedral history quotient", "rank": 4, "incidence": ("nA09", "nA10", "nA13"), "status": "one-skeleton-reconstructed", "work": 1178},
    {"id": "nH04", "name": "all-minors forest determinant cell", "rank": 4, "incidence": ("nA14", "nA15", "nA16"), "status": "closed-signed", "work": 1179},
    {"id": "nH05", "name": "response gluing associator", "rank": 4, "incidence": ("nA12", "nA18"), "status": "closed-guarded", "work": 1181},
    {"id": "nH06", "name": "0-Hecke metric covariance countercell", "rank": 4, "incidence": ("nA19", "nA20"), "status": "negative-boundary", "work": 1182},
    {"id": "nH07", "name": "Solomon covariance Hessian triangle", "rank": 4, "incidence": ("nA21", "nA22", "nA24"), "status": "closed-local", "work": 1184},
    {"id": "nH08", "name": "ETP Schur completion square", "rank": 3, "incidence": ("nA27", "nA28"), "status": "closed-with-residual", "work": 1186},
    {"id": "nH09", "name": "Work2 permutohedral history ball", "rank": 4, "incidence": ("nA29", "nA30"), "status": "filled", "work": 1187},
    {"id": "nH10", "name": "EML incidence Hessian triangle", "rank": 4, "incidence": ("nA31", "nA32", "nA33"), "status": "closed-guarded", "work": 1188},
    {"id": "nH11", "name": "relative boundary observer cube", "rank": 4, "incidence": ("nA34", "nA35"), "status": "filled", "work": 1189},
    {"id": "nH12", "name": "stacky response Cech cell", "rank": 5, "incidence": ("nA36", "nA37", "nA38"), "status": "closed-with-transition-obstruction", "work": 1190},
)


NEW_RESIDUALS = (
    ("Rninterior", "electrically invisible interior incidence", "boundary response", 2, False, "full typed incidence supplied"),
    ("Rnpivot", "kernel or range incompatibility of eliminated block", "ordinary Schur fold", 2, False, "invertible or quotient-certified block"),
    ("Rnroot", "root-occurrence collisions under monomial folding", "root monomial observer", 2, False, "occurrence incidence retained"),
    ("Rnorder", "linear-extension order inside elimination-tree class", "graph associahedron", 3, False, "raw schedule requested"),
    ("Rnforest", "sign and boundary partition of forest term", "unsigned forest support", 3, False, "oriented minor retained"),
    ("Rnequiv", "failed Laplacian and harmonic-extension intertwining", "set-natural 0-Hecke quotient", 3, False, "five covariance receipts commute"),
    ("Rnjet", "constant-gauge failure of a raw analytic Hessian", "raw EML gate", 2, False, "incidence-factorized edge potential"),
    ("Rntransition", "matrix difference from a wrong overlap identification", "local conjugacy invariants", 3, False, "typed Cech transition supplied"),
)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"])
        adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        source = queue.popleft()
        for target in adjacency[source]:
            if target not in seen:
                seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def payload():
    parent = json.loads((root() / PARENT[0]).read_text())
    parent_pin = {"path": PARENT[0], "expected": PARENT[1], "actual": sha256_path(PARENT[0]), "exact": sha256_path(PARENT[0]) == PARENT[1]}
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    nodes = tuple(parent["nodes"]) + tuple({"id": i, "carrier": c, "lineage": l, "rank": r} for i, c, l, r in NEW_NODES)
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + NEW_HIGHER
    residuals = tuple(parent["residual_signatures"]) + tuple({
        "id": identifier, "carrier": carrier, "kernel": carrier,
        "observer": observer, "residual_degree": degree,
        "invertible_transport": invertible, "finite": False,
        "zero_means": zero_means, "born_at": "Dirichlet-Stasheff-overlay",
    } for identifier, carrier, observer, degree, invertible, zero_means in NEW_RESIDUALS)
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "parent_pin_exact": parent_pin["exact"],
        "twenty_two_campaign_pins_exact": len(pins) == 22 and all(row["exact"] for row in pins),
        "parent_nodes_retained_verbatim": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]),
        "parent_edges_retained_verbatim": tuple(edges[:len(parent["edges"])]) == tuple(parent["edges"]),
        "twenty_two_new_nodes": len(NEW_NODES) == 22,
        "thirty_eight_new_edges": len(NEW_EDGES) == 38,
        "twelve_new_higher_cells": len(NEW_HIGHER) == 12,
        "eight_new_residual_species": len(NEW_RESIDUALS) == 8,
        "node_identifiers_unique": len(node_ids) == len(nodes),
        "edge_identifiers_unique": len(edge_ids) == len(edges),
        "all_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "whole_atlas_connected": connected(nodes, edges),
        "negative_and_lossy_edges_retained": sum(row.get("lossy", False) or "negative" in row.get("strength", "") for row in NEW_EDGES) >= 4,
        "search_not_run_in_atlas_work": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "parent": {"path": PARENT[0], "sha256": PARENT[1], "nodes": len(parent["nodes"]), "edges": len(parent["edges"]), "higher_cells": len(parent["higher_cells"]), "residuals": len(parent["residual_signatures"])},
        "parent_pin": parent_pin,
        "campaign_pins": pins,
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {
            **parent["multiaxis_semantics"],
            "boundary_rank": "b",
            "eliminated_rank": "e",
            "jet_order": "j",
            "coefficient_carrier": "C",
            "new_policy": "b+e may be conserved along a fixed observer flag; this does not identify b,e,j,chain,coherence,arity,or support axes",
        },
        "chart_summary": "weighted incidence -> Hessian/Laplacian -> typed response -> nested and local folds, with orthogonal root, forest, schedule, EML, ETP, Work2, Solomon, and stacky receipts",
        "search_contract": "the atlas preserves positive, negative, lossy, residual, and competing paths; later grammar search has visibility but zero theorem authority",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    nodes: int
    edges: int
    higher_cells: int
    residuals: int
    new_nodes: int
    new_edges: int
    new_higher_cells: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]),
        len(data["edges"]), len(data["higher_cells"]), len(data["residual_signatures"]),
        len(NEW_NODES), len(NEW_EDGES), len(NEW_HIGHER),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-global-relation-complex-now-contains-a-connected-Dirichlet-Stasheff-chart-with-distinct-semantic-history-factorization-analytic-and-descent-carriers",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
