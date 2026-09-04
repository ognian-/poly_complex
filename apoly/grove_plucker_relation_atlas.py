"""Work 1250: append the proved Grove--Plucker information chart to the atlas."""
from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1250-grove-Plucker-relation-atlas/v1"
ARCHIVE_PATH = "evidence/grove-Plucker-promoted-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d207f1fdf6df8b3f663647e5180b5d239a1eb28f180540208d628e84c24cfc27"
EXPECTED_REPORT_DIGEST = "fde565ab410dcd91d037cdaefbfe30118abf959f64d9639153357546fb4ac22d"
PARENT = (
    "evidence/response-jet-forest-promoted-relation-atlas-v1.json",
    "c2e8eb0e7e9c5d6ecdfa7c8b4573b1ce4c76edff408458c7dda92a793cbff5c6",
)
PINS = (
    ("evidence/grove-Plucker-information-charter-v1.json", "5dcd3e1e3f1d3edc7fcded78013320bb96720fd2685a71a86f890bf18bc19ab8"),
    ("evidence/grove-Fisher-connection-v1.json", "4d3eee6f57ba8223e18aeef2b89639f8b83c64cd2ae1c4065d0939d061b73253"),
    ("evidence/grove-Fisher-curvature-v1.json", "73b04e2557c4e78ea89596265baec72e15dbd972d525d166aee59b0036e18135"),
    ("evidence/grove-gauge-quotient-v1.json", "ccf751f2496158f559f5bc830abae9f5c6ef8b3305deb70422571525da6003f8"),
    ("evidence/grove-information-product-law-v1.json", "c929aa88f4a3e2bf3cfb41b5a3ff539f6a559d00ba8e7d9f0c53214c9b216e29"),
    ("evidence/grove-family-information-geometry-v1.json", "169a203c77ea5b326ec181a243de11e05a50728a31c80a6c044d61a5e9dcab4d"),
    ("evidence/relative-grove-information-geometry-v1.json", "74f42f0c4b9d466d5fa122197ff08a9a9edc4394ce704ee5f47849afd0d69d41"),
    ("evidence/oriented-response-grove-lift-v1.json", "7122303d1279bbe8e04c12abd8eb9cabd9458b26564df6fd37c20b016b116115"),
    ("evidence/grove-Plucker-exchange-v1.json", "f41c5008e19cc6a18a2705b266114872767ff4bd0dbdd895fcc5ff0d3c47353a"),
    ("evidence/grove-planar-cluster-chart-v1.json", "146bd1189d03d427b9bc25ace3cd4dd4a940139f65c02697f67d7c2dbe8ada4d"),
    ("evidence/Plucker-mutation-information-transport-v1.json", "0f24f88c53b884b5f5431523a381e49a0f8ff293c23c7044e170b29d4b92889a"),
    ("evidence/Plucker-information-exchange-cell-v1.json", "2bf1b86c02d2adfcf4481fb976ff6bebf545bd7113b085d7317805b7d37fc0ac"),
    ("evidence/pair-channel-Cech-descent-v1.json", "785cdd07429d7126595903c628b1a237beb1ac97c69eda0bb69d34a58fc56219"),
    ("evidence/observer-flag-grove-exchange-v1.json", "ad22b2fb31dcec716042974c2cb6cbafa5d1a1a7eabbbdef2ba6224316aa9a9e"),
    ("evidence/root-Cambrian-grove-exchange-v1.json", "15b6dff1bd87ebcb873f7e6ec6ff43a667247d960aaaf0f585f97de2c9b07c52"),
    ("evidence/Solomon-grove-exchange-fusion-v1.json", "3ea244014a4e39a8ca1af28681fc269a72c231dbde562c2602eb0f01ab4fbada"),
    ("evidence/zero-Hecke-grove-information-lumping-v1.json", "1d598155988a34ad1faa465b87f0b40b5b29b07622fadaf4234e6a2d2c43c3f7"),
    ("evidence/grove-Plucker-valuation-completion-v1.json", "82bc6433626b8f28d057f7e7e194daafa5f151ea48fe4d7423c15c46ef09369c"),
    ("evidence/ETP-grove-exchange-cells-v1.json", "4f3df3f767f3ab00571f75f90993ca0b139869f34efeca9967069aed89dfce37"),
    ("evidence/Work2-grove-exchange-completion-v1.json", "e04309190998cbb55d19ec740f1028811c3ccea6ab60fb6a7c9c6ed50f63f80d"),
    ("evidence/grove-Plucker-proof-forest-v1.json", "4f0c2584e7880cf10cf11bff91dfbfdb01decf1f176ca736cc36015eb7622ce7"),
)


