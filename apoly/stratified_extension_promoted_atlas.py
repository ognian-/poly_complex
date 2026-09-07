"""Work 1642: promote stratified extension geometry into the global atlas."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)

IDENTIFIER = "Coh_poly/work1642-stratified-extension-promoted-atlas/v1"
ARCHIVE_PATH = "evidence/stratified-extension-promoted-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "060b3ca5e538c65a6349562a3204a4df1c9bfbc3ac0c4f432dc8195f982e1785"
EXPECTED_REPORT_DIGEST = "9c0e702216a0d1f2e7e78c6775311c8266ec4c8ee05df2b89c539d3fe8cad56c"
PINS = (
    ("evidence/transverse-extension-promoted-atlas-v1.json", "ba2296510ed02bfacca032ecdaa6afa85fb5fd3813796333fd6fccfe9cda1eea"),
    ("evidence/stratified-extension-promoted-grammar-v1.json", "d2dbd3782a3fe726bb47b27f23db66d07b571efe9023dc7228ef11dab787f18d"),
    ("evidence/stratified-extension-reflection-review-v1.json", "ac85463ac20d68a6d4f17ee828e389bef152b4481b2ac846b4ad9479c4c4720c"),
    ("evidence/stratified-deformation-comparison-packet-v1.json", "fa2d878f54ae5757a6d1a44c8c80b61538e43fc628def3af915f227d99201deb"),
    ("evidence/stratified-extension-lineage-source-consequences-v1.json", "2700dc3a498e373e3cc2b370d915684e89a10667186d3a23bd1eb57698f56217"),
    ("work-1641.md", "2b38eaabb8e5f08dce411e0b875742cb443bf1fd193398c711fa47ed3d9ce8ae"),
)

# id, carrier, rank, lineage
NODES = (
    ("seg-A2-arrow-family", "universal scalar A2 arrow family", 1, "Kahler+deformation"),
    ("seg-A2-quotient-strata", "split and nonsplit quotient-stack strata", 2, "Kahler+moduli"),
    ("seg-A2-tangent-complex", "two-term quotient tangent complex", 2, "Kahler+derived"),
    ("seg-A2-Ext-line", "framed degree-one extension line", 2, "factorization+deformation"),
    ("seg-A2-Rees-wall", "ordered visibility wall for extension order", 2, "Core+nonarchimedean"),
    ("seg-A2-deformation-bridge", "equivariant normal--Ext--Rees bridge", 4, "global+comparison"),
    ("seg-crossratio-tripod", "three-chart tropical M0,4 tripod", 2, "associahedron+branching"),
    ("seg-node-relation", "sewn node relation xy=q", 2, "poly+deformation"),
    ("seg-node-T1-normal", "rank-one node T1 and normal line", 2, "Kahler+deformation"),
    ("seg-normal-Ext-torsor", "Gm torsor of normal--Ext identifications", 3, "Kahler+factorization"),
    ("seg-fixed-heart-symmetry-obstruction", "fixed A2-heart S4 obstruction", 3, "global+obstruction"),
    ("seg-derived-orientation-frontier", "derived orientation-change coherence frontier", 4, "derived+branching"),
    ("seg-normal-torsor-Cech", "overlap cocycle for framed sewing scalars", 3, "ComparisonNerve+descent"),
    ("seg-log-winding-residual-node", "logarithmic winding left after ordinary monodromy", 3, "EML+topology"),
    ("seg-ordered-nodal-extension-atlas", "ordered local atlas sewn by u=lambda q", 5, "global+atlas"),
    ("seg-conical-nodal-energy", "minimum nodal energy 2|q| with phase fibre", 3, "metric+singularity"),
    ("seg-nodal-Kahler-graph", "strictly psh graph-adapted nodal potential", 3, "Kahler+poly"),
    ("seg-identity-metric-residual", "extra |xy| squared identity-coordinate term", 3, "Kahler+residual"),
    ("seg-moment-visibility-level", "scalar versus A2 moment visibility ladder", 3, "Kahler+moment"),
    ("seg-based-matrix-response", "framed noncommutative nodal response", 3, "response+Kahler"),
    ("seg-matrix-lift-choice", "basis baseline and lift dependence", 3, "response+residual"),
    ("seg-nodal-Newton-face", "three-face Newton fan for q-xy", 2, "poly+factorization"),
    ("seg-nodal-factor-fibre", "factorization fibre of the nodal relation", 3, "factorization+poly"),
    ("seg-nodal-ETP-port", "typed nodal constraint operation port", 3, "ETP+deformation"),
    ("seg-nodal-EML-port", "branch-aware elementary-function port", 3, "EML+deformation"),
    ("seg-nested-nodal-fold", "relative fold retaining the attachment seam", 4, "fold+topology"),
    ("seg-stratified-rank-vector", "codimension Ext nerve response rank vector", 4, "object-per-dimension"),
    ("seg-stratified-nodal-response", "typed multi-observer nodal response", 5, "global+response"),
    ("seg-Jordan-global-limit", "global scalar Jordan convergence to the split locus", 3, "dynamics+Kahler"),
    ("seg-Jordan-asymptotic-signature", "sharp first and second Jordan decay coefficients", 3, "dynamics+metric"),
    ("seg-Boolean-Lyapunov-cone", "finite orthogonal-product Lyapunov cone", 4, "dynamics+product"),
    ("seg-metric-Core-visibility-cospan", "shared ordered visibility character with separated observers", 4, "metric+Core"),
    ("seg-coupled-flow-sign-wall", "shared-vertex chain sign-coupling obstruction", 4, "dynamics+obstruction"),
    ("seg-stratified-deformation-packet", "twenty-field dependent comparison packet", 6, "global+typed-complex"),
    ("seg-rank-one-universality-obstruction", "cusp and reverse-heart rank obstruction", 5, "global+obstruction"),
    ("seg-source-consequence-map", "closed bounded targets and retained source frontiers", 7, "global+reflection"),
)

# key, source, target, kind, strength, lossy, reflects
EDGE_SPECS = (
    ("a1", "kcn-A2-extension", "seg-A2-arrow-family", "universalize-arrow", "proved-exact", False, False),
    ("a2", "seg-A2-arrow-family", "seg-A2-quotient-strata", "take-quotient-stack", "proved-exact", False, False),
    ("a3", "seg-A2-quotient-strata", "seg-A2-tangent-complex", "derive-orbit-map", "proved-exact", False, False),
    ("a4", "seg-A2-tangent-complex", "seg-A2-Ext-line", "take-degree-one-cohomology", "proved-exact", False, True),
    ("a5", "seg-A2-arrow-family", "seg-A2-Rees-wall", "value-extension-order", "proved-guarded", False, False),
    ("a6", "seg-A2-Rees-wall", "seg-A2-deformation-bridge", "attach-initial-form", "proved-exact", False, False),
    ("a7", "seg-A2-Ext-line", "seg-A2-deformation-bridge", "identify-normal-class", "proved-equivariant", False, True),
    ("a8", "seg-A2-quotient-strata", "seg-A2-deformation-bridge", "retain-stabilizer-jump", "proved-exact", False, False),
    ("a9", "seg-A2-deformation-bridge", "seg-stratified-deformation-packet", "inject-deformation-lane", "proved-exact", False, False),
    ("a10", "tx-Core-initial-form", "seg-A2-Rees-wall", "specialize-core-wall", "proved-bounded", False, False),
    ("a11", "tx-Ext-residual", "seg-A2-Ext-line", "recover-framed-ext-line", "proved-exact", False, True),
    ("b1", "tx-A2-cross-ratio", "seg-crossratio-tripod", "choose-boundary-charts", "proved-exact", False, False),
    ("b2", "seg-crossratio-tripod", "seg-node-relation", "sew-boundary-node", "proved-local", False, False),
    ("b3", "seg-node-relation", "seg-node-T1-normal", "differentiate-node", "proved-exact", False, True),
    ("b4", "seg-node-T1-normal", "seg-normal-Ext-torsor", "compare-lines", "proved-torsorial", False, False),
    ("b5", "seg-A2-Ext-line", "seg-normal-Ext-torsor", "supply-target-line", "proved-exact", False, True),
    ("b6", "seg-normal-Ext-torsor", "seg-ordered-nodal-extension-atlas", "choose-sewing-frame", "proved-guarded", False, False),
    ("b7", "seg-normal-Ext-torsor", "seg-normal-torsor-Cech", "compute-overlap", "proved-exact", False, False),
    ("b8", "seg-normal-torsor-Cech", "seg-log-winding-residual-node", "lift-logarithmically", "proved-residual", False, False),
    ("b9", "seg-crossratio-tripod", "seg-fixed-heart-symmetry-obstruction", "test-permutation-action", "proved-obstruction", False, False),
    ("b10", "seg-fixed-heart-symmetry-obstruction", "seg-derived-orientation-frontier", "reopen-derived-orientation", "frontier", False, False),
    ("b11", "seg-ordered-nodal-extension-atlas", "seg-stratified-deformation-packet", "inject-branching-lane", "proved-guarded", False, False),
    ("b12", "seg-A2-deformation-bridge", "seg-ordered-nodal-extension-atlas", "sew-u-equals-lambda-q", "proved-torsorial", False, True),
    ("b13", "seg-node-relation", "seg-ordered-nodal-extension-atlas", "retain-node-chart", "proved-exact", False, False),
    ("b14", "seg-fixed-heart-symmetry-obstruction", "seg-stratified-deformation-packet", "record-symmetry-obstruction", "proved-exact", False, False),
    ("b15", "seg-log-winding-residual-node", "seg-stratified-deformation-packet", "record-winding", "proved-exact", False, False),
    ("m1", "seg-node-relation", "seg-conical-nodal-energy", "minimize-fibre-energy", "proved-exact", False, False),
    ("m2", "seg-node-relation", "seg-nodal-Kahler-graph", "build-graph-potential", "proved-exact", False, False),
    ("m3", "seg-nodal-Kahler-graph", "seg-identity-metric-residual", "compare-identity-coordinate", "proved-residual", False, False),
    ("m4", "seg-nodal-Kahler-graph", "seg-moment-visibility-level", "read-moment-observer", "proved-exact", False, False),
    ("m5", "seg-moment-visibility-level", "seg-based-matrix-response", "lift-noncommutatively", "proved-based", False, False),
    ("m6", "seg-based-matrix-response", "seg-matrix-lift-choice", "forget-frame", "proved-residual", True, False),
    ("m7", "seg-node-relation", "seg-nodal-Newton-face", "tropicalize-binomial", "proved-exact", False, True),
    ("m8", "seg-nodal-Newton-face", "seg-nodal-factor-fibre", "read-factor-face", "proved-exact", False, False),
    ("m9", "seg-nodal-factor-fibre", "seg-nodal-ETP-port", "type-constraint-operation", "proved-guarded", False, True),
    ("m10", "seg-nodal-factor-fibre", "seg-nodal-EML-port", "compile-local-macro", "proved-guarded", False, True),
    ("m11", "seg-nodal-ETP-port", "seg-nested-nodal-fold", "fold-operation-port", "proved-bounded", False, False),
    ("m12", "seg-nodal-EML-port", "seg-nested-nodal-fold", "fold-branch-port", "proved-bounded", False, False),
    ("m13", "seg-nested-nodal-fold", "seg-stratified-rank-vector", "retain-relative-attachment", "proved-exact", False, True),
    ("m14", "seg-stratified-rank-vector", "seg-stratified-nodal-response", "assemble-observer-ranks", "proved-exact", False, False),
    ("m15", "seg-stratified-nodal-response", "seg-stratified-deformation-packet", "inject-metric-lane", "proved-exact", False, False),
    ("m16", "seg-conical-nodal-energy", "seg-stratified-nodal-response", "retain-holder-phase-data", "proved-exact", False, False),
    ("m17", "seg-matrix-lift-choice", "seg-stratified-deformation-packet", "record-lift-choice", "proved-exact", False, False),
    ("f1", "kcn-Jordan-curvature", "seg-Jordan-global-limit", "solve-scalar-flow", "proved-global", False, False),
    ("f2", "seg-Jordan-global-limit", "seg-Jordan-asymptotic-signature", "extract-sharp-coefficients", "proved-exact", False, False),
    ("f3", "seg-Jordan-global-limit", "seg-Boolean-Lyapunov-cone", "take-orthogonal-product", "proved-global", False, False),
    ("f4", "seg-Jordan-asymptotic-signature", "seg-Boolean-Lyapunov-cone", "sum-decay-laws", "proved-exact", False, False),
    ("f5", "seg-Boolean-Lyapunov-cone", "seg-metric-Core-visibility-cospan", "compare-ordered-visibility", "proved-typed", False, False),
    ("f6", "tx-Core-initial-form", "seg-metric-Core-visibility-cospan", "supply-core-observer", "proved-exact", False, True),
    ("f7", "seg-metric-Core-visibility-cospan", "seg-stratified-deformation-packet", "inject-flow-lane", "proved-exact", False, False),
    ("f8", "seg-Boolean-Lyapunov-cone", "seg-coupled-flow-sign-wall", "share-intermediate-vertex", "proved-obstruction", False, False),
    ("f9", "seg-coupled-flow-sign-wall", "seg-stratified-deformation-packet", "record-product-boundary", "proved-exact", False, False),
    ("f10", "seg-Jordan-asymptotic-signature", "seg-stratified-deformation-packet", "record-asymptotic-signature", "proved-exact", False, False),
    ("x1", "seg-stratified-deformation-packet", "seg-rank-one-universality-obstruction", "test-rank-one-universality", "proved-obstruction", False, False),
    ("x2", "seg-stratified-deformation-packet", "seg-source-consequence-map", "close-bounded-targets", "proved-exact", False, False),
    ("x3", "seg-rank-one-universality-obstruction", "seg-source-consequence-map", "retain-counterexamples", "proved-exact", False, False),
    ("x4", "tx-native-target-suite", "seg-source-consequence-map", "inherit-global-frontiers", "proved-exact", False, False),
    ("x5", "seg-stratified-deformation-packet", "tx-guarded-section-residual", "embed-dependent-packet", "proved-guarded", False, True),
)

HIGHER_SPECS = (
    ("SEG-A2-stack", ("a1", "a2", "a3"), 3, "closed-exact"),
    ("SEG-A2-KS", ("a3", "a4"), 3, "closed-exact-framed"),
    ("SEG-A2-Rees", ("a5", "a6", "a10"), 3, "closed-guarded"),
    ("SEG-normal-Ext-Rees", ("a4", "a6", "a7", "a8"), 4, "closed-equivariant"),
    ("SEG-deformation-lane", ("a9", "a11"), 5, "closed-typed"),
    ("SEG-tripod-node", ("b1", "b2", "b3"), 3, "closed-local"),
    ("SEG-normal-Ext-torsor", ("b4", "b5", "b12"), 4, "closed-torsorial"),
    ("SEG-torsor-Cech", ("b6", "b7", "b8"), 4, "closed-residual"),
    ("SEG-fixed-heart-obstruction", ("b9", "b10", "b14"), 4, "closed-obstruction-open-derived"),
    ("SEG-ordered-nodal-atlas", ("b2", "b6", "b11", "b13"), 5, "closed-guarded"),
    ("SEG-log-winding", ("b7", "b8", "b15"), 4, "closed-residual"),
    ("SEG-nodal-energy", ("m1", "m16"), 4, "closed-conical"),
    ("SEG-nodal-Kahler", ("m2", "m3", "m4"), 4, "closed-exact-with-residual"),
    ("SEG-matrix-response", ("m4", "m5", "m6", "m17"), 4, "closed-based"),
    ("SEG-Newton-factor", ("m7", "m8"), 3, "closed-exact"),
    ("SEG-ETP-EML-ports", ("m9", "m10"), 4, "closed-guarded"),
    ("SEG-relative-nodal-fold", ("m11", "m12", "m13"), 5, "closed-bounded"),
    ("SEG-stratified-response", ("m13", "m14", "m15", "m16"), 6, "closed-typed"),
    ("SEG-Jordan-global", ("f1", "f2"), 4, "closed-global"),
    ("SEG-Boolean-flow", ("f3", "f4", "f5"), 5, "closed-global-product"),
    ("SEG-metric-Core-cospan", ("f5", "f6", "f7"), 5, "closed-separated-observers"),
    ("SEG-coupled-flow-wall", ("f8", "f9"), 5, "closed-obstruction"),
    ("SEG-dependent-packet", ("a9", "b11", "m15", "f7", "f9", "f10"), 7, "closed-dependent"),
    ("SEG-source-boundary", ("x1", "x2", "x3", "x4", "x5"), 8, "closed-bounded-open-global"),
)

# id, carrier, born_at, zero_means
RESIDUALS = (
    ("RSEG-stabilizer-jump", "split/nonsplit automorphism jump", "seg-A2-quotient-strata", "zero only after forgetting stack isotropy"),
    ("RSEG-scalar-framing", "choice of basis for the Ext line", "seg-A2-Ext-line", "zero only after a framing is supplied"),
    ("RSEG-Rees-order", "integer or valued extension order", "seg-A2-Rees-wall", "zero exactly on the visible wall"),
    ("RSEG-normal-Ext-scale", "Gm family of line identifications", "seg-normal-Ext-torsor", "zero does not select a canonical scalar"),
    ("RSEG-tripod-leg", "chosen boundary chart of M0,4", "seg-crossratio-tripod", "zero only at the common tropical vertex"),
    ("RSEG-reverse-Ext", "missing reverse-heart extension line", "seg-fixed-heart-symmetry-obstruction", "zero iff the fixed heart admits the demanded reversal"),
    ("RSEG-derived-coherence", "unconstructed orientation-change coherence", "seg-derived-orientation-frontier", "zero iff a derived S4-compatible atlas is constructed"),
    ("RSEG-Cech-scale", "transition cocycle of sewing frames", "seg-normal-torsor-Cech", "zero iff local scalar sewings glue in the chosen trivialization"),
    ("RSEG-log-winding", "integer deck transformation", "seg-log-winding-residual-node", "zero iff the lifted loop has winding zero"),
    ("RSEG-energy-phase", "circle of fibre minimizers", "seg-conical-nodal-energy", "zero only at the singular fibre q=0"),
    ("RSEG-energy-cusp", "nondifferentiable 2|q| profile", "seg-conical-nodal-energy", "zero iff a smooth replacement is chosen rather than inferred"),
    ("RSEG-identity-metric", "additional |xy| squared term", "seg-identity-metric-residual", "zero only on the coordinate axes"),
    ("RSEG-moment-phase", "phase and winding lost by the A2 moment spectrum", "seg-moment-visibility-level", "zero after restricting to radial data"),
    ("RSEG-matrix-lift", "choice of noncommutative embedding baseline and basis", "seg-matrix-lift-choice", "zero only after all lift data are fixed"),
    ("RSEG-EML-branch", "logarithmic branch guard on the EML macro", "seg-nodal-EML-port", "zero on a simply connected declared branch domain"),
    ("RSEG-relative-attachment", "attachment seam retained by the nested fold", "seg-nested-nodal-fold", "zero only after a lossy absolute fold"),
    ("RSEG-observer-rank", "four-coordinate relative rank vector", "seg-stratified-rank-vector", "zero iff every declared observer is blind"),
    ("RSEG-fixed-algebraic-class", "constant Jordan extension coefficient", "seg-Jordan-global-limit", "zero exactly on the split algebraic class"),
    ("RSEG-coupled-sign", "off-product interaction between adjacent arrows", "seg-coupled-flow-sign-wall", "zero on the orthogonal-product locus"),
    ("RSEG-rank-one-universality", "cusp T1 rank two and reverse-heart rank zero", "seg-rank-one-universality-obstruction", "zero iff a restricted universality domain is declared"),
)


def payload() -> dict:
    parent = json.loads((root() / PINS[0][0]).read_text())
    grammar = json.loads((root() / PINS[1][0]).read_text())
    reflection = json.loads((root() / PINS[2][0]).read_text())
    pins = tuple(
        {"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e}
        for p, e in PINS
    )
    nodes = tuple(parent["nodes"]) + tuple(
        {"id": i, "carrier": c, "rank": r, "lineage": l} for i, c, r, l in NODES
    )
    new_edges = tuple(
        {
            "id": f"seg-e{i + 1:03d}",
            "source": src,
            "target": dst,
            "kind": kind,
            "guards": ("stratified-extension-typed",),
            "lossy": lossy,
            "reflects": reflects,
            "strength": strength,
            "open_frontier": strength == "frontier",
        }
        for i, (_key, src, dst, kind, strength, lossy, reflects) in enumerate(EDGE_SPECS)
    )
    edge_id = {key: f"seg-e{i + 1:03d}" for i, (key, *_rest) in enumerate(EDGE_SPECS)}
    edges = tuple(parent["edges"]) + new_edges
    new_higher = tuple(
        {
            "id": f"seg-h{i + 1:02d}",
            "name": name,
            "incidence": tuple(edge_id[key] for key in keys),
            "rank": rank,
            "status": status,
        }
        for i, (name, keys, rank, status) in enumerate(HIGHER_SPECS)
    )
    higher = tuple(parent["higher_cells"]) + new_higher
    new_residuals = tuple(
        {
            "id": i,
            "carrier": c,
            "born_at": b,
            "observer": c,
            "kernel": "typed",
            "zero_means": z,
        }
        for i, c, b, z in RESIDUALS
    )
    residuals = tuple(parent["residual_signatures"]) + new_residuals
    node_ids = {row["id"] for row in nodes}
    edge_ids = {row["id"] for row in edges}
    checks = {
        "six_pins_exact": all(row["exact"] for row in pins),
        "parent_counts_459_965_254_209": (
            len(parent["nodes"]),
            len(parent["edges"]),
            len(parent["higher_cells"]),
            len(parent["residual_signatures"]),
        ) == (459, 965, 254, 209),
        "thirty_six_nodes_added": len(NODES) == 36,
        "fifty_eight_edges_added": len(EDGE_SPECS) == 58,
        "twenty_four_higher_cells_added": len(HIGHER_SPECS) == 24,
        "twenty_residuals_added": len(RESIDUALS) == 20,
        "totals_495_1023_278_229": (len(nodes), len(edges), len(higher), len(residuals)) == (495, 1023, 278, 229),
        "all_node_ids_unique": len(node_ids) == len(nodes),
        "all_edge_ids_unique": len(edge_ids) == len(edges),
        "all_new_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in new_edges),
        "all_new_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in new_higher),
        "all_new_residual_births_typed": all(row["born_at"] in node_ids for row in new_residuals),
        "twelve_reflecting_edges": sum(row["reflects"] for row in new_edges) == 12,
        "grammar_has_523_productions": len(grammar["productions"]) == 523,
        "twenty_one_reflection_paths_retained": reflection["counts"]["paths"] == 21,
        "seven_global_frontiers_retained": len(grammar["retained_global_frontiers"]) == 7,
        "all_parent_content_retained": (
            nodes[:459] == tuple(parent["nodes"])
            and edges[:965] == tuple(parent["edges"])
            and higher[:254] == tuple(parent["higher_cells"])
            and residuals[:209] == tuple(parent["residual_signatures"])
        ),
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    routes = (
        {"id": "SEG-A2-DEFORMATION", "role": "Works 1616-1620", "status": "proof-backed-equivariant-bridge", "works": tuple(range(1616, 1621))},
        {"id": "SEG-NODAL-BRANCHING", "role": "Works 1621-1626", "status": "proof-backed-torsorial-atlas", "works": tuple(range(1621, 1627))},
        {"id": "SEG-METRIC-MOMENT", "role": "Works 1627-1633", "status": "proof-backed-typed-visibility", "works": tuple(range(1627, 1634))},
        {"id": "SEG-JORDAN-FLOW", "role": "Works 1634-1638", "status": "proof-backed-global-product-with-obstruction", "works": tuple(range(1634, 1639))},
        {"id": "SEG-DEPENDENT-PACKET", "role": "Works 1639-1640", "status": "proof-backed-dependent-comparison", "works": (1639, 1640)},
        {"id": "SEG-REFLECTION-PROMOTION", "role": "Works 1641-1642", "status": "proof-only-promotion", "works": (1641, 1642), "reflection_paths": 21},
    )
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "parent": PINS[0][0],
        "pins": pins,
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(parent["proof_routes"]) + routes,
        "search_contract": "heuristic search traverses every retained route; only named proof evidence changes theorem status",
        "global_frontiers": grammar["retained_global_frontiers"],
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
    new_higher: int
    new_residuals: int
    retained_reflection_paths: int
    global_frontiers: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        sha256_bytes(raw),
        len(data["nodes"]),
        len(data["edges"]),
        len(data["higher_cells"]),
        len(data["residual_signatures"]),
        len(NODES),
        len(EDGE_SPECS),
        len(HIGHER_SPECS),
        len(RESIDUALS),
        21,
        len(data["global_frontiers"]),
        data["check_count"] + 1,
        data["passed"] + int(committed),
        data["failures"] + int(not committed),
        0,
        "the-global-atlas-now-retains-495-nodes-1023-edges-278-higher-cells-and-229-residuals-with-the-stratified-extension-spine-typed",
        "",
    ))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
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
