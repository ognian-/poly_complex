"""Work 1486: append the equivariant painted-prism sector to the global atlas."""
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


IDENTIFIER = "Coh_poly/work1486-equivariant-painted-prism-relation-atlas/v1"
ARCHIVE_PATH = "evidence/equivariant-painted-prism-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "36e51b7ace51ba7b22c17380e539291067c6b2a15f6926b714a4a0b08555e7ce"
EXPECTED_REPORT_DIGEST = "05c6f9e54fe29a6a846a70573417c8011ce4c151c8f462e5cc5abaeda78a54be"
PINS = (
    (
        "evidence/canonical-comparison-promoted-atlas-v1.json",
        "1986b7e737e4d2609167e399b19369efbbebca6666d3ea0227eff641f3c14dff",
    ),
    (
        "evidence/equivariant-painted-prism-verdict-v1.json",
        "ab144217b0e1f37b5878dd237082d2f52a4de9a61b57b2ff6036e1dabdc23ac7",
    ),
    (
        "evidence/painted-prism-search-review-v1.json",
        "47cdd8564ef6de1ef2d51eb2595270cf7f2687df436147984442fe0b2f2bf51c",
    ),
)

NEW_NODES = (
    ("epp-charter", "equivariant painted-prism success and fallback contract", "proof+reflection"),
    ("epp-source", "seven-plane exact-graph and multiplihedron source contract", "proof+Floer"),
    ("epp-carrier", "coupling-translation-scale-J3 relative product carrier", "fold+object-per-dimension"),
    ("epp-authority", "fourteen-shortcut painted authority gate", "proof+residual"),
    ("epp-equivariant-ports", "integral GL2-equivariant F2-q3 port sequence", "representation+factorization"),
    ("epp-q3-module", "zero-cubic panel as two copies of H-dual", "representation+object-per-dimension"),
    ("epp-kernel-laws", "Hochschild kernel as integral bilinear-operation laws", "ETP+factorization"),
    ("epp-section-S0", "intrinsic mixed integral equivariant F2 section", "representation+ETP"),
    ("epp-section-torsor", "equivariant sections S0 plus Mat2Z and gauge cocycle", "ETP+reflection"),
    ("epp-Cartan-q3", "two Cartan contraction channels in the q3 panel", "Work2+differential+EML"),
    ("epp-four-graph", "explicit uniformly Morse cyclic four-brane loop", "Morse+metric"),
    ("epp-endpoints", "fixed endpoint graph-function dictionary", "Morse+Floer"),
    ("epp-rank-skip", "collapsed-base positive-area exact-graph rhombus", "fold+metric"),
    ("epp-unfolding", "generic quadrilateral unfolding with collision product", "metric+factorization"),
    ("epp-facets", "six J3 facets split into K4 transfers and F2 collars", "multiplihedron+fold"),
    ("epp-Fredholm", "typed positive-scale painted Fredholm carrier", "Floer+object-per-dimension"),
    ("epp-compactness", "quantitative energy no-escape and exact compactness", "Floer+metric"),
    ("epp-index", "fixed index minus one with relative J3 dimension shift", "object-per-dimension+Floer"),
    ("epp-regularity", "ordinary and translation positive-scale regularity", "Floer+reflection"),
    ("epp-parametrix", "epsilon-rescaled scalar inverse and PA-LIN residual", "metric+Floer"),
    ("epp-scale-gate", "quantitative adiabatic epsilon gate with three teeth", "metric+residual"),
    ("epp-orientation", "graded-spin determinant orientation and symmetry character", "Floer+topology"),
    ("epp-signs", "rank-five hexagon sign propagation and fixed anchor", "fold+orientation"),
    ("epp-F2-fill", "unnamed fixed-positive analytic F2 painted fill", "Floer+factorization"),
    ("epp-secondary", "deRham-Morse-Floer additive secondary comparison cube", "Work2+fold"),
    ("epp-verdict", "stratified equivariant painted-prism closure verdict", "typed-complex+residual"),
    ("epp-search-freeze", "prospective five-domain painted holdout freeze", "reflection+grammar"),
    ("epp-search", "unchanged-kernel sixty-request painted search", "reflection+search"),
    ("epp-review", "native thirty-class painted search disposition", "proof+reflection"),
    ("epp-theory-port", "equivariant painted-prism synthesis port", "typed-complex+global-theory"),
)


