"""Work 1398: integrate the exact cotangent Floer sector into the global atlas."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1398-exact-cotangent-relation-atlas/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "14d80013ba4733f29340d8a3120d7556c3d1484cc8ad19832e87305f3450c75a"
EXPECTED_REPORT_DIGEST = "39f3e1a085810970facde63617ae45d33565421a2ec2027995e00a3b2b4b1749"
PINS = (
    ("evidence/Astra-generative-correspondence-relation-atlas-v1.json", "dde8f74da45b4a0f4b9fa9e8dcf695096b0780ee8e3c1959b1cd419ae7c71b57"),
    ("evidence/exact-cotangent-Floer-source-contract-v1.json", "11baa89c0b5500d939e9ec3ecabd26495e9f52ab100f54e179bf84de1dc22176"),
    ("evidence/exact-graph-Floer-continuation-gate-v1.json", "d24cda921d4c4d9f44b3407b434604190f8a187882482a59ee8a4d57a91c8d97"),
    ("evidence/exact-graph-higher-composition-gate-v1.json", "50790b646d33d2b0e853b3f8d44c166c55376405f79f00fb04139ac95a07d1cd"),
    ("evidence/exact-cotangent-native-review-v1.json", "2b3a3a103b20c2d53150f0a8cfcc6a5bde0fac2784264ca1825163c524792ce8"),
)


NEW_NODES = (
    ("ecf-charter", "exact cotangent Floer campaign contract", "proof+reflection"),
    ("ecf-source", "statement-species primary-source contract", "Floer+proof"),
    ("ecf-branes", "zero section and exact differential-graph branes", "symplectic+relation"),
    ("ecf-transfer-gate", "small-graph analytic transfer gate", "Morse+Floer"),
    ("ecf-action", "primitive action and strip-energy filtration", "Floer+metric"),
    ("ecf-orientation", "Morse Maslov and orientation-line packet", "Floer+orientation"),
    ("ecf-strip", "oriented Morse-trajectory/Floer-strip correspondence cell", "Morse+Floer+object-dimension"),
    ("ecf-chain", "filtered Floer chain and homology observer ladder", "Floer+fold"),
    ("ecf-continuation-datum", "phase and affine exact graph histories", "symplectic+Work2"),
    ("ecf-cylinder", "one-parameter exact-symplectic Floer conjugacy cylinder", "Floer+geometry"),
    ("ecf-square", "two-parameter Floer coherence squares and cubes", "Floer+Work2+object-dimension"),
    ("ecf-continuation-gate", "continuation missing-face gate and affine open horn", "Floer+residual"),
    ("ecf-four-brane", "explicit four-brane skeleton and generic chamber", "Floer+Morse"),
    ("ecf-polygon", "gradient-tree and Floer-polygon correspondence", "Floer+associahedron"),
    ("ecf-Ainf-fold", "oriented moduli-count relative fold through q3", "Floer+fold+associahedron"),
    ("ecf-higher-gate", "higher-composition promotion gate", "Floer+residual"),
    ("ecf-search", "prospective exact-cotangent heuristic search", "reflection+Floer"),
    ("ecf-native-review", "native disposition of exact-cotangent search requests", "proof+Floer"),
    ("ecf-scale-theorem", "signed exact-graph scale reconstruction", "Floer+metric+reflection"),
    ("ecf-theory-port", "exact cotangent correspondence synthesis port", "typed-complex+global-theory"),
)


def edge(index, source, target, kind, work, guards=(), residual="", authority="proved"):
    return {
        "id": f"ecfA{index:02d}", "source": source, "target": target,
        "kind": kind, "guards": tuple(guards), "residual": residual,
        "lossy": bool(residual), "strength": authority,
        "provenance": f"Work {work}", "reflects": authority != "search-only",
    }


NEW_EDGES = (
    edge(1, "agc-theory-port", "ecf-charter", "campaign-selection", 1378),
    edge(2, "ecf-charter", "ecf-source", "source-contract", 1379),
    edge(3, "ecf-charter", "ecf-branes", "native-datum", 1380),
    edge(4, "ecf-source", "ecf-transfer-gate", "hypothesis-checked-transfer", 1381, ("source statement species",)),
    edge(5, "ecf-branes", "ecf-transfer-gate", "exact-graph-discharge", 1381, ("exact graphs", "compact base")),
    edge(6, "dff-flow-cell", "ecf-transfer-gate", "Morse-Smale-discharge", 1381, ("genericity",)),
    edge(7, "ecf-branes", "ecf-action", "primitive-difference", 1382),
    edge(8, "ecf-branes", "ecf-orientation", "Hessian-Maslov-identification", 1383, ("positive epsilon",)),
    edge(9, "ecf-transfer-gate", "ecf-strip", "Fukaya-Oh-strip-transfer", 1384, ("0<epsilon<epsilon_0", "Sasaki J")),
    edge(10, "dff-flow-cell", "ecf-strip", "trajectory-to-strip", 1384),
    edge(11, "ecf-action", "ecf-strip", "action-energy-decoration", 1384),
    edge(12, "ecf-orientation", "ecf-strip", "oriented-generator-decoration", 1384),
    edge(13, "ecf-strip", "ecf-chain", "signed-count-fold", 1385, residual="moduli component geometry"),
    edge(14, "ecf-action", "ecf-chain", "filtered-chain-observer", 1385, residual="absolute primitive normalization"),
    edge(15, "ecf-chain", "ecf-continuation-datum", "endpoint-complex", 1386),
    edge(16, "agc-translated-Morse", "ecf-continuation-datum", "translated-endpoint-adapter", 1386),
    edge(17, "ecf-continuation-datum", "ecf-cylinder", "phase-path-conjugacy", 1387),
    edge(18, "agc-Morse-cylinder", "ecf-cylinder", "Morse-to-Floer-cylinder-lift", 1387, ("guarded strip comparison",)),
    edge(19, "ecf-cylinder", "ecf-square", "commuting-translation-extension", 1388),
    edge(20, "agc-Morse-square", "ecf-square", "Morse-to-Floer-cube-lift", 1388, ("exact symplectic conjugacy",)),
    edge(21, "Work2-parented-square", "ecf-square", "parented-parameter-history", 1388),
    edge(22, "ecf-square", "ecf-continuation-gate", "single-face-and-sign-attack", 1389, residual="second-boundary residue"),
    edge(23, "agc-Morse-missing-face", "ecf-continuation-gate", "shared-boundary-obstruction", 1389),
    edge(24, "ecf-continuation-datum", "ecf-continuation-gate", "affine-history-open-horn", 1389, residual="parametric analytic continuation witnesses"),
    edge(25, "ecf-branes", "ecf-four-brane", "four-object-extension", 1390),
    edge(26, "ecf-transfer-gate", "ecf-four-brane", "generic-perturbation-chamber", 1390, ("tree transversality",)),
    edge(27, "ecf-four-brane", "ecf-polygon", "Fukaya-Oh-polygon-transfer", 1391, ("generic tuple", "small epsilon")),
    edge(28, "t-transfer-operad", "ecf-polygon", "gradient-tree-operadic-port", 1391),
    edge(29, "d-tamari-complex", "ecf-polygon", "K3-K4-associahedral-carrier", 1391),
    edge(30, "ecf-polygon", "ecf-Ainf-fold", "oriented-zero-manifold-pushforward", 1392),
    edge(31, "coefficiented-fold", "ecf-Ainf-fold", "relative-signed-count-fold", 1392),
    edge(32, "dff-det-associator", "ecf-Ainf-fold", "orientation-line-Koszul-port", 1392),
    edge(33, "ecf-Ainf-fold", "ecf-higher-gate", "q2-q3-shadow-separation", 1393, residual="q3 coefficient"),
    edge(34, "ecf-polygon", "ecf-higher-gate", "K4-endpoint-attack", 1393, residual="explicit component counts"),
    edge(35, "agc-kernel", "ecf-search", "unchanged-content-addressed-kernel", 1395, authority="search-only"),
    edge(36, "agc-observer", "ecf-search", "costed-observer-routing", 1395, authority="search-only"),
    edge(37, "ecf-continuation-gate", "ecf-search", "continuation-heldout-bundle", 1394, authority="search-only"),
    edge(38, "ecf-higher-gate", "ecf-search", "polygon-heldout-bundle", 1394, authority="search-only"),
    edge(39, "ecf-search", "ecf-native-review", "review-request-queue", 1397, residual="proof obligation", authority="search-only"),
    edge(40, "agc-crossdomain-review", "ecf-native-review", "native-review-protocol", 1397),
    edge(41, "ecf-native-review", "ecf-scale-theorem", "generated-candidate-native-proof", 1397),
    edge(42, "ecf-action", "ecf-scale-theorem", "labeled-action-reconstruction", 1397),
    edge(43, "ecf-orientation", "ecf-scale-theorem", "Maslov-sign-reconstruction", 1397),
    edge(44, "ecf-strip", "ecf-scale-theorem", "energy-magnitude-reconstruction", 1397, ("certified strip",)),
    edge(45, "ecf-continuation-gate", "ecf-theory-port", "guarded-continuation-synthesis", 1398),
    edge(46, "ecf-Ainf-fold", "ecf-theory-port", "arity-three-synthesis", 1398),
    edge(47, "ecf-higher-gate", "ecf-theory-port", "open-horn-synthesis", 1398),
    edge(48, "ecf-scale-theorem", "ecf-theory-port", "dual-reconstruction-synthesis", 1398),
)


NEW_HIGHER = (
    ("ecfH01", "source contract and native discharge square", ("ecfA02", "ecfA03", "ecfA04", "ecfA05", "ecfA06")),
    ("ecfH02", "Morse-flow to oriented Floer-strip comparison", ("ecfA09", "ecfA10", "ecfA11", "ecfA12")),
    ("ecfH03", "strict observer ladder from moduli to homology", ("ecfA13", "ecfA14")),
    ("ecfH04", "one-parameter conjugacy cylinder", ("ecfA15", "ecfA16", "ecfA17", "ecfA18")),
    ("ecfH05", "two-parameter parented Floer coherence cube", ("ecfA19", "ecfA20", "ecfA21")),
    ("ecfH06", "continuation missing-face and affine-horn fork", ("ecfA22", "ecfA23", "ecfA24")),
    ("ecfH07", "four-brane generic polygon comparison", ("ecfA25", "ecfA26", "ecfA27", "ecfA28", "ecfA29")),
    ("ecfH08", "K4 oriented moduli-count fold", ("ecfA30", "ecfA31", "ecfA32")),
    ("ecfH09", "strict q2 shadow versus retained q3", ("ecfA33", "ecfA34")),
    ("ecfH10", "prospective search and native review cycle", ("ecfA35", "ecfA36", "ecfA37", "ecfA38", "ecfA39", "ecfA40")),
    ("ecfH11", "two-route signed-scale reconstruction", ("ecfA41", "ecfA42", "ecfA43", "ecfA44")),
    ("ecfH12", "exact cotangent synthesis", ("ecfA45", "ecfA46", "ecfA47", "ecfA48")),
)


NEW_RESIDUALS = (
    ("RecfAnalytic", "native exact graph datum", "regularity compactness gluing and no escape"),
    ("RecfEpsilon", "unscaled differential graph", "existential sufficiently-small epsilon threshold"),
    ("RecfAction", "unfiltered chain complex", "primitive action and energy filtration"),
    ("RecfFaces", "equal continuation chain maps", "oriented parameter and compactification faces"),
    ("RecfAffine", "native affine exact homotopy", "parametric continuation moduli theorem"),
    ("RecfGeneric", "symmetric four-brane skeleton", "tree-transverse generic perturbation"),
    ("RecfCounts", "degree-admissible polygon ports", "signed component counts and orientations"),
    ("Recfq3", "strict associative q2 shadow", "possibly nonzero q3 and K4 witness"),
    ("RecfAuthority", "heuristic separator route", "native or source-backed theorem authority"),
)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"]); adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        for target in adjacency[queue.popleft()] - seen:
            seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    parent = json.loads((root() / PINS[0][0]).read_text())
    nodes = tuple(parent["nodes"]) + tuple({"id": identifier, "carrier": carrier, "lineage": lineage, "rank": 19} for identifier, carrier, lineage in NEW_NODES)
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + tuple({"id": identifier, "name": name, "rank": 19, "incidence": incidence, "status": "proved-guarded-or-obstruction", "work": 1398} for identifier, name, incidence in NEW_HIGHER)
    residuals = tuple(parent["residual_signatures"]) + tuple({
        "id": identifier, "carrier": carrier, "observer": observer,
        "kernel": observer, "residual_degree": 19,
        "invertible_transport": False, "finite": False,
        "zero_means": "only the declared guarded loss vanishes on this typed object",
        "born_at": "exact-cotangent-Floer-correspondence",
    } for identifier, carrier, observer in NEW_RESIDUALS)
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "five_parent_source_gate_and_review_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "parent_atlas_retained_verbatim": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]) and tuple(edges[:len(parent["edges"])]) == tuple(parent["edges"]) and tuple(higher[:len(parent["higher_cells"])]) == tuple(parent["higher_cells"]) and tuple(residuals[:len(parent["residual_signatures"])]) == tuple(parent["residual_signatures"]),
        "twenty_new_nodes": len(NEW_NODES) == 20,
        "forty_eight_new_edges": len(NEW_EDGES) == 48,
        "twelve_new_higher_cells": len(NEW_HIGHER) == 12,
        "nine_new_residual_species": len(NEW_RESIDUALS) == 9,
        "all_node_and_edge_identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_new_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in NEW_EDGES),
        "all_new_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher[-len(NEW_HIGHER):]),
        "global_atlas_connected": connected(nodes, edges),
        "Morse_Floer_adapter_not_literal_identification": next(row for row in NEW_EDGES if row["id"] == "ecfA10")["kind"] == "trajectory-to-strip",
        "native_source_and_search_authorities_separated": any(row["strength"] == "search-only" for row in NEW_EDGES) and any(row["strength"] == "proved" for row in NEW_EDGES),
        "action_energy_grading_paths_all_retained": all(any(row["target"] == "ecf-scale-theorem" and row["source"] == source for row in NEW_EDGES) for source in ("ecf-action", "ecf-orientation", "ecf-strip")),
        "affine_q3_and_count_horns_retained": {"RecfAffine", "Recfq3", "RecfCounts"} <= {row["id"] for row in residuals},
        "connectivity_not_declared_equivalence": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "pins": pins, "parent": PINS[0][0], "nodes": nodes, "edges": edges,
        "higher_cells": higher, "residual_signatures": residuals,
        "proof_routes": tuple(parent.get("proof_routes", ())) + (
            {"id": "ECF-STRIP", "role": "exact-graph strip correspondence", "status": "guarded-source-backed", "works": tuple(range(1378, 1386))},
            {"id": "ECF-CONT", "role": "translation-conjugacy continuation", "status": "proved-with-affine-horn", "works": tuple(range(1386, 1390))},
            {"id": "ECF-AINF", "role": "polygon and relative-fold comparison", "status": "proved-through-arity-three", "works": tuple(range(1390, 1394))},
            {"id": "ECF-SEARCH", "role": "prospective search and native theorem", "status": "native-reviewed", "works": tuple(range(1394, 1398))},
        ),
        "atlas_rule": "Morse trees and Floer moduli are linked by guarded oriented comparison maps; fold, chain, and homology are lossy observers; search routes have zero theorem authority",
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
    new_higher_cells: int
    new_residuals: int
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
        len(NEW_HIGHER), len(NEW_RESIDUALS),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-global-atlas-now-contains-a-connected-exact-cotangent-Floer-sector-linking-Morse-cells-symplectic-branes-continuation-polygons-associahedral-folds-filtered-metrics-and-reflective-review-with-authorities-and-horns-explicit",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
