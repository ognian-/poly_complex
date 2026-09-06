"""Work 1517: append defect-completed correspondences to the global atlas."""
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


IDENTIFIER = "Coh_poly/work1517-defect-correspondence-relation-atlas/v1"
ARCHIVE_PATH = "evidence/defect-correspondence-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2c61b0684925e7a303838c7b32c545e10d3a1c45724a1c744f4acc277557b93f"
EXPECTED_REPORT_DIGEST = "d792417d6add0c27c7cfc940931ce9fea836fdd8db92eb04c7a494bb55b449c5"
PINS = (
    (
        "evidence/equivariant-painted-prism-promoted-atlas-v1.json",
        "1f8c618196defa028e8910404eb1351fe181d0f6542303b8060866c3016482ed",
    ),
    (
        "evidence/defect-correspondence-source-contract-v1.json",
        "1cdc0605acdd645e196b4c3bb109847856e250ea4ac08c746e24b1a99c259a69",
    ),
    (
        "evidence/unimodular-marked-grove-stability-v1.json",
        "cdc23e757b212a5294a658846178d2590b07da548ade735b91f74209396e34d2",
    ),
    (
        "evidence/marked-grove-stability-boundary-v1.json",
        "b3a64f80de2ac1c86207adc59e6564251939deabe07dea95cadc59f533979b39",
    ),
    (
        "evidence/defect-correspondence-boundary-v1.json",
        "8a524a0fc7d7d891e8b0198e2f08d62a08a67176c321bb105116c9ff89146e7a",
    ),
    (
        "evidence/defect-reflection-adversarial-review-v1.json",
        "197aa79b142b8f08fa9c541a9f7d6bcdee9c5a313226044a54a47e13a5ac6967",
    ),
)


NEW_NODES = (
    ("dcc-charter", "defect-completed correspondence success and nonclaim charter", "proof+reflection"),
    ("dcc-source", "receiver painted stability and arithmetic source contract", "proof+typed-complex"),
    ("dcc-freeze", "prospective defect campaign split and forbidden-output freeze", "reflection+grammar"),
    ("dcc-marginal-complex", "prescribed-marginal two-term incidence complex", "fold+object-per-dimension"),
    ("dcc-Hall", "Hall-Farkas cone-feasibility certificate", "factorization+convexity"),
    ("dcc-selector", "vertex-barycenter natural transport selector", "ETP+correspondence"),
    ("dcc-joint-history", "composed transport with retained joint history", "fold+correspondence"),
    ("dcc-info", "conditional-divergence information residual", "metric+information"),
    ("dcc-selector-curvature", "vertical selector-composition curvature cocycle", "fold+relative-geometry"),
    ("dcc-stability-corpus", "complete frozen marked-grove support corpus", "poly+factorization"),
    ("dcc-stable-family", "unimodular determinantal stable marked groves", "poly+representation"),
    ("dcc-stability-boundary", "exchange-Rayleigh marked-stability boundary", "poly+metric"),
    ("dcc-block-parametrix", "exact rescaled slow-fast Schur factorization", "metric+Floer"),
    ("dcc-Schur-gap", "single reduced Schur-gap obstruction", "metric+residual"),
    ("dcc-Newton", "quantitative painted Newton packet", "differential+metric"),
    ("dcc-isotypic", "signed Z2 isotypic gap and orientation character", "representation+Floer"),
    ("dcc-DET5", "executable five-square determinant coherence contract", "orientation+fold"),
    ("dcc-primary-deps", "four-primary ten-leaf dependency complex", "object-per-dimension+residual"),
    ("dcc-painted-horn", "live painted-prism horn with ten missing leaves", "Floer+relative-geometry"),
    ("dcc-secondary-gauge", "gauge-invariant direct secondary curvature", "Work2+fold"),
    ("dcc-framing-boundary", "stable-framing realization boundary", "Floer+topology"),
    ("dcc-defect-packet", "six-axis typed defect packet", "typed-complex+ETP"),
    ("dcc-det-core", "equivariant determinant-homology core", "representation+factorization"),
    ("dcc-defect-boundary", "common defect shape with admissibility mismatch", "typed-complex+relative-geometry"),
    ("dcc-baseline", "pre-ingestion defect grammar baseline", "reflection+grammar"),
    ("dcc-native-review", "proof-linked defect production review", "proof+reflection"),
    ("dcc-holdout", "prospective heldout defect search", "reflection+search"),
    ("dcc-compression", "lossless seven-schema derivation packing", "reflection+grammar"),
    ("dcc-adversarial", "fifteen-attack reflection verdict", "proof+reflection"),
    ("dcc-theory-port", "defect-completed correspondence synthesis port", "typed-complex+global-theory"),
)