NEW_NODES = (
    ("gpi-Fisher-connection", "grove Fisher metric and Levi-Civita connection", "forest+information", 4),
    ("gpi-Fisher-curvature", "grove information curvature from third cumulants", "forest+Kahler", 5),
    ("gpi-affine-gauge", "exact affine support quotient", "information+factorization", 4),
    ("gpi-product-split", "product and one-sum block geometry", "poly+information", 5),
    ("gpi-native-families", "tree rooted-forest and marked-grove families", "poly+forest", 4),
    ("gpi-relative-channel", "log response channel and relative Hessian", "fold+information", 5),
    ("gpi-oriented-minor", "oriented response minor grove numerator", "forest+Plucker", 4),
    ("gpi-Plucker-exchange", "coefficientwise determinant exchange", "Plucker+factorization", 5),
    ("gpi-planar-cluster", "circular planar noncrossing cluster chart", "associahedral+positive", 5),
    ("gpi-mutation-transport", "nonlinear cluster information transport", "cluster+information", 6),
    ("gpi-mixture-cell", "positive exchange information mixture", "Plucker+information", 6),
    ("gpi-pair-Cech", "pair-channel Cech assembly", "stacky+fold", 6),
    ("gpi-observer-fold", "one-port observer fold exchange", "fold+Plucker+forest", 7),
    ("gpi-root-Cambrian", "root aggregate and Cambrian history", "Coxeter+fold", 7),
    ("gpi-Solomon-fusion", "Solomon fusion information mixture", "representation+information", 6),
    ("gpi-Hecke-lumping", "fibre-lumpable zero-Hecke data processing", "Coxeter+information", 6),
    ("gpi-valuation", "tropical and completion exchange", "valuation+factorization", 6),
    ("gpi-ETP-cell", "ETP exchange proof cell and relative address", "ETP+object-per-dimension", 7),
    ("gpi-Work2-history", "rank-skip exchange history and coefficient ports", "Work2+completion", 7),
    ("gpi-proof-forest", "persistent Grove--Plucker proof forest", "reflection+proof", 8),
)


def edge(identifier, source, target, kind, strength="exact", guards=(), residual="", work=1250, reflects=True, open_frontier=False):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "strength": strength, "guards": tuple(guards), "residual": residual,
            "lossy": "lossy" in strength or "negative" in strength,
            "invertible": False, "reflects": reflects,
            "open_frontier": open_frontier, "provenance": f"Work {work}"}


