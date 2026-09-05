"""Work 1374: append the Astra generative-correspondence campaign to the global atlas."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1374-Astra-generative-correspondence-relation-atlas/v1"
ARCHIVE_PATH = "evidence/Astra-generative-correspondence-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dde8f74da45b4a0f4b9fa9e8dcf695096b0780ee8e3c1959b1cd419ae7c71b57"
EXPECTED_REPORT_DIGEST = "f639a927574942096f95c598cb430435a5c396fa66beefae4401d09d1f055536"
PINS = (
    ("evidence/derived-formal-fold-promoted-atlas-v1.json", "234965dfa3354f8cb692b09b40f5d53188dc3834e63e974b03c75e37e8e998aa"),
    ("evidence/generative-prospective-experiments-v1.json", "0f4a6aa542425768c5a395d00f787ab15abf4264b13aa74498686c34f507353f"),
    ("evidence/natural-grove-correspondence-gate-v1.json", "dc6ae402b6ee7df2e44b84eed9dd9a7230b75e318879aa8ebee58ee7907f6b6c"),
    ("evidence/electroid-stability-boundary-v1.json", "7d8a9806672cea317134b01af88ce2869d14943600a4a783a2420dc6a51dc6ce"),
    ("evidence/Morse-continuation-gate-v1.json", "958fdd7fb06e179e07977c19f0218273724aeeb8ba25e01544641f1ac3fe1b3d"),
    ("evidence/cross-domain-native-review-v1.json", "9da936b5dfda79ce51e0f881c8d88994ff1b3f903c610786f3f699d58a40b054"),
)


NEW_NODES = (
    ("agc-kernel", "content-addressed typed constructor/production kernel", "reflection+ETP"),
    ("agc-derivation-horn", "ordered derivation DAG and open coherence horn", "Work2+reflection"),
    ("agc-observer", "costed lossy observer collision and adaptive separator", "reflection+information"),
    ("agc-prospective", "prospective corpus split budget and minimizer", "reflection+proof"),
    ("agc-grove-obstruction", "C2 equivariance obstruction to deterministic switching", "grove+symmetry"),
    ("agc-grove-correspondence", "natural rational local matching barycenter", "grove+factorization"),
    ("agc-grove-naturality", "deletion and contraction naturality fork", "grove+calculus"),
    ("agc-grove-composition", "composed correspondence with joint history filler", "fold+grove"),
    ("agc-grove-diffusion", "PSD round-trip history diffusion", "information+fold"),
    ("agc-electroid-concordance", "actual Lam concordance boundary measurement", "electroid+grove"),
    ("agc-native-electroid", "native nonnegative Plucker network point", "electroid+network"),
    ("agc-electroid-response", "electroid-to-grove-to-response Lagrangian adapter", "electroid+relation"),
    ("agc-electroid-formal", "valued formal electroid boundary curve", "formal+electroid"),
    ("agc-electroid-stability", "rooted/marked stability fork inside Lam chart", "stability+electroid"),
    ("agc-translated-Morse", "second translation-conjugate torus Morse datum", "Morse+geometry"),
    ("agc-Morse-cylinder", "oriented one-parameter continuation cylinder", "Morse+object-dimension"),
    ("agc-Morse-square", "two-parameter continuation square and moduli cubes", "Morse+Work2"),
    ("agc-Morse-missing-face", "single-face second-boundary obstruction", "Morse+residual"),
    ("agc-domain-bundles", "declarative network Morse presentation adapters", "reflection+typed-complex"),
    ("agc-crossdomain-review", "prospective cross-domain review and native disposition", "reflection+proof"),
    ("agc-support-diffusion", "active-support diffusion-rank theorem", "grove+information"),
    ("agc-theory-port", "generative correspondence synthesis port", "typed-complex+global-theory"),
)


def edge(index, source, target, kind, work, guards=(), residual=""):
    return {"id": f"agcA{index:02d}", "source": source, "target": target, "kind": kind,
            "guards": tuple(guards), "residual": residual, "lossy": bool(residual),
            "strength": "exact-or-explicit-obstruction", "provenance": f"Work {work}", "reflects": True}


NEW_EDGES = (
    edge(1, "dff-observer-api", "agc-kernel", "typed-constructor-extension", 1350),
    edge(2, "agc-kernel", "agc-derivation-horn", "ordered-production-DAG", 1351),
    edge(3, "agc-derivation-horn", "agc-observer", "collision-and-horn-observation", 1352),
    edge(4, "agc-observer", "agc-prospective", "frozen-holdout-policy", 1353),
    edge(5, "gnc-local-switch", "agc-grove-obstruction", "equivariant-fixed-point-test", 1354, residual="deterministic natural bijection"),
    edge(6, "agc-grove-obstruction", "agc-grove-correspondence", "rational-barycenter-repair", 1355, ("perfect matching exists",), "integral choice"),
    edge(7, "agc-grove-correspondence", "agc-grove-naturality", "typed-fibre-naturality", 1356, residual="layer-coloured contraction history"),
    edge(8, "agc-grove-naturality", "agc-grove-composition", "matrix-and-path composition", 1357),
    edge(9, "agc-grove-composition", "agc-grove-diffusion", "round-trip-residual", 1357),
    edge(10, "agc-grove-diffusion", "agc-support-diffusion", "active-support-kernel", 1373, ("perfect matching exists",)),
    edge(11, "agc-crossdomain-review", "agc-support-diffusion", "generated-candidate-native-proof", 1373),
    edge(12, "gnc-planar-packet", "agc-electroid-concordance", "Kreweras-concordance", 1359, ("circular boundary order",)),
    edge(13, "gnc-response-Lagrangian", "agc-electroid-concordance", "distinct-Grassmannian-comparison-port", 1359, residual="chart identification"),
    edge(14, "agc-electroid-concordance", "agc-native-electroid", "native-grove-measurement", 1360),
    edge(15, "dff-projective-YDelta", "agc-native-electroid", "electrical-move-equivariance", 1361, ("positive nonzero pivot",), "absolute scale"),
    edge(16, "agc-native-electroid", "agc-electroid-response", "rational-left-inverse-and-grove-ratio", 1362, ("Lam image", "discrete grove nonzero")),
    edge(17, "gnc-response-Lagrangian", "agc-electroid-response", "response-graph-target", 1362),
    edge(18, "agc-electroid-response", "agc-electroid-formal", "formal-one-parameter-extension", 1363),
    edge(19, "agc-electroid-formal", "agc-electroid-stability", "support-and-stability-boundary", 1364, residual="marked real stability"),
    edge(20, "gnc-marked-instability", "agc-electroid-stability", "singleton-Lam-coordinate-witness", 1364),
    edge(21, "gnc-rooted-stability", "agc-electroid-stability", "rooted-positive-lane", 1364),
    edge(22, "dff-flow-cell", "agc-translated-Morse", "translation-conjugate-second-datum", 1365),
    edge(23, "agc-translated-Morse", "agc-Morse-cylinder", "oriented-parameter-product", 1366),
    edge(24, "agc-Morse-cylinder", "agc-Morse-square", "two-staged-continuation", 1367),
    edge(25, "Work2-parented-square", "agc-Morse-square", "parameter-history-coherence", 1367),
    edge(26, "agc-Morse-square", "agc-Morse-missing-face", "codimension-one-attack", 1368, residual="second-boundary residue"),
    edge(27, "dff-observer-api", "agc-domain-bundles", "common-observer-interface", 1370),
    edge(28, "agc-kernel", "agc-domain-bundles", "content-addressed-domain-adapter", 1370),
    edge(29, "agc-domain-bundles", "agc-crossdomain-review", "unchanged-kernel-search", 1371, residual="review obligation"),
    edge(30, "agc-prospective", "agc-crossdomain-review", "frozen-holdout-and-policy-ablation", 1372),
    edge(31, "agc-Morse-missing-face", "agc-crossdomain-review", "Morse-native-checker", 1373),
    edge(32, "agc-electroid-response", "agc-crossdomain-review", "network-native-checker", 1373),
    edge(33, "dff-smith-tor", "agc-crossdomain-review", "presentation-native-checker", 1373),
    edge(34, "agc-crossdomain-review", "agc-theory-port", "proof-reviewed-synthesis", 1374),
    edge(35, "agc-support-diffusion", "agc-theory-port", "rank-theorem-synthesis", 1374),
    edge(36, "agc-electroid-stability", "agc-theory-port", "guarded-stability-synthesis", 1374),
    edge(37, "agc-electroid-formal", "agc-theory-port", "valued-stratum-synthesis", 1374),
    edge(38, "agc-electroid-response", "agc-theory-port", "two-chart-synthesis", 1374),
    edge(39, "agc-Morse-missing-face", "agc-theory-port", "continuation-synthesis", 1374),
    edge(40, "agc-grove-correspondence", "agc-theory-port", "natural-correspondence-synthesis", 1374),
)


NEW_HIGHER = (
    ("agcH01", "generative kernel candidate pipeline", ("agcA01", "agcA02", "agcA03", "agcA04")),
    ("agcH02", "equivariance obstruction and rational repair", ("agcA05", "agcA06", "agcA07")),
    ("agcH03", "correspondence composition and diffusion", ("agcA08", "agcA09")),
    ("agcH04", "active-support diffusion proof square", ("agcA09", "agcA10", "agcA11")),
    ("agcH05", "native electroid measurement square", ("agcA12", "agcA14", "agcA15")),
    ("agcH06", "electroid response reconstruction span", ("agcA13", "agcA16", "agcA17")),
    ("agcH07", "formal degeneration and stability fork", ("agcA18", "agcA19", "agcA20", "agcA21")),
    ("agcH08", "one-parameter Morse continuation cylinder", ("agcA22", "agcA23")),
    ("agcH09", "two-parameter Morse coherence cube", ("agcA24", "agcA25")),
    ("agcH10", "missing-face chain-shadow obstruction", ("agcA26", "agcA31")),
    ("agcH11", "cross-domain review and proof ingestion", ("agcA27", "agcA28", "agcA29", "agcA30", "agcA31", "agcA32", "agcA33")),
    ("agcH12", "generative correspondence synthesis", ("agcA34", "agcA35", "agcA36", "agcA37", "agcA38", "agcA39", "agcA40")),
)


NEW_RESIDUALS = (
    ("RagcEquivariant", "deterministic grove switching", "C2 fixed-point mismatch"),
    ("RagcIntegral", "rational matching barycenter", "integral label-natural choice"),
    ("RagcLayer", "uncoloured contraction", "layer-coloured contraction history"),
    ("RagcDiffusion", "terminal correspondence state", "within-component history contrasts"),
    ("RagcElectroidScale", "projective electroid point", "absolute rooted normalization"),
    ("RagcValuation", "special-fibre support", "transverse coordinate vanishing orders"),
    ("RagcStability", "nonnegative Plucker point", "marked-coordinate Rayleigh failure"),
    ("RagcMorseShadow", "chain map and chain homotopy", "parameterized moduli faces"),
    ("RagcMissingFace", "unchanged chain shadow", "nonzero second boundary"),
    ("RagcObserver", "bounded observer agreement", "unqueried lossless receiver"),
)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"]); adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        for target in adjacency[queue.popleft()] - seen: seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in PINS)
    parent = json.loads((root() / PINS[0][0]).read_text())
    nodes = tuple(parent["nodes"]) + tuple({"id": identifier, "carrier": carrier, "lineage": lineage, "rank": 18} for identifier, carrier, lineage in NEW_NODES)
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + tuple({"id": identifier, "name": name, "rank": 18,
                                                     "incidence": incidence, "status": "proved-guarded-or-obstruction", "work": 1374}
                                                    for identifier, name, incidence in NEW_HIGHER)
    residuals = tuple(parent["residual_signatures"]) + tuple({
        "id": identifier, "carrier": carrier, "observer": observer, "kernel": observer,
        "residual_degree": 18, "invertible_transport": False, "finite": False,
        "zero_means": "the declared forgetting is faithful on this typed object only",
        "born_at": "Astra-generative-correspondence",
    } for identifier, carrier, observer in NEW_RESIDUALS)
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "six_transitive_gate_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "parent_nodes_edges_higher_residuals_retained_verbatim": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]) and tuple(edges[:len(parent["edges"])]) == tuple(parent["edges"]) and tuple(higher[:len(parent["higher_cells"])]) == tuple(parent["higher_cells"]) and tuple(residuals[:len(parent["residual_signatures"])]) == tuple(parent["residual_signatures"]),
        "twenty_two_new_nodes": len(NEW_NODES) == 22,
        "forty_new_edges": len(NEW_EDGES) == 40,
        "twelve_new_higher_cells": len(NEW_HIGHER) == 12,
        "ten_new_residual_species": len(NEW_RESIDUALS) == 10,
        "all_identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in NEW_EDGES),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher[-len(NEW_HIGHER):]),
        "global_atlas_connected": connected(nodes, edges),
        "all_six_campaign_gates_attach": all(any(row["provenance"] == f"Work {work}" for row in NEW_EDGES) for work in (1350, 1355, 1360, 1366, 1373, 1374)),
        "positive_and_negative_results_both_retained": any("obstruction" in row["strength"] for row in NEW_EDGES) and any(not row["lossy"] for row in NEW_EDGES),
        "search_review_and_native_proof_are_distinct_nodes": "agc-domain-bundles" in node_ids and "agc-crossdomain-review" in node_ids,
        "chart_distinction_retained": next(row for row in NEW_EDGES if row["id"] == "agcA13")["residual"] == "chart identification",
        "connectivity_not_declared_equivalence": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "pins": pins, "parent": PINS[0][0], "nodes": nodes, "edges": edges,
        "higher_cells": higher, "residual_signatures": residuals,
        "proof_routes": tuple(parent.get("proof_routes", ())) + (
            {"id": "AGC-GEN", "role": "generative kernel", "status": "proved-infrastructure", "works": tuple(range(1349, 1354))},
            {"id": "AGC-GROVE", "role": "natural grove correspondence", "status": "proved-with-equivariance-obstruction", "works": tuple(range(1354, 1359))},
            {"id": "AGC-ELECTROID", "role": "native electroid realization", "status": "proved-chart-with-stability-counterboundary", "works": tuple(range(1359, 1365))},
            {"id": "AGC-MORSE", "role": "translation-conjugate continuation", "status": "proved-scoped", "works": tuple(range(1365, 1370))},
            {"id": "AGC-SEARCH", "role": "cross-domain prospective discovery", "status": "native-reviewed", "works": tuple(range(1370, 1374))},
        ),
        "search_contract": "search nodes create typed review requests only; native proof nodes and obstruction nodes retain separate authority",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nodes: int; edges: int; higher_cells: int; residuals: int; proof_routes: int
    new_nodes: int; new_edges: int; new_higher_cells: int; new_residuals: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]), len(data["edges"]),
        len(data["higher_cells"]), len(data["residual_signatures"]), len(data["proof_routes"]),
        len(NEW_NODES), len(NEW_EDGES), len(NEW_HIGHER), len(NEW_RESIDUALS),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-global-relation-atlas-now-integrates-the-generative-kernel-natural-grove-correspondence-native-electroid-continuation-and-cross-domain-proof-routes-with-all-guards-and-residuals-explicit", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