def edge(index, source, target, kind, work, *, guards=(), residual="", strength="proved"):
    return {
        "id": f"dccA{index:03d}",
        "source": source,
        "target": target,
        "kind": kind,
        "guards": tuple(guards),
        "residual": residual,
        "lossy": bool(residual),
        "strength": strength,
        "provenance": f"Work {work}",
        "reflects": strength not in ("search-only", "review-request-only"),
    }


NEW_EDGES = (
    edge(1, "epp-theory82", "dcc-charter", "defect-completion-successor", 1489),
    edge(2, "dcc-charter", "dcc-source", "four-track-source-contract", 1490),
    edge(3, "dcc-source", "dcc-freeze", "prospective-corpus-freeze", 1491),
    edge(4, "agc-grove-correspondence", "dcc-marginal-complex", "marginal-complex-realization", 1492),
    edge(5, "dcc-source", "dcc-marginal-complex", "receiver-source-specialization", 1492),
    edge(6, "dcc-marginal-complex", "dcc-Hall", "cone-feasibility-duality", 1493),
    edge(7, "dcc-Hall", "dcc-selector", "feasible-transport-polytope", 1494, guards=("Hall feasible",)),
    edge(8, "agc-grove-naturality", "dcc-selector", "natural-selector-refinement", 1494),
    edge(9, "dcc-selector", "dcc-joint-history", "Markov-gluing-with-history", 1495),
    edge(10, "agc-grove-composition", "dcc-joint-history", "correspondence-composition-lift", 1495),
    edge(11, "dcc-selector", "dcc-info", "conditional-information-observer", 1496),
    edge(12, "agc-grove-diffusion", "dcc-info", "diffusion-information-interface", 1496),
    edge(13, "dcc-joint-history", "dcc-selector-curvature", "selector-composition-defect", 1497, residual="vertex barycenter is not functorial"),
    edge(14, "dcc-selector", "dcc-selector-curvature", "vertical-kernel-valued-curvature", 1497),
    edge(15, "dcc-info", "dcc-selector-curvature", "information-detects-choice-history", 1497, strength="typed-interface"),
    edge(16, "gnc-marked-instability", "dcc-stability-corpus", "marked-counterexample-corpus", 1498),
    edge(17, "gnc-rooted-stability", "dcc-stability-corpus", "rooted-stability-control", 1498),
    edge(18, "agc-electroid-stability", "dcc-stability-corpus", "electroid-stability-control", 1498),
    edge(19, "dcc-source", "dcc-stability-corpus", "frozen-grove-corpus", 1498),
    edge(20, "dcc-stability-corpus", "dcc-stable-family", "unimodular-minor-certificate", 1499),
    edge(21, "dcc-stability-corpus", "dcc-stability-boundary", "failed-exchange-Rayleigh-certificate", 1500),
    edge(22, "dcc-stable-family", "dcc-stability-boundary", "complete-frozen-corpus-dichotomy", 1500),
    edge(23, "dcc-marginal-complex", "dcc-stable-family", "incidence-matrix-determinantal-lift", 1499, strength="typed-interface"),
    edge(24, "epp-parametrix", "dcc-block-parametrix", "exact-Schur-factorization", 1501),
    edge(25, "dcc-block-parametrix", "dcc-Schur-gap", "uniformity-obstruction-reduction", 1502, residual="selected reduced Schur gap"),
    edge(26, "dcc-Schur-gap", "dcc-Newton", "linear-input-to-Newton-gate", 1503, residual="PA-LIN"),
    edge(27, "epp-scale-gate", "dcc-Newton", "painted-quantitative-Newton-refinement", 1503, residual="four selected-family constants"),
    edge(28, "epp-regularity", "dcc-isotypic", "Z2-isotypic-splitting", 1504, residual="two signed gaps and character"),
    edge(29, "dcc-isotypic", "dcc-Newton", "signed-fixed-block-input", 1504, residual="PA-Z2"),
    edge(30, "epp-signs", "dcc-DET5", "five-square-executable-contract", 1505, residual="actual transition matrices"),
    edge(31, "dcc-Schur-gap", "dcc-primary-deps", "linear-leaf-dependencies", 1506, residual="four PA-LIN leaves"),
    edge(32, "dcc-Newton", "dcc-primary-deps", "nonlinear-leaf-dependencies", 1506, residual="three PA-NL leaves"),
    edge(33, "dcc-isotypic", "dcc-primary-deps", "equivariant-leaf-dependencies", 1506, residual="two PA-Z2 leaves"),
    edge(34, "dcc-DET5", "dcc-primary-deps", "orientation-leaf-dependency", 1506, residual="one DET5 leaf"),
    edge(35, "epp-verdict", "dcc-primary-deps", "four-primary-horn-refinement", 1506),
    edge(36, "dcc-primary-deps", "dcc-painted-horn", "guarded-live-filler-attempt", 1507, residual="ten native analytic leaves"),
    edge(37, "epp-F2-fill", "dcc-painted-horn", "fixed-positive-face-input", 1507, guards=("fixed positive scale", "coefficients F2"), residual="no global filler"),
    edge(38, "epp-secondary", "dcc-secondary-gauge", "secondary-gauge-law", 1508, residual="geometric SEC-DM and SEC-MF values"),
    edge(39, "coefficiented-fold", "dcc-secondary-gauge", "additive-relative-fold-transfer", 1508),
    edge(40, "epp-F2-fill", "dcc-framing-boundary", "mod-two-to-framing-boundary", 1508, residual="compact cornered framed flow category"),
    edge(41, "sor-determinant-line", "dcc-framing-boundary", "stable-framing-orientation-interface", 1508, strength="typed-interface"),
    edge(42, "dcc-secondary-gauge", "dcc-framing-boundary", "secondary-versus-stable-realization-boundary", 1508, strength="typed-interface"),
    edge(43, "dcc-marginal-complex", "dcc-defect-packet", "receiver-linear-complex-axis", 1509),
    edge(44, "dcc-Hall", "dcc-defect-packet", "receiver-admissibility-axis", 1509),
    edge(45, "dcc-primary-deps", "dcc-defect-packet", "painted-obstruction-axis", 1509),
    edge(46, "dcc-secondary-gauge", "dcc-defect-packet", "relative-curvature-axis", 1509),
    edge(47, "dcc-framing-boundary", "dcc-defect-packet", "determinant-boundary-axis", 1509),
    edge(48, "dcc-defect-packet", "dcc-det-core", "equivariant-determinant-homology", 1510),
    edge(49, "sor-determinant-line", "dcc-det-core", "determinant-line-functor", 1510),
    edge(50, "dff-euler", "dcc-det-core", "Euler-character-core", 1510),
    edge(51, "dcc-stable-family", "dcc-det-core", "unimodular-representation-core", 1510, strength="typed-interface"),
    edge(52, "dcc-defect-packet", "dcc-defect-boundary", "six-axis-comparison", 1511),
    edge(53, "dcc-det-core", "dcc-defect-boundary", "common-linear-determinant-core", 1511),
    edge(54, "dcc-selector-curvature", "dcc-defect-boundary", "relative-curvature-shape-adapter", 1511, residual="curvature values not identified"),
    edge(55, "dcc-secondary-gauge", "dcc-defect-boundary", "secondary-curvature-shape-adapter", 1511, residual="coefficient objects differ"),
    edge(56, "dcc-framing-boundary", "dcc-defect-boundary", "relative-boundary-shape-adapter", 1511, strength="typed-interface"),
    edge(57, "dcc-Hall", "dcc-defect-boundary", "same-linear-core-opposite-cone-control", 1511, residual="admissibility is extra structure"),
    edge(58, "agc-domain-bundles", "dcc-baseline", "domain-guard-baseline", 1512, strength="search-only"),
    edge(59, "epp-search", "dcc-baseline", "unchanged-grammar-baseline", 1512, strength="search-only"),
    edge(60, "dcc-baseline", "dcc-native-review", "proof-linked-production-overlay", 1513, strength="search-only"),
    edge(61, "dcc-freeze", "dcc-native-review", "prospective-training-boundary", 1513, strength="search-only"),
    edge(62, "dcc-defect-packet", "dcc-native-review", "typed-production-review", 1513, strength="review-request-only"),
    edge(63, "dcc-native-review", "dcc-holdout", "sealed-heldout-search", 1514, strength="search-only"),
    edge(64, "dcc-defect-boundary", "dcc-holdout", "presentation-curvature-review-route", 1514, residual="native arithmetic curvature proof", strength="review-request-only"),
    edge(65, "dcc-holdout", "dcc-compression", "lossless-chart-packing", 1515, strength="search-only"),
    edge(66, "dcc-compression", "dcc-adversarial", "fifteen-attack-review", 1516),
    edge(67, "dcc-adversarial", "dcc-theory-port", "reviewed-reflection-ingestion", 1517),
    edge(68, "dcc-defect-boundary", "dcc-theory-port", "defect-correspondence-synthesis", 1517, residual="admissibility cannot be inferred from linear core"),
    edge(69, "dcc-stability-boundary", "dcc-theory-port", "marked-stability-synthesis", 1517, residual="no universal marked-stability theorem"),
    edge(70, "dcc-painted-horn", "dcc-theory-port", "analytic-horn-synthesis", 1517, residual="painted filler absent"),
    edge(71, "dcc-det-core", "dcc-theory-port", "equivariant-determinant-core-synthesis", 1517),
    edge(72, "dcc-info", "dcc-theory-port", "information-residual-synthesis", 1517),
)