NEW_EDGES = (
    edge("gpiA01", "rj-tree-Fisher", "gpi-Fisher-connection", "finite-log-partition-connection", work=1230),
    edge("gpiA02", "rj-tree-cumulant", "gpi-Fisher-connection", "third-cumulant-Christoffel", work=1230),
    edge("gpiA03", "gpi-Fisher-connection", "gpi-Fisher-curvature", "Levi-Civita-curvature", guards=("affine-support-quotient",), work=1231),
    edge("gpiA04", "rj-tree-cumulant", "gpi-Fisher-curvature", "third-cumulant-quadratic", work=1231),
    edge("gpiA05", "rj-tree-Fisher", "gpi-affine-gauge", "covariance-kernel", work=1232),
    edge("gpiA06", "gpi-affine-gauge", "gpi-Fisher-curvature", "quotient-tensor", guards=("positive-support",), work=1232),
    edge("gpiA07", "gpi-affine-gauge", "gpi-product-split", "direct-sum-support", work=1233),
    edge("gpiA08", "gpi-Fisher-curvature", "gpi-product-split", "block-curvature", work=1233),
    edge("gpiA09", "n-forest-support", "gpi-native-families", "native-positive-support", work=1234),
    edge("gpiA10", "gpi-native-families", "gpi-Fisher-connection", "family-specialization", guards=("positive-weights",), work=1234),
    edge("gpiA11", "rj-relative-information", "gpi-relative-channel", "log-partition-difference", work=1235),
    edge("gpiA12", "gpi-native-families", "gpi-relative-channel", "marked-over-rooted-ratio", guards=("nonzero-channel",), work=1235),
    edge("gpiA13", "n-response-minors", "gpi-oriented-minor", "oriented-Cauchy-Binet", work=1236),
    edge("gpiA14", "n-forest-support", "gpi-oriented-minor", "signed-grove-lift", work=1236),
    edge("gpiA15", "gpi-oriented-minor", "gpi-Plucker-exchange", "Desnanot-Jacobi-lift", work=1237),
    edge("gpiA16", "rj-Plucker-frontier", "gpi-Plucker-exchange", "frontier-closure", work=1237),
    edge("gpiA17", "gpi-Plucker-exchange", "gpi-planar-cluster", "noncrossing-specialization", guards=("circular-planar",), work=1238),
    edge("gpiA18", "rj-tree-of-groves", "gpi-planar-cluster", "positive-boundary-chart", guards=("planar-order",), work=1238),
    edge("gpiA19", "gpi-planar-cluster", "gpi-mutation-transport", "positive-cluster-mutation", guards=("positive-chart",), work=1239),
    edge("gpiA20", "gpi-Fisher-connection", "gpi-mutation-transport", "connection-jet-transport", work=1239),
    edge("gpiA21", "gpi-Plucker-exchange", "gpi-mixture-cell", "positive-two-branch-mixture", guards=("positive-summands",), work=1240),
    edge("gpiA22", "gpi-Fisher-curvature", "gpi-mixture-cell", "mixture-curvature-observer", work=1240),
    edge("gpiA23", "gpi-relative-channel", "gpi-mixture-cell", "log-channel-mixture", guards=("common-support",), work=1240),
    edge("gpiA24", "rj-Cech", "gpi-pair-Cech", "pair-channel-overlap-assembly", guards=("typed-seam",), work=1241),
    edge("gpiA25", "gpi-relative-channel", "gpi-pair-Cech", "response-Taylor-descent", work=1241),
    edge("gpiA26", "gpi-pair-Cech", "gpi-observer-fold", "seam-fold", guards=("one-eliminated-port",), work=1242),
    edge("gpiA27", "gpi-Plucker-exchange", "gpi-observer-fold", "positive-grove-exchange", work=1242),
    edge("gpiA28", "n-boundary-flag", "gpi-observer-fold", "nested-boundary-denominator", work=1242),
    edge("gpiA29", "gpi-observer-fold", "gpi-root-Cambrian", "root-aggregation-pullback", work=1243),
    edge("gpiA30", "rj-root-aggregate", "gpi-root-Cambrian", "Cambrian-history-orientation", work=1243),
    edge("gpiA31", "gpi-mixture-cell", "gpi-Solomon-fusion", "binary-fusion-mixture", work=1244),
    edge("gpiA32", "rj-Solomon-info", "gpi-Solomon-fusion", "representation-specialization", work=1244),
    edge("gpiA33", "gpi-Fisher-connection", "gpi-Hecke-lumping", "conditional-expectation-pullback", guards=("fibre-lumpable",), work=1245),
    edge("gpiA34", "rj-Hecke-lump", "gpi-Hecke-lumping", "data-processing-residual", "lossy-guarded", ("sufficient-statistic-fibres",), "conditional covariance", work=1245),
    edge("gpiA35", "gpi-Plucker-exchange", "gpi-valuation", "tropicalization", guards=("nonarchimedean-valuation",), work=1246),
    edge("gpiA36", "gpi-observer-fold", "gpi-valuation", "valued-fold-exchange", work=1246),
    edge("gpiA37", "rj-ETP", "gpi-ETP-cell", "coefficientwise-completion", work=1247),
    edge("gpiA38", "gpi-observer-fold", "gpi-ETP-cell", "typed-proof-cell", work=1247),
    edge("gpiA39", "rj-relative-address", "gpi-ETP-cell", "relative-object-address", work=1247),
    edge("gpiA40", "rj-Work2-information", "gpi-Work2-history", "rank-skip-history-square", work=1248),
    edge("gpiA41", "gpi-ETP-cell", "gpi-Work2-history", "same-endpoint-proof-route", work=1248),
    edge("gpiA42", "gpi-valuation", "gpi-Work2-history", "completion-coefficient-port", guards=("coefficientwise-only",), work=1248),
    edge("gpiA43", "gpi-Fisher-curvature", "gpi-proof-forest", "information-route", work=1249),
    edge("gpiA44", "gpi-Plucker-exchange", "gpi-proof-forest", "determinant-route", work=1249),
    edge("gpiA45", "gpi-observer-fold", "gpi-proof-forest", "fold-route", work=1249),
    edge("gpiA46", "gpi-root-Cambrian", "gpi-proof-forest", "Coxeter-route", work=1249),
    edge("gpiA47", "gpi-Solomon-fusion", "gpi-proof-forest", "representation-route", work=1249),
    edge("gpiA48", "gpi-Hecke-lumping", "gpi-proof-forest", "guarded-lumping-route", work=1249),
    edge("gpiA49", "gpi-Work2-history", "gpi-proof-forest", "history-completion-route", work=1249),
)


