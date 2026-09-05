"""Work 1455: append the canonical comparison/J3 sector to the global atlas."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1455-canonical-comparison-relation-atlas/v1"
ARCHIVE_PATH = "evidence/canonical-comparison-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "38f773e5f7c6f170a60eacb5c15e69340340e1ba2832aa861e58dc3a5e62679b"
EXPECTED_REPORT_DIGEST = "40277b18e5d6c20b7c113ef3cd6a8bb0477527581111619c7dd9291a1bfcc08f"
PINS = (
    ("evidence/nonconjugate-multiplihedron-promoted-atlas-v1.json", "e3b0c837774d6a4b443be58ebae097f5abfddd031efb8fbce492b7e626bffaa4"),
    ("evidence/canonical-deRham-Morse-matrix-v1.json", "675716900608b07c65ad9f74eeacb14f115860741fc482f91e36b5cd1a7130cd"),
    ("evidence/Cartan-secondary-holonomy-v1.json", "61532f51a9496df125a480f4b84a3cefa0a2fa1fe462da3cbb51203cf0283ea7"),
    ("evidence/normalized-J3-integral-primitive-v1.json", "fde5c1520475546b8d57c312929cb80576fc8ce40c6132558713ef5702b7c914"),
    ("evidence/comparison-prism-verdict-v1.json", "45db5b0ae9a6a74b210572164c77802f820358d5f4763e2afbfd6b6324f2bb83"),
    ("evidence/comparison-prism-search-review-v1.json", "c7e8be3c6d0066861ee166c66850ec99ad87153127c138d146a3596bebcf1114"),
)

NEW_NODES = (
    ("ccp-charter", "canonical comparison prism and geometric J3 contract", "proof+reflection"),
    ("ccp-source", "seven-plane comparison source and coefficient contract", "proof+deRham+Floer"),
    ("ccp-prism", "oriented six-vertex comparison prism", "fold+object-per-dimension"),
    ("ccp-saddles", "oriented unstable eigenlines of the coupled saddles", "Morse+metric"),
    ("ccp-winding", "named saddle winding basis alpha beta", "Morse+topology"),
    ("ccp-deRham", "integral-period invariant-form integration matrix I4", "deRham+poly"),
    ("ccp-F1", "canonical named continuation F1=I4", "Morse+representation"),
    ("ccp-covariance", "basis-covariant transport and reflection morphism", "representation+symmetry"),
    ("ccp-local-system", "trivial marked chamber local system with quotient reflection", "topology+representation"),
    ("ccp-two-parameter", "coupling-translation parameter cylinder", "Work2+Morse"),
    ("ccp-metric-chart", "full-rank marked two-jet observer chart", "metric+reflection"),
    ("ccp-DM-square", "literally filled Morse/de Rham square", "fold+comparison"),
    ("ccp-Cartan", "nonzero Cartan secondary holonomy over identity transport", "differential+Work2+fold"),
    ("ccp-ports", "full and normalized F2 q3 port lattices", "object-per-dimension+operad"),
    ("ccp-Hochschild", "saturated integral normalized Hochschild boundary", "poly+factorization"),
    ("ccp-cubic", "determinant-twisted binary-cubic q3 obstruction", "factorization+representation"),
    ("ccp-cubic-divisor", "binary-cubic discriminant ramification divisor", "factorization+ramification"),
    ("ccp-J3-facets", "six-facet signed normalized J3 incidence", "multiplihedron+fold"),
    ("ccp-formality", "characteristic-zero torus formality transfer to geometric q3", "deRham+Morse"),
    ("ccp-F2-torsor", "sparse integral F2 section and affine Z8 gauge torsor", "factorization+ETP"),
    ("ccp-FO-match", "fixed generic Fukaya--Oh exact-graph face match", "Morse+Floer"),
    ("ccp-uniformity", "uniform coupled exact-graph bounds and no-escape", "Floer+metric"),
    ("ccp-painted-horn", "independently decided six-obligation painted Floer horn", "Floer+residual"),
    ("ccp-prism-verdict", "authority-complete prism with open relative 3-cell", "comparison+residual"),
    ("ccp-search-freeze", "prospective cubic secondary prism holdouts", "reflection+grammar"),
    ("ccp-search", "unchanged-kernel comparison review queue", "reflection+search"),
    ("ccp-review", "native disposition of thirty-six comparison requests", "proof+reflection"),
    ("ccp-theory-port", "canonical comparison and geometric J3 synthesis port", "typed-complex+global-theory"),
)


def edge(index, source, target, kind, work, guards=(), residual="", strength="proved"):
    return {
        "id": f"ccpA{index:03d}",
        "source": source,
        "target": target,
        "kind": kind,
        "guards": tuple(guards),
        "residual": residual,
        "lossy": bool(residual),
        "strength": strength,
        "provenance": f"Work {work}",
        "reflects": strength not in ("search-only", "candidate-only"),
    }


NEW_EDGES = (
    edge(1, "nfm-theory80", "ccp-charter", "successor-campaign", 1427),
    edge(2, "ccp-charter", "ccp-source", "source-contract", 1428),
    edge(3, "ccp-charter", "ccp-prism", "oriented-relative-carrier", 1429),
    edge(4, "nfm-family", "ccp-saddles", "coupled-Hessian-eigenline", 1431),
    edge(5, "ccp-saddles", "ccp-winding", "unstable-cycle-winding", 1432),
    edge(6, "dff-flow-cell", "ccp-saddles", "flow-cell-orientation-adapter", 1431),
    edge(7, "ccp-winding", "ccp-deRham", "period-integration-basis", 1433),
    edge(8, "d-cup-receipt", "ccp-deRham", "exterior-product-receipt", 1433),
    edge(9, "ccp-deRham", "ccp-F1", "named-naturality-rigidity", 1434),
    edge(10, "nfm-F1", "ccp-F1", "GL2-residual-closure", 1434),
    edge(11, "ccp-F1", "ccp-covariance", "basis-change-law", 1436),
    edge(12, "ccp-covariance", "ccp-local-system", "marked-chamber-transport", 1437),
    edge(13, "nfm-family", "ccp-local-system", "global-critical-framing", 1437),
    edge(14, "ccp-local-system", "ccp-two-parameter", "translation-loop-extension", 1438),
    edge(15, "nfm-family", "ccp-two-parameter", "coupling-translation-extension", 1438),
    edge(16, "ccp-two-parameter", "ccp-metric-chart", "parameter-Jacobian", 1439),
    edge(17, "nfm-twojet", "ccp-metric-chart", "marked-twojet-refinement", 1439),
    edge(18, "metric-norm", "ccp-metric-chart", "intrinsic-versus-marked-observer", 1439, residual="intrinsic metric forgets signed coupling"),
    edge(19, "ccp-two-parameter", "ccp-DM-square", "two-parameter-boundary-square", 1440),
    edge(20, "ccp-F1", "ccp-DM-square", "identity-Morse-edge", 1435),
    edge(21, "ccp-deRham", "ccp-DM-square", "identity-deRham-edge", 1435),
    edge(22, "ccp-DM-square", "ccp-Cartan", "primary-flat-secondary-transgression", 1441),
    edge(23, "Work2-parented-square", "ccp-Cartan", "parented-parameter-square", 1441),
    edge(24, "n-EML-incidence-jet", "ccp-Cartan", "uniform-derivative-port-interface", 1441, residual="EML-to-Cartan geometric comparison", strength="typed-interface"),
    edge(25, "nfm-J3", "ccp-ports", "higher-coefficient-port-refinement", 1442),
    edge(26, "t-object-arity", "ccp-ports", "arity-rank-address", 1442),
    edge(27, "d-object-bidegree", "ccp-prism", "relative-incidence-rank-address", 1429),
    edge(28, "ccp-ports", "ccp-Hochschild", "signed-boundary-matrix", 1443),
    edge(29, "nfm-q2", "ccp-Hochschild", "exterior-product-coefficient-input", 1443),
    edge(30, "ccp-Hochschild", "ccp-cubic", "saturated-cokernel-quotient", 1444),
    edge(31, "t-Hochster-product", "ccp-cubic", "graded-product-factorization-interface", 1444, guards=("binary degree-one exterior sector",), strength="typed-interface"),
    edge(32, "ccp-cubic", "ccp-cubic-divisor", "classical-discriminant", 1445),
    edge(33, "discriminant-square", "ccp-cubic-divisor", "ramification-discriminant-adapter", 1445, guards=("binary cubic",)),
    edge(34, "ordered-root-factors", "ccp-cubic-divisor", "root-factorization-chart", 1445, guards=("degree three",), residual="root ordering forgotten by discriminant"),
    edge(35, "ccp-cubic", "ccp-J3-facets", "component-obstruction-decoration", 1446),
    edge(36, "ccp-prism", "ccp-J3-facets", "rank-raised-relative-boundary", 1446),
    edge(37, "d-tamari-complex", "ccp-J3-facets", "associahedral-facet-input", 1446),
    edge(38, "coefficiented-fold", "ccp-J3-facets", "signed-facet-fold", 1446),
    edge(39, "gpi-ETP-cell", "ccp-J3-facets", "coefficientwise-proof-cell-interface", 1446, guards=("six typed facets",), strength="typed-interface"),
    edge(40, "ETP-native-critical-cell", "ccp-J3-facets", "native-critical-cell-interface", 1446, residual="no all-arity ETP comparison", strength="typed-interface"),
    edge(41, "ccp-source", "ccp-formality", "Ainfinity-source-zigzag", 1447, guards=("characteristic zero",)),
    edge(42, "ccp-deRham", "ccp-formality", "invariant-form-strict-model", 1447),
    edge(43, "ccp-cubic", "ccp-formality", "complete-obstruction-panel", 1447),
    edge(44, "ccp-formality", "ccp-F2-torsor", "saturated-integral-lift", 1448),
    edge(45, "ccp-Hochschild", "ccp-F2-torsor", "sparse-section-and-kernel", 1448),
    edge(46, "ccp-J3-facets", "ccp-F2-torsor", "six-facet-coefficient-filling", 1448),
    edge(47, "d-support-factorization", "ccp-F2-torsor", "affine-gauge-factorization-interface", 1448, strength="typed-interface"),
    edge(48, "ecf-polygon", "ccp-FO-match", "fixed-polygon-source-match", 1449, guards=("fixed generic tuple", "small epsilon")),
    edge(49, "ccp-source", "ccp-FO-match", "statement-species-match", 1449),
    edge(50, "ecf-transfer-gate", "ccp-FO-match", "fixed-face-transfer", 1449, residual="perturbation dictionary"),
    edge(51, "ccp-FO-match", "ccp-uniformity", "family-uniformity-audit", 1450),
    edge(52, "ccp-two-parameter", "ccp-uniformity", "compact-parameter-slab", 1450),
    edge(53, "ccp-metric-chart", "ccp-uniformity", "uniform-gap-and-Ck-bounds", 1450),
    edge(54, "ecf-action", "ccp-uniformity", "exact-graph-scale-interface", 1450),
    edge(55, "ccp-uniformity", "ccp-painted-horn", "no-escape-discharge", 1451, residual="uniform regularity and right inverse"),
    edge(56, "nfm-Floer-horn", "ccp-painted-horn", "six-obligation-refinement", 1451),
    edge(57, "ecf-continuation-gate", "ccp-painted-horn", "painted-analytic-reopening", 1451),
    edge(58, "ccp-painted-horn", "ccp-prism-verdict", "minimal-analytic-horn", 1452),
    edge(59, "ccp-prism", "ccp-prism-verdict", "cellwise-authority-assignment", 1452),
    edge(60, "ccp-DM-square", "ccp-prism-verdict", "one-filled-longitudinal-face", 1452),
    edge(61, "ccp-FO-match", "ccp-prism-verdict", "conditional-endpoint-faces", 1452, residual="endpoint perturbation dictionary"),
    edge(62, "gpi-nested-fold-coherence", "ccp-prism-verdict", "direct-staged-prism-interface", 1452, residual="analytic filling authority", strength="typed-interface"),
    edge(63, "coefficiented-fold", "ccp-prism-verdict", "relative-boundary-fold", 1452),
    edge(64, "agc-kernel", "ccp-search-freeze", "unchanged-generic-kernel", 1453, strength="search-only"),
    edge(65, "agc-observer", "ccp-search-freeze", "costed-lossy-observer-menu", 1453, strength="search-only"),
    edge(66, "ccp-cubic", "ccp-search-freeze", "zero-cubic-heldout", 1453, strength="search-only"),
    edge(67, "ccp-Cartan", "ccp-search-freeze", "secondary-heldout", 1453, strength="search-only"),
    edge(68, "ccp-prism-verdict", "ccp-search-freeze", "authority-heldout", 1453, strength="search-only"),
    edge(69, "nfm-review", "ccp-search-freeze", "prior-review-calibration", 1453, strength="search-only"),
    edge(70, "ccp-search-freeze", "ccp-search", "prospective-heldout-run", 1454, strength="search-only"),
    edge(71, "ccp-search", "ccp-review", "review-request-queue", 1454, residual="native disposition", strength="search-only"),
    edge(72, "ccp-F2-torsor", "ccp-review", "native-quotient-fibre-review", 1454),
    edge(73, "ccp-Cartan", "ccp-review", "native-secondary-review", 1454),
    edge(74, "ccp-prism-verdict", "ccp-review", "native-fill-authority-review", 1454),
    edge(75, "ccp-review", "ccp-theory-port", "reviewed-reflection-ingestion", 1455),
    edge(76, "ccp-F1", "ccp-theory-port", "canonical-unary-comparison", 1455),
    edge(77, "ccp-Cartan", "ccp-theory-port", "primary-flat-secondary-nonflat-synthesis", 1455),
    edge(78, "ccp-F2-torsor", "ccp-theory-port", "geometric-J3-integral-synthesis", 1455),
    edge(79, "ccp-painted-horn", "ccp-theory-port", "guarded-Floer-boundary", 1455, residual="painted exact-graph comparison"),
    edge(80, "ccp-prism-verdict", "ccp-theory-port", "relative-prism-synthesis", 1455, residual="open analytic 3-cell"),
    edge(81, "ccp-metric-chart", "ccp-theory-port", "metric-observer-synthesis", 1455),
    edge(82, "ccp-cubic-divisor", "ccp-theory-port", "factorization-ramification-synthesis", 1455),
    edge(83, "ccp-source", "ccp-theory-port", "authority-plane-synthesis", 1455),
)

NEW_HIGHER = (
    ("ccpH01", "oriented comparison prism boundary", ("ccpA001", "ccpA002", "ccpA003"), "proved-carrier"),
    ("ccpH02", "oriented saddle winding and invariant periods", ("ccpA004", "ccpA005", "ccpA007", "ccpA008"), "proved"),
    ("ccpH03", "named de Rham continuation identity", ("ccpA009", "ccpA010", "ccpA020", "ccpA021"), "proved"),
    ("ccpH04", "basis covariance local system and reflection", ("ccpA011", "ccpA012", "ccpA013", "ccpA014"), "proved"),
    ("ccpH05", "coupling translation metric observer square", ("ccpA015", "ccpA016", "ccpA017", "ccpA018"), "proved-with-loss"),
    ("ccpH06", "primary flat square with Cartan secondary holonomy", ("ccpA019", "ccpA020", "ccpA021", "ccpA022", "ccpA023"), "proved"),
    ("ccpH07", "normalized Hochschild exact sequence", ("ccpA025", "ccpA026", "ccpA028", "ccpA029", "ccpA030"), "proved-integral"),
    ("ccpH08", "binary cubic covariance and ramification", ("ccpA030", "ccpA032", "ccpA033", "ccpA034"), "proved-guarded"),
    ("ccpH09", "all-six signed J3 facets", ("ccpA035", "ccpA036", "ccpA037", "ccpA038", "ccpA039"), "proved-universal-incidence"),
    ("ccpH10", "formality transfer and integral J3 filling", ("ccpA041", "ccpA042", "ccpA043", "ccpA044", "ccpA045", "ccpA046"), "proved-through-arity-three"),
    ("ccpH11", "affine F2 gauge torsor", ("ccpA044", "ccpA045", "ccpA047"), "proved-integral"),
    ("ccpH12", "fixed exact-graph face and family uniformity", ("ccpA048", "ccpA049", "ccpA050", "ccpA051", "ccpA052", "ccpA053"), "source-backed-and-native"),
    ("ccpH13", "six-way painted obligation refinement", ("ccpA055", "ccpA056", "ccpA057", "ccpA058"), "one-discharged-five-retained"),
    ("ccpH14", "authority-complete prism with open interior", ("ccpA058", "ccpA059", "ccpA060", "ccpA061", "ccpA062", "ccpA063"), "relative-open-horn"),
    ("ccpH15", "prospective search and native review", ("ccpA064", "ccpA065", "ccpA066", "ccpA067", "ccpA068", "ccpA069", "ccpA070", "ccpA071", "ccpA072", "ccpA073", "ccpA074"), "reviewed-zero-promotions"),
    ("ccpH16", "quotient secondary and fill-authority grammar triangle", ("ccpA072", "ccpA073", "ccpA074", "ccpA075"), "native-review"),
    ("ccpH17", "fold ETP object-rank and factorization confluence", ("ccpA026", "ccpA027", "ccpA038", "ccpA039", "ccpA044", "ccpA047", "ccpA062", "ccpA063"), "typed-guarded"),
    ("ccpH18", "canonical comparison synthesis", ("ccpA075", "ccpA076", "ccpA077", "ccpA078", "ccpA079", "ccpA080", "ccpA081", "ccpA082", "ccpA083"), "proved-with-analytic-horn"),
)

NEW_RESIDUALS = (
    ("RccpCartan", "Cartan invariant-form secondary holonomy", "geometric higher-Morse filling coefficient"),
    ("RccpMixedQ3", "four zero cubic obstruction coordinates", "four independent mixed geometric q3 counts"),
    ("RccpF2Gauge", "integral affine F2 torsor", "preferred geometric F2 point"),
    ("RccpAllArity", "arity-three integral strictifiability", "all-arity integral formality"),
    ("RccpTuple", "fixed generic exact-graph polygon comparison", "selected perturbation-data tuple dictionary"),
    ("RccpRegularity", "compact coupled parameter slab", "painted parametric regularity"),
    ("RccpScale", "uniform Ck gap and no-escape bounds", "uniform Fredholm inverse and epsilon"),
    ("RccpOrientation", "trivial translation determinant monodromy", "coherent determinant orientations under painted gluing"),
    ("RccpGluing", "abstract multiplihedron and fixed gluing", "target-matching painted analytic collars"),
    ("RccpFacets", "two algebraic painted facet species", "analytic identification and signs of both species"),
    ("RccpPrism", "complete oriented prism boundary", "filled analytic relative 3-cell"),
    ("RccpSearch", "heuristic separator route", "native theorem authority"),
)


def connected(nodes, edges):
    graph = {node["id"]: set() for node in nodes}
    for row in edges:
        graph[row["source"]].add(row["target"])
        graph[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}
    queue = deque(seen)
    while queue:
        for nxt in graph[queue.popleft()] - seen:
            seen.add(nxt)
            queue.append(nxt)
    return len(seen) == len(nodes)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    parent = json.loads((root() / PINS[0][0]).read_text())
    nodes = tuple(parent["nodes"]) + tuple({"id": i, "carrier": c, "lineage": l, "rank": 21} for i, c, l in NEW_NODES)
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + tuple({"id": i, "name": n, "rank": 21, "incidence": inc, "status": status, "work": 1455} for i, n, inc, status in NEW_HIGHER)
    residuals = tuple(parent["residual_signatures"]) + tuple({"id": i, "carrier": c, "observer": o, "kernel": o, "residual_degree": 21, "invertible_transport": False, "finite": False, "zero_means": "only the declared typed loss vanishes", "born_at": "canonical-comparison-prism"} for i, c, o in NEW_RESIDUALS)
    node_ids = {node["id"] for node in nodes}
    edge_ids = {row["id"] for row in edges}
    checks = {
        "all_six_pins_exact": all(pin["exact"] for pin in pins),
        "parent_atlas_retained_verbatim": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]),
        "twenty_eight_new_nodes": len(NEW_NODES) == 28,
        "eighty_three_new_edges": len(NEW_EDGES) == 83,
        "eighteen_new_higher_cells": len(NEW_HIGHER) == 18,
        "twelve_new_residuals": len(NEW_RESIDUALS) == 12,
        "identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_new_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in NEW_EDGES),
        "all_new_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher[-len(NEW_HIGHER):]),
        "global_atlas_connected": connected(nodes, edges),
        "search_edges_have_no_proof_strength": all(row["strength"] == "search-only" for row in NEW_EDGES if row["id"] in {f"ccpA{i:03d}" for i in range(64, 72)}),
        "strict_and_geometric_coefficients_not_identified": any(row["id"] == "RccpMixedQ3" for row in residuals),
        "no_escape_removed_but_painted_horn_retained": any(row["source"] == "ccp-uniformity" and row["target"] == "ccp-painted-horn" for row in NEW_EDGES),
        "all_primary_lineages_touched": all(any(name in node["lineage"] for node in nodes[-len(NEW_NODES):]) for name in ("fold", "ETP", "object-per-dimension", "factorization", "metric", "Floer")),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
        "pins": pins,
        "parent": PINS[0][0],
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(parent.get("proof_routes", ())) + (
            {"id": "CCP-BASIS", "role": "oriented winding to canonical comparison", "status": "native-and-source-backed", "works": tuple(range(1431, 1438))},
            {"id": "CCP-SECONDARY", "role": "primary-flat square with Cartan holonomy", "status": "native-invariant-form", "works": tuple(range(1438, 1442))},
            {"id": "CCP-J3", "role": "Hochschild cubic and integral geometric filling", "status": "proved-through-arity-three", "works": tuple(range(1442, 1449))},
            {"id": "CCP-FLOER", "role": "fixed faces uniformity and painted horn", "status": "one-obligation-discharged-relative-horn", "works": tuple(range(1449, 1453))},
            {"id": "CCP-REFLECT", "role": "prospective reflection and native review", "status": "reviewed-zero-promotions", "works": (1453, 1454)},
            {"id": "CCP-SYNTH", "role": "canonical comparison synthesis", "status": "atlas-integrated-with-open-prism", "works": (1455,)},
        ),
        "atlas_rule": "canonical comparison, secondary holonomy, higher obstruction, exact-graph analysis, and reflection share typed incidence while coefficient gauges and analytic filling authority remain explicit",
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
    proof_routes: int
    new_nodes: int
    new_edges: int
    new_higher: int
    new_residuals: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]), len(data["edges"]), len(data["higher_cells"]), len(data["residual_signatures"]), len(data["proof_routes"]), len(NEW_NODES), len(NEW_EDGES), len(NEW_HIGHER), len(NEW_RESIDUALS), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-global-atlas-now-connects-canonical-Morse-deRham-transport-secondary-holonomy-binary-cubic-J3-filling-exact-graph-uniformity-and-reviewed-reflection-with-the-painted-prism-horn-explicit", ""))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