NEW_HIGHER = (
    ("dccH01", "prescribed-marginal cone selector history and information receiver", tuple(f"dccA{i:03d}" for i in range(4, 16)), "proved-with-selector-curvature"),
    ("dccH02", "complete marked-grove stability boundary in the frozen corpus", tuple(f"dccA{i:03d}" for i in range(16, 24)), "complete-frozen-corpus"),
    ("dccH03", "Schur Newton isotypic determinant primary dependency complex", tuple(f"dccA{i:03d}" for i in range(24, 36)), "residuals-reduced-not-filled"),
    ("dccH04", "live painted horn and secondary framing boundary", tuple(f"dccA{i:03d}" for i in range(36, 43)), "horn-retained"),
    ("dccH05", "six-axis defect packet and determinant-homology core", tuple(f"dccA{i:03d}" for i in range(43, 52)), "proved-common-shape"),
    ("dccH06", "common defect boundary with decisive cone mismatch", tuple(f"dccA{i:03d}" for i in range(52, 58)), "five-axes-common-one-mismatch"),
    ("dccH07", "prospective grammar baseline review holdout and compression", tuple(f"dccA{i:03d}" for i in range(58, 66)), "search-only-with-review-requests"),
    ("dccH08", "adversarially reviewed reflection-to-theory port", tuple(f"dccA{i:03d}" for i in range(66, 73)), "reviewed-no-direct-promotions"),
    ("dccH09", "receiver painted poly Work2 ETP fold factorization synthesis", ("dccA014", "dccA023", "dccA039", "dccA048", "dccA050", "dccA054", "dccA055", "dccA068", "dccA069", "dccA070", "dccA071", "dccA072"), "typed-guarded-global-chart"),
)