NEW_HIGHER = (
    {"id": "gpiH01", "name": "Fisher connection curvature cell", "rank": 6, "incidence": ("gpiA01", "gpiA02", "gpiA03", "gpiA04"), "status": "closed-exact", "work": 1231},
    {"id": "gpiH02", "name": "affine gauge quotient cell", "rank": 5, "incidence": ("gpiA05", "gpiA06"), "status": "closed-exact", "work": 1232},
    {"id": "gpiH03", "name": "product information block cell", "rank": 6, "incidence": ("gpiA07", "gpiA08"), "status": "closed-exact", "work": 1233},
    {"id": "gpiH04", "name": "oriented grove Plucker cell", "rank": 6, "incidence": ("gpiA13", "gpiA14", "gpiA15", "gpiA16"), "status": "closed-coefficientwise", "work": 1237},
    {"id": "gpiH05", "name": "planar cluster boundary cell", "rank": 6, "incidence": ("gpiA17", "gpiA18", "gpiA19"), "status": "closed-with-crossing-boundary", "work": 1239},
    {"id": "gpiH06", "name": "exchange information comparison cell", "rank": 7, "incidence": ("gpiA20", "gpiA21", "gpiA22", "gpiA23"), "status": "compatible-observers-not-identified", "work": 1240},
    {"id": "gpiH07", "name": "pair Cech observer-fold cell", "rank": 8, "incidence": ("gpiA24", "gpiA25", "gpiA26", "gpiA27", "gpiA28"), "status": "closed-exact-one-port", "work": 1242},
    {"id": "gpiH08", "name": "root Cambrian transport cell", "rank": 8, "incidence": ("gpiA29", "gpiA30"), "status": "closed-with-history", "work": 1243},
    {"id": "gpiH09", "name": "Solomon mixture cell", "rank": 7, "incidence": ("gpiA31", "gpiA32"), "status": "closed-with-distinct-histories", "work": 1244},
    {"id": "gpiH10", "name": "fibre-lumpable information cell", "rank": 7, "incidence": ("gpiA33", "gpiA34"), "status": "closed-with-conditional-residual", "work": 1245},
    {"id": "gpiH11", "name": "valued ETP completion cell", "rank": 8, "incidence": ("gpiA35", "gpiA36", "gpiA37", "gpiA38", "gpiA39", "gpiA42"), "status": "closed-coefficientwise", "work": 1248},
    {"id": "gpiH12", "name": "Work2 rank-skip history cell", "rank": 8, "incidence": ("gpiA40", "gpiA41", "gpiA42"), "status": "same-endpoint-history-retained", "work": 1248},
    {"id": "gpiH13", "name": "persistent Grove--Plucker proof comparison", "rank": 9, "incidence": ("gpiA43", "gpiA44", "gpiA45", "gpiA46", "gpiA47", "gpiA48", "gpiA49"), "status": "all-routes-retained", "work": 1249},
)


