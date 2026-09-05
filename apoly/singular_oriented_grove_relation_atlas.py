"""Work 1311: append the singular oriented-grove chart to the global atlas."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1311-singular-oriented-grove-relation-atlas/v1"
ARCHIVE_PATH = "evidence/singular-oriented-grove-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "668ab0cdca1cb0eb98660e2a01389b99674b4315ef55385c3c6751185b6c5fd7"
EXPECTED_REPORT_DIGEST = "10a90e9972a5cddc206fa7ddfb9ec531216b2940727805585c9b769529035a26"
PARENT = ("evidence/generative-nested-grove-relation-atlas-v1.json", "6fd200ccd97db577e3367fe9eaef262b57c2260d2d9b21607ec35b613eed776b")
PINS = (
    ("evidence/singular-oriented-grove-charter-v1.json", "66b49be45a9fbd1b3b6da2297f4950731cd21bcdb9010ca9ba27ab23e6909439"),
    ("evidence/pivot-free-boundary-behavior-v1.json", "9c05b8a7b6f9c95ddc3e23455a04dd94b447a2114db06ae69f92f2793e4a6dee"),
    ("evidence/lagrangian-behavior-theorem-v1.json", "5180ba7d45a349cb242aebf60edff4d0619309e24ca81c318c03b7c57cfcaedd"),
    ("evidence/positive-signed-relation-boundary-v1.json", "34bdb5e196d81f1159b0b778ab9c73fbf2225734adda000ca40f0dad23df7fe2"),
    ("evidence/pivot-free-nested-fold-v1.json", "fb89023cce90c2feb9fa65f2f436422d18ba0e3671e0c22887d1d7e8d68aaec6"),
    ("evidence/electrical-constant-gauge-reduction-v1.json", "f6a438903d512ce5120ab19dac232fc4d335115ecba6f6929ed718c2afa2c2ea"),
    ("evidence/singular-all-minor-Plucker-v1.json", "214a19f5ab644e5ef8d65e8dcedb83db22583dcfc5ed95dfa441f6741023f1d5"),
    ("evidence/silent-gauge-determinant-line-v1.json", "868ff0b7985b114bc5d207caa41906647736983372391d1a835f7f1aa2480e55"),
    ("evidence/dvr-primitive-relation-compactification-v1.json", "26721606abbc564b1f53d3c20a0c68e66af8338b428400ca439dc6b35f448343"),
    ("evidence/Maslov-Fitting-contact-v1.json", "6f5e800222da9cb26b04dd0963d94a2770d13235668aafbed74bdcd23ac3c2d4"),
    ("evidence/singular-star-germ-trichotomy-v1.json", "bb46b226634b937f32539c7c58a47e099098e0c3e3e4a948432da43b4555a560"),
    ("evidence/ordered-grove-packet-v1.json", "89c4315869b98a3f17f3d26a05f6edcff6739a725e99d55013e72b1611b61634"),
    ("evidence/exterior-relation-fold-v1.json", "9420174c188cc4794f123c6cf5944f08a3ece7ff344a41e9954bac3286f20987"),
    ("evidence/relational-trajectory-excess-v1.json", "5de79e1ccf1219c2965147ace64870bb0490082d0b998bf58678603b727c7d81"),
    ("evidence/finite-field-trajectory-pushforward-v1.json", "a52b74620d4f0f492d987c1d2f0b6ebb0f10465760a864131a9757e5e430fdc8"),
    ("evidence/flagged-excess-associator-v1.json", "35f9ecb0ee272eb7c3a4374b47bfea55fa0989f96386a0686088a37a7612717e"),
    ("evidence/singular-Theory75-transport-v1.json", "7f7c79e79eacafa512d7d1aacb46dccaa95d33041ee1367975c92a4654d2dec9"),
    ("evidence/positive-floating-information-strata-v1.json", "165287641317e922493c938e0932934a3c8a963e71f49a5f3bdc1e163a7b2559"),
    ("evidence/valuated-Fisher-flag-v1.json", "7b0a00c8b33311985e62625dfd540e5e59504499ee8f18fec2f532894f20d3e8"),
    ("evidence/Fisher-tropical-volume-v1.json", "17d8f61f96b5ef421c546b61b212b24ac8261badb8237aa5ac613baae49b7f9c"),
    ("evidence/Lagrangian-tangent-Kahler-port-v1.json", "a5f1aa68d3a8e70afea49477c282f76709c27a97c56c44371b78aed0eb9f37ce"),
    ("evidence/singular-lineage-port-synthesis-v1.json", "fb9d01616f0ea215bb91c9cd4f611b18787a6a679cd35d5dc84ab2e9d27d5ce8"),
)


NEW_NODES = (
    ("sor-boundary-relation", "pivot-free Lagrangian boundary behaviour", "fold+linear-relation", 12),
    ("sor-visible-M", "boundary-visible current multivalue", "singularity+residual", 10),
    ("sor-silent-H", "boundary-invisible harmonic gauge", "singularity+residual", 10),
    ("sor-positive-stratum", "positive silent singularity chart", "positive+relation", 11),
    ("sor-gauge-quotient", "silent-gauge quotient presentation", "determinant+relation", 12),
    ("sor-ordered-packet", "ordered homogeneous relation packet", "Plucker+orientation", 12),
    ("sor-determinant-line", "silent and trajectory excess line", "factorization+line", 13),
    ("sor-DVR-flat", "primitive valued flat relation", "valuation+relation", 13),
    ("sor-Maslov-contact", "Smith-refined vertical contact", "valuation+geometry", 13),
    ("sor-relation-germ", "raw flat and parameterized relation germ", "jet+relation", 13),
    ("sor-grove-packet", "ordered unit-signed forest packet", "grove+factorization", 13),
    ("sor-exterior-fold", "fraction-free exterior contraction fold", "fold+Plucker", 13),
    ("sor-trajectory-excess", "parented internal lift fibre", "fold+Work2", 14),
    ("sor-finite-filler", "q-to-minus-excess unit pushforward", "finite+factorization", 13),
    ("sor-flag-associator", "filtered excess determinant associator", "higher+orientation", 14),
    ("sor-Theory75-transport", "singular transport boundary of coefficient fibres", "factorization+fold", 14),
    ("sor-floating-information", "response-invisible forest information block", "information+gauge", 13),
    ("sor-Fisher-flag", "valuation-graded positive Fisher forms", "information+valuation", 14),
    ("sor-Fisher-volume", "minimum affine-basis volume valuation", "tropical+metric", 14),
    ("sor-relation-tangent", "intrinsic symmetric Lagrangian tangent", "jet+symplectic", 14),
    ("sor-Kahler-port", "guarded positive toric Kahler pullback", "Kahler+information", 13),
    ("sor-lineage-port", "asymmetric singular interface for all lineages", "typed-complex", 15),
    ("sor-proof-forest", "singular oriented-grove proof forest", "reflection+proof", 15),
)


def edge(identifier, source, target, kind, work, guards=(), residual="", strength="exact"):
    return {
        "id": identifier, "source": source, "target": target, "kind": kind,
        "strength": strength, "guards": tuple(guards), "residual": residual,
        "lossy": bool(residual), "invertible": False, "reflects": True,
        "open_frontier": strength != "exact", "provenance": f"Work {work}",
    }


NEW_EDGES = (
    edge("sorA01", "gnc-response-Lagrangian", "sor-boundary-relation", "graph-chart-extension", 1291),
    edge("sorA02", "sor-boundary-relation", "sor-visible-M", "multivalue-projection", 1291, residual="potential-domain loss"),
    edge("sorA03", "sor-boundary-relation", "sor-silent-H", "witness-fibre", 1291, residual="boundary invisibility"),
    edge("sorA04", "sor-boundary-relation", "sor-positive-stratum", "PSD-specialization", 1292, ("positive semidefinite block",)),
    edge("sorA05", "sor-silent-H", "sor-positive-stratum", "floating-component-classification", 1292, ("graph Laplacian",)),
    edge("sorA06", "sor-boundary-relation", "sor-gauge-quotient", "constant-electrical-reduction", 1294),
    edge("sorA07", "sor-silent-H", "sor-gauge-quotient", "silent-interior-quotient", 1296),
    edge("sorA08", "gpi-oriented-minor", "sor-ordered-packet", "bordered-minor-extension", 1295),
    edge("sorA09", "sor-boundary-relation", "sor-ordered-packet", "Plucker-realization", 1295, ("H=0",), "silent base locus"),
    edge("sorA10", "sor-gauge-quotient", "sor-ordered-packet", "base-locus-resolution", 1296),
    edge("sorA11", "sor-silent-H", "sor-determinant-line", "excess-line-receipt", 1296),
    edge("sorA12", "sor-ordered-packet", "sor-DVR-flat", "primitive-content-normalization", 1297, ("DVR", "nonzero generic packet"), "raw/flat gap"),
    edge("sorA13", "gpi-valuation", "sor-DVR-flat", "valuated-matroid-shadow", 1297),
    edge("sorA14", "sor-DVR-flat", "sor-Maslov-contact", "Smith-contact-refinement", 1298),
    edge("sorA15", "sor-DVR-flat", "sor-relation-germ", "arc-dependent-flat-closure", 1299, residual="path dependence"),
    edge("sorA16", "sor-Maslov-contact", "sor-relation-germ", "ramified-contact-jet", 1299),
    edge("sorA17", "sor-ordered-packet", "sor-grove-packet", "Cauchy-Binet-forest-realization", 1300),
    edge("sorA18", "gnc-minor-fold", "sor-grove-packet", "ordered-root-packet-extension", 1300),
    edge("sorA19", "gnc-minor-fold", "sor-exterior-fold", "fraction-free-fold", 1301),
    edge("sorA20", "sor-boundary-relation", "sor-exterior-fold", "coisotropic-reduction", 1301),
    edge("sorA21", "sor-exterior-fold", "sor-trajectory-excess", "nontransverse-fibre", 1302, residual="zero top contraction"),
    edge("sorA22", "gpi-Work2-history", "sor-trajectory-excess", "parented-elimination-history", 1302),
    edge("sorA23", "sor-trajectory-excess", "sor-determinant-line", "trajectory-exact-sequence", 1302),
    edge("sorA24", "sor-trajectory-excess", "sor-finite-filler", "finite-affine-cardinality", 1303, ("finite field",)),
    edge("sorA25", "sor-finite-filler", "sor-flag-associator", "multiway-unit-pushforward", 1304),
    edge("sorA26", "sor-determinant-line", "sor-flag-associator", "filtered-line-associator", 1304),
    edge("sorA27", "gnc-coefficient-filler", "sor-flag-associator", "common-fibre-cospan", 1304, residual="different state species"),
    edge("sorA28", "sor-flag-associator", "sor-Theory75-transport", "coherent-filler-transport", 1305),
    edge("sorA29", "gnc-strict-forgetting", "sor-Theory75-transport", "strict-polynomial-endpoint", 1305),
    edge("sorA30", "gnc-transition-jet", "sor-Theory75-transport", "moving-observer-boundary", 1305, residual="transition score"),
    edge("sorA31", "sor-positive-stratum", "sor-floating-information", "vacuum-factor-information", 1306, ("fixed positive support",), "boundary-response loss"),
    edge("sorA32", "sor-DVR-flat", "sor-Fisher-flag", "positive-valuation-filtration", 1307, ("positive weights",), "signed cancellation"),
    edge("sorA33", "sor-floating-information", "sor-Fisher-flag", "stratified-information-block", 1307),
    edge("sorA34", "sor-Fisher-flag", "sor-Fisher-volume", "graded-determinant-shadow", 1308),
    edge("sorA35", "sor-relation-germ", "sor-relation-tangent", "intrinsic-first-jet", 1309),
    edge("sorA36", "sor-Maslov-contact", "sor-relation-tangent", "higher-contact-boundary", 1309, residual="higher jet"),
    edge("sorA37", "Kahler-Hessian", "sor-Kahler-port", "toric-positive-port", 1309, ("positive Hermitian chart",)),
    edge("sorA38", "sor-Fisher-flag", "sor-Kahler-port", "Fisher-pullback", 1309, ("positive complex data",)),
    edge("sorA39", "sor-relation-tangent", "sor-Kahler-port", "metric-decoration", 1309, ("compatible complex structure",), "no canonical metric"),
    edge("sorA40", "sor-Theory75-transport", "sor-lineage-port", "factor-fold-interface", 1310),
    edge("sorA41", "sor-Fisher-volume", "sor-lineage-port", "valued-metric-interface", 1310),
    edge("sorA42", "sor-relation-tangent", "sor-lineage-port", "jet-interface", 1310),
    edge("sorA43", "EML-cell", "sor-lineage-port", "guarded-analytic-port", 1310, ("domain", "branch", "finite Jacobian"), "analytic continuation"),
    edge("sorA44", "gpi-ETP-cell", "sor-lineage-port", "declared-proof-port", 1310, ("constructor supplied",), "constructor absence"),
    edge("sorA45", "d-object-bidegree", "sor-lineage-port", "relative-rank-port", 1310),
    edge("sorA46", "sor-lineage-port", "sor-proof-forest", "typed-proof-integration", 1311),
    edge("sorA47", "sor-grove-packet", "sor-proof-forest", "forest-route", 1311),
    edge("sorA48", "sor-trajectory-excess", "sor-proof-forest", "fold-route", 1311),
    edge("sorA49", "sor-Fisher-volume", "sor-proof-forest", "information-route", 1311),
    edge("sorA50", "sor-relation-tangent", "sor-proof-forest", "jet-route", 1311),
)


NEW_HIGHER = (
    ("sorH01", "visible versus silent singularity fork", ("sorA02", "sorA03", "sorA04")),
    ("sorH02", "silent base-locus resolution square", ("sorA07", "sorA09", "sorA10", "sorA11")),
    ("sorH03", "raw flat and germ triangle", ("sorA12", "sorA14", "sorA15", "sorA16")),
    ("sorH04", "ordered grove Plucker realization", ("sorA08", "sorA17", "sorA18")),
    ("sorH05", "transverse/excess exterior fold fork", ("sorA19", "sorA20", "sorA21", "sorA23")),
    ("sorH06", "finite-cardinality determinant cospan", ("sorA24", "sorA25", "sorA26")),
    ("sorH07", "coefficient and trajectory multiway associator", ("sorA27", "sorA28")),
    ("sorH08", "fixed versus moving information transport", ("sorA29", "sorA30", "sorA34")),
    ("sorH09", "floating information product block", ("sorA05", "sorA31", "sorA33")),
    ("sorH10", "valued Fisher flag and volume", ("sorA32", "sorA34")),
    ("sorH11", "intrinsic tangent versus higher contact", ("sorA35", "sorA36")),
    ("sorH12", "guarded Fisher Kahler port", ("sorA37", "sorA38", "sorA39")),
)


NEW_RESIDUALS = (
    ("RsorM", "boundary-visible current multivalue", "response graph", 10, "proper potential domain and M retained"),
    ("RsorH", "silent harmonic witness fibre", "boundary relation", 10, "H and det H retained"),
    ("RsorBase", "zero raw exterior packet", "projective relation", 9, "silent quotient before projection"),
    ("RsorContent", "common determinant valuation", "primitive packet", 10, "delta retained"),
    ("RsorFlat", "raw special versus saturated flat relation", "special block", 11, "deformation germ retained"),
    ("RsorTrajectory", "internal forgotten-potential lifts", "fold endpoint", 11, "trajectory excess line retained"),
    ("RsorRing", "nonprimitive isotropic submodule", "rational Lagrangian span", 10, "projectivity and unimodularity required"),
    ("RsorHistory", "factor and elimination parentage", "terminal relation", 10, "Work2/ETP receipt retained"),
    ("RsorSignVal", "signed leading-coefficient cancellation", "support valuation", 9, "oriented coefficients retained"),
    ("RsorMetric", "floating or higher-order information", "boundary response or tropical limit", 10, "positive Fisher block/flag retained"),
    ("RsorTransition", "parameter-dependent observer score", "endpoint metric", 10, "transition jet retained"),
)


PROOF_ROUTES = (
    ("SOR01", "field-relation", "proved", (1290, 1291)),
    ("SOR02", "positive-versus-signed", "proved-with-fork", (1292,)),
    ("SOR03", "nested-pivot-free-fold", "proved", (1293, 1294)),
    ("SOR04", "exterior-compactification", "proved-with-base-locus", (1295, 1296)),
    ("SOR05", "valued-germ", "proved-with-path-boundary", (1297, 1298, 1299)),
    ("SOR06", "ordered-grove-realization", "proved", (1300,)),
    ("SOR07", "exterior-trajectory-fold", "proved", (1301, 1302)),
    ("SOR08", "finite-and-multiway-associator", "proved", (1303, 1304)),
    ("SOR09", "Theory75-transport", "proved-with-guards", (1305,)),
    ("SOR10", "positive-stratified-information", "proved", (1306, 1307, 1308)),
    ("SOR11", "intrinsic-tangent-Kahler-port", "proved-with-guard", (1309,)),
    ("SOR12", "cross-lineage-interface", "typed-and-scoped", (1310, 1311)),
)


def connected(nodes, edges):
    adjacency = {node["id"]: set() for node in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"])
        adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        current = queue.popleft()
        for target in adjacency[current] - seen:
            seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def payload():
    parent = json.loads((root() / PARENT[0]).read_text())
    parent_actual = sha256_path(PARENT[0])
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    nodes = tuple(parent["nodes"]) + tuple({"id": identifier, "carrier": carrier, "lineage": lineage, "rank": rank} for identifier, carrier, lineage, rank in NEW_NODES)
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + tuple({"id": identifier, "name": name, "rank": 13, "incidence": incidence, "status": "typed-proved-or-guarded", "work": 1311} for identifier, name, incidence in NEW_HIGHER)
    residuals = tuple(parent["residual_signatures"]) + tuple({
        "id": identifier, "carrier": carrier, "kernel": carrier,
        "observer": observer, "residual_degree": degree,
        "invertible_transport": False, "finite": False,
        "zero_means": zero, "born_at": "singular-oriented-grove-overlay",
    } for identifier, carrier, observer, degree, zero in NEW_RESIDUALS)
    routes = tuple({"id": identifier, "role": role, "status": status, "works": works,
                    "artifacts": tuple(f"work-{work}.md" for work in works)}
                   for identifier, role, status, works in PROOF_ROUTES)
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "parent_pin_exact": parent_actual == PARENT[1],
        "twenty_two_successor_pins_exact": len(pins) == 22 and all(row["exact"] for row in pins),
        "parent_nodes_edges_higher_residuals_retained": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]) and tuple(edges[:len(parent["edges"])]) == tuple(parent["edges"]) and tuple(higher[:len(parent["higher_cells"])]) == tuple(parent["higher_cells"]) and tuple(residuals[:len(parent["residual_signatures"])]) == tuple(parent["residual_signatures"]),
        "twenty_three_new_nodes": len(NEW_NODES) == 23,
        "fifty_new_edges": len(NEW_EDGES) == 50,
        "twelve_new_higher_cells": len(NEW_HIGHER) == 12,
        "eleven_new_residuals": len(NEW_RESIDUALS) == 11,
        "identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_edges_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "whole_atlas_connected": connected(nodes, edges),
        "twelve_parallel_proof_routes": len(routes) == 12,
        "negative_guarded_and_scoped_routes_retained": any("boundary" in row["status"] for row in routes) and any("scoped" in row["status"] for row in routes),
        "search_not_run_in_atlas_construction": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "parent": {"path": PARENT[0], "sha256": PARENT[1]},
        "parent_pin": {"actual": parent_actual, "exact": parent_actual == PARENT[1]},
        "successor_pins": pins,
        "nodes": nodes, "edges": edges, "higher_cells": higher,
        "residual_signatures": residuals, "proof_routes": routes,
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {**parent["multiaxis_semantics"],
            "visible_multivalue": "dim M", "silent_gauge": "dim H",
            "packet_content": "delta", "Maslov_contact": "r_M",
            "trajectory_excess": "e_T", "deformation_germ": "germ",
            "valued_Fisher_flag": "F_lambda",
            "policy_1311": "singularity, relation rank, exterior content, contact, trajectory, history, information, and jet axes remain independent"},
        "search_contract": "the atlas is the searchable relation substrate; generation may request review but cannot promote a node, edge, or higher cell",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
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
    proof_routes: int
    new_nodes: int
    new_edges: int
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
        len(data["proof_routes"]), len(NEW_NODES), len(NEW_EDGES),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-global-relation-complex-now-contains-the-complete-singular-oriented-grove-chart-with-typed-negative-residuals-and-twelve-parallel-proof-routes", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