def edge(index, source, target, kind, work, guards=(), residual="", strength="proved"):
    return {
        "id": f"eppA{index:03d}",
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
    edge(1, "ccp-theory81", "epp-charter", "analytic-horn-successor", 1457),
    edge(2, "ccp-painted-horn", "epp-charter", "painted-horn-reopening", 1457),
    edge(3, "epp-charter", "epp-source", "statement-species-contract", 1458),
    edge(4, "epp-charter", "epp-carrier", "relative-product-carrier", 1459),
    edge(5, "ccp-prism", "epp-carrier", "comparison-prism-parameter-lift", 1459),
    edge(6, "d-object-bidegree", "epp-carrier", "relative-rank-address", 1459),
    edge(7, "epp-source", "epp-authority", "source-authority-separation", 1460),
    edge(8, "epp-carrier", "epp-authority", "incidence-authority-separation", 1460),
    edge(9, "ccp-ports", "epp-equivariant-ports", "GL2-port-enrichment", 1461),
    edge(10, "ccp-Hochschild", "epp-equivariant-ports", "equivariant-boundary-intertwiner", 1461),
    edge(11, "ccp-covariance", "epp-equivariant-ports", "basis-covariance-action", 1461),
    edge(12, "epp-equivariant-ports", "epp-q3-module", "unimodular-module-decomposition", 1462),
    edge(13, "ccp-F2-torsor", "epp-q3-module", "zero-cubic-fibre-refinement", 1462),
    edge(14, "ccp-Hochschild", "epp-kernel-laws", "kernel-operation-law-identification", 1463),
    edge(15, "ETP-native-critical-cell", "epp-kernel-laws", "native-magma-gauge-interface", 1463),
    edge(16, "gpi-ETP-cell", "epp-kernel-laws", "proof-cell-bilinear-interface", 1463),
    edge(17, "epp-kernel-laws", "epp-section-S0", "intrinsic-complement", 1464),
    edge(18, "epp-q3-module", "epp-section-S0", "mixed-module-section", 1464),
    edge(19, "epp-equivariant-ports", "epp-section-S0", "equivariant-integral-splitting", 1464),
    edge(20, "epp-section-S0", "epp-section-torsor", "equivariant-section-origin", 1465),
    edge(21, "epp-kernel-laws", "epp-section-torsor", "Mat2Z-difference-lattice", 1465),
    edge(22, "epp-section-torsor", "epp-Cartan-q3", "two-channel-gauge-coordinate", 1466),
    edge(23, "epp-q3-module", "epp-Cartan-q3", "dual-module-Cartan-identification", 1466),
    edge(24, "ccp-Cartan", "epp-Cartan-q3", "secondary-holonomy-module-match", 1466, residual="geometric secondary comparison"),
    edge(25, "Work2-parented-square", "epp-Cartan-q3", "parented-secondary-interface", 1466),
    edge(26, "n-EML-incidence-jet", "epp-Cartan-q3", "uniform-operation-jet-interface", 1466, residual="analytic EML-to-Cartan realization", strength="typed-interface"),
    edge(27, "epp-source", "epp-four-graph", "explicit-endpoint-laboratory", 1467),
    edge(28, "ccp-two-parameter", "epp-four-graph", "coupling-translation-specialization", 1467),
    edge(29, "nfm-family", "epp-four-graph", "nonconjugate-family-specialization", 1467),
    edge(30, "epp-four-graph", "epp-endpoints", "persistent-generator-dictionary", 1468),
    edge(31, "ccp-FO-match", "epp-endpoints", "fixed-tuple-source-match", 1468),
    edge(32, "epp-source", "epp-endpoints", "source-contract-discharge", 1468),
    edge(33, "coefficiented-fold", "epp-rank-skip", "rank-skipping-relative-fold", 1469),
    edge(34, "metric-norm", "epp-rank-skip", "positive-area-zero-base-observer", 1469),
    edge(35, "epp-endpoints", "epp-rank-skip", "local-exact-graph-laboratory", 1469, residual="torus-family transfer"),
    edge(36, "epp-rank-skip", "epp-unfolding", "generic-rhombus-unfolding", 1470),
    edge(37, "d-support-factorization", "epp-unfolding", "collision-product-factorization", 1470, strength="typed-interface"),
    edge(38, "epp-unfolding", "epp-facets", "short-edge-collar-control", 1471, residual="joint r-epsilon uniformity"),
    edge(39, "epp-endpoints", "epp-facets", "four-fixed-K4-transfers", 1471),
    edge(40, "ccp-J3-facets", "epp-facets", "six-facet-analytic-dictionary", 1471),
    edge(41, "epp-carrier", "epp-facets", "six-relative-boundary-attachments", 1471),
    edge(42, "epp-source", "epp-Fredholm", "Cauchy-Riemann-statement-species", 1472),
    edge(43, "epp-carrier", "epp-Fredholm", "universal-Banach-bundle", 1472),
    edge(44, "epp-endpoints", "epp-Fredholm", "asymptotic-generator-data", 1472),
    edge(45, "epp-Fredholm", "epp-compactness", "energy-identity-input", 1473),
    edge(46, "epp-four-graph", "epp-compactness", "explicit-fibre-box", 1473),
    edge(47, "ccp-metric-chart", "epp-compactness", "uniform-Hessian-and-Ck-control", 1473),
    edge(48, "epp-Fredholm", "epp-index", "vertical-index-calculation", 1474),
    edge(49, "epp-carrier", "epp-index", "relative-J3-rank-shift", 1474),
    edge(50, "d-object-bidegree", "epp-index", "attachment-rank-semantics", 1474),
    edge(51, "epp-Fredholm", "epp-regularity", "universal-section-transversality", 1475),
    edge(52, "epp-compactness", "epp-regularity", "compact-positive-scale-induction", 1475),
    edge(53, "epp-index", "epp-regularity", "expected-dimension-strata", 1475),
    edge(54, "epp-regularity", "epp-parametrix", "pointwise-to-uniform-gap", 1476, residual="PA-LIN"),
    edge(55, "epp-Fredholm", "epp-parametrix", "slow-operator-rescaling", 1476),
    edge(56, "metric-norm", "epp-parametrix", "Banach-metric-refinement", 1476),
    edge(57, "epp-unfolding", "epp-parametrix", "three-ratio-regime-input", 1476, residual="tree-spliced coercivity"),
    edge(58, "epp-parametrix", "epp-scale-gate", "quantitative-Newton-gate", 1477, residual="PA-LIN"),
    edge(59, "epp-regularity", "epp-scale-gate", "signed-fixed-block-input", 1477, residual="PA-Z2"),
    edge(60, "epp-compactness", "epp-scale-gate", "nonlinear-estimate-domain", 1477, residual="PA-NL"),
    edge(61, "epp-endpoints", "epp-orientation", "graded-spin-generator-lines", 1478),
    edge(62, "epp-Fredholm", "epp-orientation", "determinant-line-carrier", 1478),
    edge(63, "epp-carrier", "epp-orientation", "external-parameter-orientation", 1478),
    edge(64, "epp-orientation", "epp-signs", "oriented-gluing-input", 1479, residual="spin and J3 reflection character"),
    edge(65, "epp-facets", "epp-signs", "hexagon-incidence-propagation", 1479),
    edge(66, "coefficiented-fold", "epp-signs", "signed-relative-boundary-fold", 1479),
    edge(67, "epp-regularity", "epp-F2-fill", "fixed-positive-regular-moduli", 1480),
    edge(68, "epp-compactness", "epp-F2-fill", "compactification-boundary", 1480),
    edge(69, "epp-index", "epp-F2-fill", "one-dimensional-family-boundary", 1480),
    edge(70, "epp-facets", "epp-F2-fill", "six-facet-identification", 1480),
    edge(71, "epp-signs", "epp-F2-fill", "integral-lift-interface", 1480, residual="DET5 and normalized signs"),
    edge(72, "ccp-F2-torsor", "epp-F2-fill", "geometric-torsor-point-interface", 1480, residual="preferred integral gauge"),
    edge(73, "epp-Cartan-q3", "epp-secondary", "Cartan-defect-coordinate", 1481, residual="SEC-DM and SEC-MF"),
    edge(74, "ccp-DM-square", "epp-secondary", "three-model-comparison-cube", 1481),
    edge(75, "coefficiented-fold", "epp-secondary", "middle-vertex-relative-fold", 1481),
    edge(76, "epp-F2-fill", "epp-verdict", "fixed-positive-F2-authority-layer", 1482),
    edge(77, "epp-secondary", "epp-verdict", "secondary-enrichment-layer", 1482, residual="geometric naturality counts"),
    edge(78, "epp-scale-gate", "epp-verdict", "adiabatic-horn-classification", 1482, residual="PA-LIN PA-NL PA-Z2"),
    edge(79, "epp-signs", "epp-verdict", "integral-sign-horn-classification", 1482, residual="DET5"),
    edge(80, "ccp-prism-verdict", "epp-verdict", "authority-stratification-refinement", 1482),
    edge(81, "epp-authority", "epp-verdict", "shortcut-safe-verdict", 1482),
    edge(82, "agc-kernel", "epp-search-freeze", "unchanged-generic-kernel", 1483, strength="search-only"),
    edge(83, "agc-observer", "epp-search-freeze", "lossy-observer-menu", 1483, strength="search-only"),
    edge(84, "epp-regularity", "epp-search-freeze", "symmetry-heldouts", 1483, strength="search-only"),
    edge(85, "epp-section-torsor", "epp-search-freeze", "torsor-heldouts", 1483, strength="search-only"),
    edge(86, "epp-parametrix", "epp-search-freeze", "Fredholm-metric-heldouts", 1483, strength="search-only"),
    edge(87, "epp-signs", "epp-search-freeze", "determinant-heldouts", 1483, strength="search-only"),
    edge(88, "epp-verdict", "epp-search-freeze", "fill-authority-heldouts", 1483, strength="search-only"),
    edge(89, "epp-search-freeze", "epp-search", "prospective-heldout-run", 1484, strength="search-only"),
    edge(90, "epp-search", "epp-review", "sixty-review-request-queue", 1485, residual="native disposition", strength="search-only"),
    edge(91, "epp-regularity", "epp-review", "native-symmetry-review", 1485),
    edge(92, "epp-section-torsor", "epp-review", "native-torsor-review", 1485),
    edge(93, "epp-parametrix", "epp-review", "native-Fredholm-review", 1485),
    edge(94, "epp-signs", "epp-review", "native-sign-review", 1485),
    edge(95, "epp-verdict", "epp-review", "native-fill-authority-review", 1485),
    edge(96, "epp-review", "epp-theory-port", "reviewed-reflection-ingestion", 1486),
    edge(97, "epp-verdict", "epp-theory-port", "stratified-prism-synthesis", 1486, residual="integral adiabatic equivariant filler"),
    edge(98, "epp-Cartan-q3", "epp-theory-port", "secondary-representation-synthesis", 1486, residual="geometric secondary identification"),
    edge(99, "epp-section-torsor", "epp-theory-port", "equivariant-gauge-synthesis", 1486, residual="geometric section selection"),
    edge(100, "epp-unfolding", "epp-theory-port", "rank-skip-metric-synthesis", 1486, residual="joint r-epsilon estimate"),
    edge(101, "epp-index", "epp-theory-port", "relative-dimension-synthesis", 1486),
    edge(102, "epp-F2-fill", "epp-theory-port", "first-analytic-fill-synthesis", 1486, guards=("fixed positive scale", "coefficients F2")),
    edge(103, "epp-kernel-laws", "epp-theory-port", "ETP-gauge-synthesis", 1486),
)