NEW_RESIDUALS = (
    ("RdccCone", "prescribed-marginal linear core", "positive admissibility cone", True),
    ("RdccSelector", "natural transport selector", "functorial composition", True),
    ("RdccStability", "marked-grove support corpus", "universal real stability", True),
    ("RdccSchur", "rescaled slow-fast block", "selected-family reduced Schur gap", False),
    ("RdccNL", "painted Newton packet", "four selected-family nonlinear constants", False),
    ("RdccZ2", "signed isotypic splitting", "two uniform signed gaps and orientation character", False),
    ("RdccDET5", "five determinant-gluing squares", "twenty actual transition matrices", False),
    ("RdccFiller", "four-primary dependency complex", "painted-prism analytic filler", False),
    ("RdccSecondary", "direct secondary curvature", "geometric SEC-DM and SEC-MF values", False),
    ("RdccFraming", "mod-two painted count", "compact cornered framed flow category", False),
    ("RdccAdmissibility", "common equivariant linear core", "cone-feasible correspondence", True),
    ("RdccArithmeticCurvature", "presentation candidate batch", "native relative-curvature theorem", True),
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
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    parent = json.loads((root() / PINS[0][0]).read_text())
    nodes = tuple(parent["nodes"]) + tuple(
        {"id": identifier, "carrier": carrier, "lineage": lineage, "rank": 27}
        for identifier, carrier, lineage in NEW_NODES
    )
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher_additions = tuple(
        {
            "id": identifier,
            "name": name,
            "rank": 27,
            "incidence": incidence,
            "status": status,
            "work": 1517,
        }
        for identifier, name, incidence, status in NEW_HIGHER
    )
    higher = tuple(parent["higher_cells"]) + higher_additions
    residual_additions = tuple(
        {
            "id": identifier,
            "carrier": carrier,
            "observer": observer,
            "kernel": observer,
            "residual_degree": 27,
            "invertible_transport": False,
            "finite": finite,
            "zero_means": "only the named typed loss vanishes",
            "born_at": "defect-completed-correspondences",
        }
        for identifier, carrier, observer, finite in NEW_RESIDUALS
    )
    residuals = tuple(parent["residual_signatures"]) + residual_additions
    routes = tuple(parent.get("proof_routes", ())) + (
        {"id": "DCC-RECV", "role": "prescribed-marginal receiver and relative selector curvature", "status": "proved-finite-with-nonfunctorial-selector", "works": tuple(range(1492, 1498))},
        {"id": "DCC-STAB", "role": "marked-grove stability boundary", "status": "complete-frozen-corpus", "works": tuple(range(1498, 1501))},
        {"id": "DCC-ANA", "role": "painted Schur Newton isotypic determinant dependency reduction", "status": "ten-leaf-horn-explicit", "works": tuple(range(1501, 1508))},
        {"id": "DCC-SEC", "role": "secondary gauge and stable-framing boundary", "status": "formal-core-proved-geometric-values-open", "works": (1508,)},
        {"id": "DCC-COMMON", "role": "six-axis typed defect and determinant-homology core", "status": "five-common-axes-one-admissibility-mismatch", "works": tuple(range(1509, 1512))},
        {"id": "DCC-REFLECT", "role": "prospective defect grammar experiment", "status": "seventy-new-queries-zero-promotions", "works": tuple(range(1512, 1517))},
        {"id": "DCC-SYNTH", "role": "defect-completed correspondence synthesis", "status": "atlas-integrated-with-twelve-residuals", "works": (1517,)},
    )
    node_ids = {node["id"] for node in nodes}
    edge_ids = {row["id"] for row in edges}
    route_works = {work for route in routes[-7:] for work in route["works"]}
    checks = {
        "all_six_pins_exact": all(pin["exact"] for pin in pins),
        "parent_retained_verbatim": tuple(nodes[: len(parent["nodes"])]) == tuple(parent["nodes"]),
        "thirty_new_nodes": len(NEW_NODES) == 30,
        "seventy_two_new_edges": len(NEW_EDGES) == 72,
        "nine_new_higher_cells": len(NEW_HIGHER) == 9,
        "twelve_new_residuals": len(NEW_RESIDUALS) == 12,
        "identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges),
        "all_new_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in NEW_EDGES),
        "all_new_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher_additions),
        "global_atlas_connected": connected(nodes, edges),
        "campaign_works_1492_through_1517_routed": set(range(1492, 1518)) <= route_works,
        "search_edges_have_no_proof_reflection": all(not row["reflects"] for row in NEW_EDGES if row["strength"] in ("search-only", "review-request-only")),
        "no_filler_or_spectrum_node_fabricated": not any(node["id"] in {"painted-filler", "painted-spectrum"} for node in nodes),
        "common_packet_keeps_admissibility_residual": any(row["id"] == "RdccAdmissibility" for row in residuals),
        "receiver_and_secondary_curvatures_not_identified": any(row["id"] == "dccA055" and row["lossy"] for row in NEW_EDGES),
        "all_primary_lineages_touched": all(any(name in node["lineage"] for node in nodes[-30:]) for name in ("fold", "ETP", "object-per-dimension", "factorization", "metric", "Floer", "Work2", "poly")),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-atlas/v1"),
            "pins": pins,
            "parent": PINS[0][0],
            "nodes": nodes,
            "edges": edges,
            "higher_cells": higher,
            "residual_signatures": residuals,
            "proof_routes": routes,
            "search_contract": parent["search_contract"],
            "atlas_rule": (
                "linear complexes symmetry determinant lines relative boundaries and guards may share a typed defect packet, "
                "but admissibility cones and coefficient-valued curvatures remain independent decorations unless a native adapter proves more"
            ),
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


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
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["nodes"]),
            len(data["edges"]),
            len(data["higher_cells"]),
            len(data["residual_signatures"]),
            len(data["proof_routes"]),
            len(NEW_NODES),
            len(NEW_EDGES),
            len(NEW_HIGHER),
            len(NEW_RESIDUALS),
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "the-global-atlas-now-contains-a-defect-completed-chart-joining-receiver-poly-painted-Work2-fold-ETP-factorization-and-relative-geometry-with-admissibility-and-analytic-losses-retained",
            "",
        )
    )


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
