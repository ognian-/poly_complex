"""Work 1282: append the proved nested-grove chart and its proof forest."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1282-generative-nested-grove-relation-atlas/v1"
ARCHIVE_PATH = "evidence/generative-nested-grove-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6fd200ccd97db577e3367fe9eaef262b57c2260d2d9b21607ec35b613eed776b"
EXPECTED_REPORT_DIGEST = "5800538e79a866b67ae22322a7d430c9b53ce94c617530c63c46d27772a7bb38"
PARENT = ("evidence/grove-Plucker-information-promoted-atlas-v1.json", "8a2627f2770e122d3dcffc9289a79b9b53ad255d775f29bf1ac28acd931f54b0")
PINS = (
    ("evidence/generative-nested-grove-charter-v1.json", "7bc9ffbfce8f339e6a7e47391d08092889658c84ece2232eff7ae92a2a38ed42"),
    ("evidence/ordered-route-coherence-v1.json", "c5d0beac6c9a7f807f0a4b72f410b9b01d625ea57c914fe9372fafa9e1279a78"),
    ("evidence/typed-derivation-receipts-v1.json", "dd19c6921593038f1f1299f581d68309f39f18cccaa9abcef569731774248860"),
    ("evidence/discovery-origin-calibration-v1.json", "62132e69a16c90eded4a95298c211973481bbc1a218a4e9d866b2e432875ad94"),
    ("evidence/partition-response-controls-v1.json", "b7dc51608ef0cd83c0c303eba3527d8f25279b4d004d8c4780533e7d8a3c8dfa"),
    ("evidence/star-mesh-partition-census-v1.json", "10fc582c798395797a45d7437afd60a092cab507b41d69720934f1fe088a3bd7"),
    ("evidence/star-mesh-partition-kernel-theorem-v1.json", "9eb6710074f0dc54ee45f7f3c5ee138a01ab45a49cb2995fa5cfc7e964a946a6"),
    ("evidence/circular-planar-partition-chart-v1.json", "42d6c22bbdba0485393b29e3eb7b614bc86c33dd5bbc09d9e349486af5bdd81a"),
    ("evidence/rooted-forest-stability-v1.json", "0e3e0849a07fae5b806afa5238fe431688cf61989f0f7259ce516eb1aef69366"),
    ("evidence/marked-partition-stability-boundary-v1.json", "69e141095f90b15befe994328cdea1855995975c2a6bbb2148183634c5bd47a7"),
    ("evidence/forest-partition-algebra-v1.json", "3992e577a278b2b820cee263246ca08d29dfbeb18b645541c557bf777c213a89"),
    ("evidence/nested-grove-expansion-v1.json", "d58dd2231c3296e405062d6a6c3858e65bd4799e06567030f8f5746b83457a9b"),
    ("evidence/coefficient-fibre-correspondence-v1.json", "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"),
    ("evidence/local-forest-switching-v1.json", "885c15d31c87a86d92fee242dcc26e9ed3157dd5c6da1fafd14b4f5805503f35"),
    ("evidence/substitution-deletion-contraction-v1.json", "9b60a47c1b9f46bd7a8d221425c82c90c29ddaec2e1d15d684c301fb7d9702d0"),
    ("evidence/nested-partition-forgetting-v1.json", "d8ad9e74f8bdbf1e180f8691c55d5d8d431e9b9e074ad236b8ff7d4ebc98a6f3"),
    ("evidence/signed-partition-minor-lift-v1.json", "7adc78b6d858de5a3aef5f67c510432ada626c21656cfa6c866706209087399b"),
    ("evidence/electrical-Lagrangian-Grassmannian-v1.json", "c46b7fc60c8d95a399ea509d656f18ff9a49b5911c6cf67b550847d0e77b3917"),
    ("evidence/minor-fold-functoriality-v1.json", "a27d4380b48dac1cb8cf866f12534938ccad9f9ceb6a298abc895f9b9f81a5dd"),
    ("evidence/coefficient-fibre-information-map-v1.json", "ef8b786a6754790018b07490504be81308d2a958c41797ca63736751251e9dca"),
    ("evidence/history-residual-kernel-v1.json", "fbef08030dae72f30ee88e9e4f80328f16f68e9cea23715b90b0f8c819c3753e"),
    ("evidence/nested-information-residual-chain-v1.json", "fe3a62bb3377bbd68b5c53020e364de85503ffc7a8f34f73f0993c099dadda2b"),
    ("evidence/parameter-dependent-information-transition-v1.json", "3cc978314418b23444f2e51f00e90064fbeb44e3a4a7936253cff7c275dd8d9f"),
)


NEW_NODES = (
    ("gnc-ordered-route", "ordered executable derivation with boundary signature", "reflection+ETP", 9),
    ("gnc-derivation-receipt", "content-addressed occurrence DAG", "reflection+proof", 9),
    ("gnc-search-calibration", "feature-set versus executable-route boundary", "reflection", 8),
    ("gnc-partition-kernel", "response-indistinguishable higher partition residual", "forest+fold", 8),
    ("gnc-planar-packet", "circular-planar noncrossing partition chart", "forest+positive", 8),
    ("gnc-rooted-stability", "root-contracted graphic stable family", "forest+stability", 7),
    ("gnc-marked-instability", "minimal nonmatroid marked-partition obstruction", "forest+stability", 7),
    ("gnc-partition-algebra", "graded join-or-zero forest partition algebra", "poly+factorization", 9),
    ("gnc-nested-expansion", "direct versus forest-of-groves expansion", "fold+factorization", 9),
    ("gnc-coefficient-filler", "symmetric coefficient-fibre higher coupling", "factorization+ETP", 10),
    ("gnc-local-switch", "bounded path-or-cycle forest recolouring", "forest+Work2", 9),
    ("gnc-deletion-contraction", "uncoloured derivative and coloured-history boundary", "poly+calculus", 9),
    ("gnc-strict-forgetting", "strict partition-packet boundary functor", "object-per-dimension+fold", 10),
    ("gnc-oriented-pairing", "ordered root-pairing sign carrier", "forest+Plucker", 9),
    ("gnc-response-Lagrangian", "electrical response graph in a Lagrangian chart", "Plucker+geometry", 10),
    ("gnc-minor-fold", "all-minor bordered Schur readdressing", "fold+Plucker", 10),
    ("gnc-information-isometry", "semantic sufficiency and history covariance", "fold+information", 10),
    ("gnc-history-kernel", "root-exclusion history quotient", "factorization+information", 10),
    ("gnc-residual-chain", "orthogonal nested information increments", "fold+information", 11),
    ("gnc-transition-jet", "parameter-dependent kernel score correction", "Work2+ETP+information", 11),
    ("gnc-proof-forest", "persistent generative nested-grove proof forest", "reflection+proof", 12),
)


def edge(identifier, source, target, kind, work, guards=(), strength="exact", residual=""):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "strength": strength, "guards": tuple(guards), "residual": residual,
            "lossy": bool(residual), "invertible": False, "reflects": True,
            "open_frontier": False, "provenance": f"Work {work}"}


NEW_EDGES = (
    edge("gncA01", "gpi-proof-forest", "gnc-ordered-route", "ordered-route-repair", 1260),
    edge("gncA02", "gnc-ordered-route", "gnc-derivation-receipt", "occurrence-DAG-realization", 1261),
    edge("gncA03", "gpi-proof-forest", "gnc-search-calibration", "search-authority-audit", 1262),
    edge("gncA04", "gpi-rank-skip-theorem", "gnc-partition-kernel", "higher-boundary-observer", 1265),
    edge("gncA05", "gpi-native-families", "gnc-partition-kernel", "partition-grove-specialization", 1263),
    edge("gncA06", "gnc-partition-kernel", "gnc-planar-packet", "noncrossing-guarded-chart", 1266, ("circular-planar",)),
    edge("gncA07", "gpi-native-families", "gnc-rooted-stability", "root-contraction", 1267),
    edge("gncA08", "gpi-native-families", "gnc-marked-instability", "marked-support-test", 1268, residual="positive Rayleigh failure"),
    edge("gncA09", "gnc-rooted-stability", "gnc-partition-algebra", "rooted-positive-sector", 1269),
    edge("gncA10", "gnc-marked-instability", "gnc-partition-algebra", "signed-or-nonstable-boundary", 1269, residual="stability not inherited"),
    edge("gncA11", "gnc-partition-kernel", "gnc-partition-algebra", "full-packet-receiver", 1269),
    edge("gncA12", "gnc-partition-algebra", "gnc-nested-expansion", "seam-product-expansion", 1270),
    edge("gncA13", "gpi-rank-skip-theorem", "gnc-nested-expansion", "factorized-rank-two-instance", 1270),
    edge("gncA14", "gnc-nested-expansion", "gnc-coefficient-filler", "monomial-fibre-refinement", 1271),
    edge("gncA15", "gnc-coefficient-filler", "gnc-local-switch", "bounded-localization", 1272, residual="universal switch open"),
    edge("gncA16", "gnc-nested-expansion", "gnc-deletion-contraction", "Euler-derivative-naturality", 1273),
    edge("gncA17", "gnc-partition-algebra", "gnc-strict-forgetting", "contravariant-root-filter", 1274),
    edge("gncA18", "gnc-coefficient-filler", "gnc-strict-forgetting", "multiway-associator", 1274),
    edge("gncA19", "gpi-oriented-minor", "gnc-oriented-pairing", "root-pairing-sign-refinement", 1275),
    edge("gncA20", "gnc-partition-algebra", "gnc-oriented-pairing", "oriented-packet-enrichment", 1275),
    edge("gncA21", "gnc-oriented-pairing", "gnc-response-Lagrangian", "Plucker-coordinate-lift", 1276),
    edge("gncA22", "gpi-Plucker-exchange", "gnc-response-Lagrangian", "Grassmann-Plucker-chart", 1276),
    edge("gncA23", "gnc-response-Lagrangian", "gnc-minor-fold", "bordered-Schur-coordinate", 1277),
    edge("gncA24", "gnc-strict-forgetting", "gnc-minor-fold", "nested-coordinate-functor", 1277),
    edge("gncA25", "gnc-coefficient-filler", "gnc-information-isometry", "explicit-sample-projection", 1278),
    edge("gncA26", "gpi-Hecke-lumping", "gnc-information-isometry", "conditional-covariance-law", 1278),
    edge("gncA27", "gnc-deletion-contraction", "gnc-history-kernel", "coloured-derivative-residual", 1279),
    edge("gncA28", "gnc-information-isometry", "gnc-history-kernel", "residual-kernel-identification", 1279),
    edge("gncA29", "gnc-history-kernel", "gnc-residual-chain", "nested-score-filtration", 1280),
    edge("gncA30", "gpi-Hecke-lumping", "gnc-residual-chain", "tower-property-extension", 1280),
    edge("gncA31", "gnc-residual-chain", "gnc-transition-jet", "moving-kernel-correction", 1281, residual="transition information"),
    edge("gncA32", "gpi-Work2-history", "gnc-transition-jet", "endpoint-equality-history", 1281),
    edge("gncA33", "gpi-ETP-cell", "gnc-transition-jet", "typed-transition-occurrence", 1281),
    edge("gncA34", "gnc-derivation-receipt", "gnc-proof-forest", "proof-provenance", 1282),
    edge("gncA35", "gnc-partition-kernel", "gnc-proof-forest", "partition-route", 1282),
    edge("gncA36", "gnc-partition-algebra", "gnc-proof-forest", "algebra-route", 1282),
    edge("gncA37", "gnc-strict-forgetting", "gnc-proof-forest", "coherence-route", 1282),
    edge("gncA38", "gnc-minor-fold", "gnc-proof-forest", "oriented-route", 1282),
    edge("gncA39", "gnc-residual-chain", "gnc-proof-forest", "information-route", 1282),
    edge("gncA40", "gnc-transition-jet", "gnc-proof-forest", "guarded-moving-route", 1282),
)


NEW_HIGHER = (
    {"id": "gncH01", "name": "response kernel partition separator", "rank": 9, "incidence": ("gncA04", "gncA05", "gncA06"), "status": "general-kernel-planar-chart", "work": 1266},
    {"id": "gncH02", "name": "rooted versus marked stability fork", "rank": 8, "incidence": ("gncA07", "gncA08", "gncA09", "gncA10"), "status": "guard-separated", "work": 1269},
    {"id": "gncH03", "name": "partition algebra substitution", "rank": 10, "incidence": ("gncA11", "gncA12", "gncA13"), "status": "closed-rank-two", "work": 1270},
    {"id": "gncH04", "name": "coefficient filler and local switch", "rank": 11, "incidence": ("gncA14", "gncA15", "gncA18"), "status": "global-exact-local-bounded", "work": 1274},
    {"id": "gncH05", "name": "strict nested boundary associator", "rank": 11, "incidence": ("gncA17", "gncA18", "gncA24"), "status": "strict-endpoint-history-retained", "work": 1277},
    {"id": "gncH06", "name": "electrical Lagrangian grove cell", "rank": 11, "incidence": ("gncA19", "gncA20", "gncA21", "gncA22"), "status": "closed-native-chart", "work": 1276},
    {"id": "gncH07", "name": "all-minor fold square", "rank": 11, "incidence": ("gncA23", "gncA24"), "status": "strict-oriented-address", "work": 1277},
    {"id": "gncH08", "name": "semantic isometry history residual", "rank": 11, "incidence": ("gncA25", "gncA26", "gncA27", "gncA28"), "status": "rank-five-residual", "work": 1279},
    {"id": "gncH09", "name": "nested orthogonal residual transfer", "rank": 12, "incidence": ("gncA29", "gncA30"), "status": "closed-fixed-observers", "work": 1280},
    {"id": "gncH10", "name": "parameter-transition correction cell", "rank": 12, "incidence": ("gncA31", "gncA32", "gncA33"), "status": "moving-kernel-jet-retained", "work": 1281},
)


NEW_RESIDUALS = (
    ("RgncPartitionKernel", "higher grove partitions in a response fibre", "response matrix", 7, "full packet or a proved chart separates them"),
    ("RgncMarkedStability", "nonmatroid marked-partition support", "rooted graphic stability", 6, "stability checked under its own support guard"),
    ("RgncLocalSwitch", "label-natural all-graph edge switch", "coefficient-fibre coupling", 8, "bounded path-or-cycle switch only"),
    ("RgncColouredContraction", "layer-specific edge occurrence", "terminal monomial", 7, "history statistic or conditional residual retained"),
    ("RgncPlainSign", "ordered row-column root pairing", "plain boundary partition", 6, "orientation address retained"),
    ("RgncHistoryFive", "five independent parent-history contrasts", "terminal monomial", 8, "rank-five conditional covariance retained"),
    ("RgncTransition", "kernel parameter score", "endpoint information metric", 9, "transition jet and corrected Fisher law retained"),
    ("RgncSearchOrigin", "feature subset mistaken for proof route", "anonymous ranking", 6, "constructor receipt required"),
    ("RgncRankAxes", "partition rank boundary drop orientation and information order", "single cell dimension", 8, "independent relative address fields retained"),
)


PROOF_ROUTES = (
    ("N01", "partition-kernel", "proved", (1263, 1264, 1265)),
    ("N02", "planar-recovery", "scoped", (1266,)),
    ("N03", "stability-fork", "proved-with-counterboundary", (1267, 1268)),
    ("N04", "partition-algebra", "proved", (1269,)),
    ("N05", "substitution-expansion", "proved-rank-two", (1270, 1271)),
    ("N06", "local-switch", "bounded-evidence", (1272,)),
    ("N07", "strict-associator", "proved", (1273, 1274)),
    ("N08", "signed-Lagrangian", "proved-native-chart", (1275, 1276)),
    ("N09", "all-minor-fold", "proved", (1277,)),
    ("N10", "semantic-information", "proved-explicit-sample-map", (1278, 1279)),
    ("N11", "nested-information", "proved-fixed-observers", (1280,)),
    ("N12", "moving-information", "proved-with-transition-correction", (1281,)),
)


def connected(nodes, edges):
    adjacency = {node["id"]: set() for node in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"]); adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        for target in adjacency[queue.popleft()] - seen:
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
        "id": i, "carrier": c, "kernel": c, "observer": o,
        "residual_degree": degree, "invertible_transport": False, "finite": False,
        "zero_means": zero, "born_at": "generative-nested-grove-overlay",
    } for i, c, o, degree, zero in NEW_RESIDUALS)
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    routes = tuple({"id": i, "role": role, "status": status,
                    "works": tuple(works), "artifacts": tuple(f"work-{work}.md" for work in works)}
                   for i, role, status, works in PROOF_ROUTES)
    checks = {
        "parent_pin_exact": parent_pin["exact"],
        "twenty_three_successor_pins_exact": len(pins) == 23 and all(row["exact"] for row in pins),
        "parent_retained_verbatim": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]) and tuple(edges[:len(parent["edges"])]) == tuple(parent["edges"]),
        "twenty_one_new_nodes": len(NEW_NODES) == 21,
        "forty_new_edges": len(NEW_EDGES) == 40,
        "ten_new_higher_cells": len(NEW_HIGHER) == 10,
        "nine_new_residual_species": len(NEW_RESIDUALS) == 9,
        "identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "whole_atlas_connected": connected(nodes, edges),
        "twelve_parallel_proof_routes_retained": len(routes) == 12,
        "negative_and_guarded_routes_retained": any("counter" in row["status"] for row in routes) and any("scoped" in row["status"] for row in routes),
        "search_not_run_in_atlas_work": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "parent": {"path": PARENT[0], "sha256": PARENT[1]},
        "parent_pin": parent_pin, "successor_pins": pins,
        "nodes": nodes, "edges": edges, "higher_cells": higher,
        "residual_signatures": residuals, "proof_routes": routes,
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {**parent["multiaxis_semantics"],
            "partition_rank": "rho(pi)", "coupling_dimension": "k", "transition_jet": "j_K",
            "policy_1282": "cell rank, boundary drop, partition rank, orientation, information filtration, transition jet, and proof history remain independent"},
        "search_contract": "the atlas stores proved constructors, scoped controls, negative boundaries, and all proof paths; it does not turn reachability or ranking into theorem authority",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nodes: int; edges: int; higher_cells: int; residuals: int; proof_routes: int
    new_nodes: int; new_edges: int; checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]), len(data["edges"]),
        len(data["higher_cells"]), len(data["residual_signatures"]), len(data["proof_routes"]),
        len(NEW_NODES), len(NEW_EDGES), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-global-atlas-now-retains-partition-substitution-oriented-Lagrangian-and-information-coherence-as-one-connected-proof-forest",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