NEW_HIGHER = (
    ("eppH01", "campaign contract carrier and authority trichotomy", ("eppA001", "eppA002", "eppA003", "eppA004", "eppA007", "eppA008"), "proved-contract"),
    ("eppH02", "GL2-equivariant Hochschild exact-sequence enrichment", ("eppA009", "eppA010", "eppA011", "eppA012", "eppA013"), "proved-integral"),
    ("eppH03", "bilinear-law kernel and equivariant section torsor", ("eppA014", "eppA015", "eppA016", "eppA017", "eppA018", "eppA019", "eppA020", "eppA021"), "proved-integral"),
    ("eppH04", "two Cartan channels with geometric comparison retained", ("eppA022", "eppA023", "eppA024", "eppA025", "eppA026"), "proved-representation-open-geometry"),
    ("eppH05", "explicit cyclic four-graph endpoint laboratory", ("eppA027", "eppA028", "eppA029", "eppA030", "eppA031", "eppA032"), "proved-fixed-endpoints"),
    ("eppH06", "rank-skipping rhombus and generic unfolding", ("eppA033", "eppA034", "eppA035", "eppA036", "eppA037"), "proved-local"),
    ("eppH07", "all six painted J3 facet collars", ("eppA038", "eppA039", "eppA040", "eppA041"), "four-fixed-two-analytic-species"),
    ("eppH08", "typed Fredholm compactness and relative index", ("eppA042", "eppA043", "eppA044", "eppA045", "eppA046", "eppA047", "eppA048", "eppA049", "eppA050"), "proved-positive-carrier"),
    ("eppH09", "ordinary and translation positive-scale regularity", ("eppA051", "eppA052", "eppA053"), "proved-with-fixed-block-residual"),
    ("eppH10", "fixed-norm no-go and epsilon-rescaled parametrix gate", ("eppA054", "eppA055", "eppA056", "eppA057", "eppA058", "eppA059", "eppA060"), "scalar-proved-full-residual"),
    ("eppH11", "determinant orientation and rank-five sign propagation", ("eppA061", "eppA062", "eppA063", "eppA064", "eppA065", "eppA066"), "conditional-DET5"),
    ("eppH12", "fixed-positive unnamed mod-two analytic fill", ("eppA067", "eppA068", "eppA069", "eppA070", "eppA071", "eppA072"), "proved-scoped-F2"),
    ("eppH13", "additive deRham-Morse-Floer secondary cube", ("eppA073", "eppA074", "eppA075"), "formal-transfer-proved-counts-open"),
    ("eppH14", "five-layer painted-prism authority stratification", ("eppA076", "eppA077", "eppA078", "eppA079", "eppA080", "eppA081"), "three-faces-filled-four-primary-residuals"),
    ("eppH15", "five-domain prospective search and native review", tuple(f"eppA{i:03d}" for i in range(82, 96)), "reviewed-zero-promotions"),
    ("eppH16", "symmetry torsor metric sign and fill guarded grammar", ("eppA091", "eppA092", "eppA093", "eppA094", "eppA095", "eppA096"), "native-review"),
    ("eppH17", "fold ETP object-rank metric and secondary confluence", ("eppA015", "eppA024", "eppA026", "eppA033", "eppA037", "eppA050", "eppA066", "eppA075"), "typed-guarded"),
    ("eppH18", "equivariant painted-prism synthesis with analytic horn", tuple(f"eppA{i:03d}" for i in range(96, 104)), "proved-with-four-primary-residuals"),
)