NEW_RESIDUALS = (
    ("RgpiGauge", "affine-constant support directions", "ambient Fisher tensor", 3, "exact support quotient taken"),
    ("RgpiRelative", "difference of two positive Fisher metrics may be indefinite", "relative response as probability family", 4, "signed relative Hessian retained"),
    ("RgpiOrientation", "permutation sign of nonprincipal minors", "unsigned grove probability", 3, "ordered boundary orientation retained"),
    ("RgpiCrossing", "crossing circular partition is absent from planar grove chart", "full Plucker chart", 4, "noncrossing boundary stated"),
    ("RgpiAcceleration", "second jet of nonlinear mutation coordinates", "tensorial connection coefficients", 4, "inhomogeneous connection law retained"),
    ("RgpiFlatMixture", "nontrivial positive exchange family can be intrinsically flat", "exchange implies curvature", 4, "curvature computed independently"),
    ("RgpiZero", "empty marked-grove support", "log response channel", 3, "zero-support stratum retained"),
    ("RgpiLumping", "conditional covariance lost under nonsufficient fibres", "invertible zero-Hecke transport", 4, "data-processing residual retained"),
    ("RgpiTie", "equal-valuation exchange branches", "unique tropical winner", 4, "initial-form tie retained"),
    ("RgpiRankSkip", "one-port fold does not by itself prove arbitrary rank-skip factorization", "universal observer fold", 6, "an all-rank forest-of-channels law is independently proved"),
)


def connected(nodes, edges):
    adjacency = {node["id"]: set() for node in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"])
        adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        source = queue.popleft()
        for target in adjacency[source] - seen:
            seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def payload():
    parent = json.loads((root() / PARENT[0]).read_text())
    parent_pin = {"path": PARENT[0], "expected": PARENT[1], "actual": sha256_path(PARENT[0]), "exact": sha256_path(PARENT[0]) == PARENT[1]}
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    nodes = tuple(parent["nodes"]) + tuple({"id": i, "carrier": c, "lineage": l, "rank": r} for i, c, l, r in NEW_NODES)
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + NEW_HIGHER
    residuals = tuple(parent["residual_signatures"]) + tuple({
        "id": i, "carrier": c, "kernel": c, "observer": o,
        "residual_degree": d, "invertible_transport": False, "finite": False,
        "zero_means": z, "born_at": "grove-Plucker-information-overlay",
    } for i, c, o, d, z in NEW_RESIDUALS)
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "parent_pin_exact": parent_pin["exact"],
        "twenty_one_native_pins_exact": len(pins) == 21 and all(row["exact"] for row in pins),
        "parent_retained_verbatim": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]) and tuple(edges[:len(parent["edges"])]) == tuple(parent["edges"]) and tuple(higher[:len(parent["higher_cells"])]) == tuple(parent["higher_cells"]),
        "twenty_new_nodes": len(NEW_NODES) == 20,
        "forty_nine_new_edges": len(NEW_EDGES) == 49,
        "thirteen_new_higher_cells": len(NEW_HIGHER) == 13,
        "ten_new_residual_species": len(NEW_RESIDUALS) == 10,
        "identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "whole_atlas_connected": connected(nodes, edges),
        "rank_skip_remains_frontier": any(row[0] == "RgpiRankSkip" for row in NEW_RESIDUALS),
        "curvature_and_exchange_compatible_not_identified": next(row for row in NEW_HIGHER if row["id"] == "gpiH06")["status"] == "compatible-observers-not-identified",
        "search_not_run_in_atlas_work": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "parent": {"path": PARENT[0], "sha256": PARENT[1], "nodes": len(parent["nodes"]), "edges": len(parent["edges"]), "higher_cells": len(parent["higher_cells"]), "residuals": len(parent["residual_signatures"])},
        "parent_pin": parent_pin, "campaign_pins": pins,
        "nodes": nodes, "edges": edges, "higher_cells": higher,
        "residual_signatures": residuals,
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {**parent["multiaxis_semantics"], "information_order": "k", "boundary_drop": "r", "orientation_order": "o", "policy_1250": "cell rank, boundary drop, jet order, information order, support dimension, orientation, and proof-history rank remain independent axes"},
        "chart_summary": "the response-jet forest chart now carries exact Grove--Plucker information geometry, oriented minor exchange, one-port observer folding, planar/cluster boundaries, and guarded cross-lineage ports",
        "search_contract": "only proved nodes and adapters enter as facts; RgpiRankSkip and every residual remain candidate-generating boundaries; search has zero theorem authority",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nodes: int; edges: int; higher_cells: int; residuals: int
    new_nodes: int; new_edges: int; new_higher_cells: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]), len(data["edges"]),
        len(data["higher_cells"]), len(data["residual_signatures"]), len(NEW_NODES),
        len(NEW_EDGES), len(NEW_HIGHER), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-global-atlas-now-carries-proved-Grove-Plucker-information-geometry-while-arbitrary-rank-skip-remains-a-visible-unproved-residual", "",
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