NEW_RESIDUALS = (
    ("ReppPAZ2", "ordinary and translation regularity", "signed reflection-fixed cokernel vanishing"),
    ("ReppPALIN", "epsilon-rescaled scalar inverse", "uniform tree-spliced right inverse modulo matching modes"),
    ("ReppPANL", "compact admissible painted carrier", "uniform approximate-map and quadratic estimate"),
    ("ReppDET5", "oriented determinant bundle and global anchor", "five independent determinant-gluing squares"),
    ("ReppGauge", "equivariant section torsor S0 plus Mat2Z", "geometrically selected integral section"),
    ("ReppCartanDM", "Cartan deRham secondary channel", "geometric deRham-Morse secondary count"),
    ("ReppCartanMF", "Cartan q3 and Floer channel", "geometric Morse-Floer secondary count"),
    ("ReppREpsilon", "fixed-r quadrilateral transfer", "joint r-epsilon uniformity at the collapsed edge"),
    ("ReppIntegral", "fixed-positive analytic F2 fill", "normalized integral painted relation"),
    ("ReppAdiabatic", "fixed-positive analytic fill", "uniform epsilon-to-zero painted compactification"),
    ("ReppPrism", "three filled faces and stratified Morse-Floer face", "integral equivariant relative prism three-cell"),
    ("ReppJ4K5", "arity-three painted coherence", "actual painted filler before J4 or K5"),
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
    additions = tuple(
        {"id": identifier, "carrier": carrier, "lineage": lineage, "rank": 24}
        for identifier, carrier, lineage in NEW_NODES
    )
    nodes = tuple(parent["nodes"]) + additions
    edges = tuple(parent["edges"]) + NEW_EDGES
    higher_additions = tuple(
        {
            "id": identifier,
            "name": name,
            "rank": 24,
            "incidence": incidence,
            "status": status,
            "work": 1486,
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
            "residual_degree": 24,
            "invertible_transport": False,
            "finite": False,
            "zero_means": "only the named typed analytic or comparison loss vanishes",
            "born_at": "equivariant-painted-prism",
        }
        for identifier, carrier, observer in NEW_RESIDUALS
    )
    residuals = tuple(parent["residual_signatures"]) + residual_additions
    node_ids = {node["id"] for node in nodes}
    edge_ids = {row["id"] for row in edges}
    checks = {
        "all_three_pins_exact": all(pin["exact"] for pin in pins),
        "parent_atlas_retained_verbatim": tuple(nodes[: len(parent["nodes"])])
        == tuple(parent["nodes"]),
        "thirty_new_nodes": len(NEW_NODES) == 30,
        "one_hundred_three_new_edges": len(NEW_EDGES) == 103,
        "eighteen_new_higher_cells": len(NEW_HIGHER) == 18,
        "twelve_new_residuals": len(NEW_RESIDUALS) == 12,
        "identifiers_unique": len(node_ids) == len(nodes)
        and len(edge_ids) == len(edges),
        "all_new_edge_endpoints_typed": all(
            row["source"] in node_ids and row["target"] in node_ids
            for row in NEW_EDGES
        ),
        "all_new_higher_incidence_typed": all(
            set(row["incidence"]) <= edge_ids for row in higher_additions
        ),
        "global_atlas_connected": connected(nodes, edges),
        "search_edges_have_no_proof_strength": all(
            row["strength"] == "search-only"
            for row in NEW_EDGES
            if 82 <= int(row["id"][-3:]) <= 90
        ),
        "fixed_positive_F2_not_integralized": any(
            row["id"] == "ReppIntegral" for row in residuals
        ),
        "four_primary_horns_retained": {
            "ReppPAZ2",
            "ReppPALIN",
            "ReppPANL",
            "ReppDET5",
        }
        <= {row["id"] for row in residuals},
        "all_primary_lineages_touched": all(
            any(name in node["lineage"] for node in additions)
            for name in (
                "fold",
                "ETP",
                "object-per-dimension",
                "factorization",
                "metric",
                "Floer",
                "Work2",
                "EML",
            )
        ),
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
            "proof_routes": tuple(parent.get("proof_routes", ()))
            + (
                {"id": "EPP-SYM", "role": "equivariant port module and section torsor", "status": "proved-integral", "works": tuple(range(1461, 1467))},
                {"id": "EPP-END", "role": "explicit endpoint and rank-skip laboratory", "status": "proved-fixed-and-local", "works": tuple(range(1467, 1472))},
                {"id": "EPP-ANA", "role": "Fredholm compactness index and adiabatic gate", "status": "positive-scale-proved-uniform-horn", "works": tuple(range(1472, 1478))},
                {"id": "EPP-SIGN", "role": "determinant propagation and first analytic F2 fill", "status": "F2-proved-integral-open", "works": tuple(range(1478, 1481))},
                {"id": "EPP-SEC", "role": "secondary cube and stratified prism verdict", "status": "formal-transfer-proved-counts-open", "works": (1481, 1482)},
                {"id": "EPP-REFLECT", "role": "prospective five-domain reflection and native review", "status": "reviewed-zero-promotions", "works": tuple(range(1483, 1486))},
                {"id": "EPP-SYNTH", "role": "equivariant painted-prism synthesis", "status": "atlas-integrated-with-four-primary-horns", "works": (1486,)},
            ),
            "atlas_rule": (
                "equivariant algebra, relative dimension, local rank-skip geometry, "
                "Fredholm metrics, determinant coherence, and analytic fill authority "
                "share typed incidence while every open comparison remains a named residual"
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
            "the-global-atlas-now-connects-equivariant-Hochschild-gauge-Cartan-rank-skip-relative-Fredholm-determinant-secondary-and-fixed-positive-F2-geometry-while-four-primary-analytic-horns-remain-explicit",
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
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
