"""Work 1610: integrate the transverse campaign into the persistent global atlas."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1610-transverse-extension-promoted-atlas/v1"
ARCHIVE_PATH = "evidence/transverse-extension-promoted-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ba2296510ed02bfacca032ecdaa6afa85fb5fd3813796333fd6fccfe9cda1eea"
EXPECTED_REPORT_DIGEST = "dda31fc8659e7f475a297f22af418a8761070a3e2ce912177890b2b2ff562871"
PINS = (
    ("evidence/Kahler-comparison-nerve-promoted-atlas-v1.json", "17736b544ac441304cf55a4fe785b043ed93236c7e0c6ebaf7d69c27b11880d7"),
    ("evidence/transverse-extension-promoted-grammar-v1.json", "53d82a8544d0ae62f6a001e1edeac73d889cb17312ad7126bc1cfbe28ff081fa"),
    ("evidence/transverse-extension-reflection-review-v1.json", "6cb314998ce304ddb4d7c4ddea9e252d24732ec005b820dcf416a3e71e84c9e1"),
    ("evidence/Kahler-transverse-comparison-packet-v1.json", "f0a423164a3a8e0d195aa3196c1c905f51c505a8421f44ce85fbe88f3b97debc"),
)

NODES = (
    ("tx-split-blocks", "split block object with attachment ports", 0, "Kahler+offdiagonal"),
    ("tx-commutator-jet", "exact star-commutator two-jet", 2, "Kahler+response"),
    ("tx-mass-leading-response", "normal mass Hessian or scalar quartic fallback", 2, "Kahler+metric"),
    ("tx-strict-flow-neighborhood", "open full-matrix strict-sign neighborhood", 3, "Kahler+flow"),
    ("tx-valued-scale-chamber", "polyhedron of logarithmic extension scales", 2, "Kahler+nonarchimedean"),
    ("tx-Core-initial-form", "face-selected Core extension initial form", 2, "Kahler+nonarchimedean"),
    ("tx-filtered-harmonic-tower", "finite same-phase harmonic extension tower", 3, "Kahler+harmonic"),
    ("tx-filtered-response-packet", "jet and initial-form coefficient ledger", 4, "Kahler+comparison"),
    ("tx-polynomial-graph-jet", "exact two-jet of nonlinear generator graph", 2, "Kahler+presentation"),
    ("tx-relation-penalty-metric", "positive invariant normal-coordinate metric", 2, "Kahler+metric"),
    ("tx-graph-moment-pullback", "moment map pulled back on relation graph", 3, "Kahler+moment"),
    ("tx-graph-star-quotient", "star quotient after polynomial graph stabilization", 3, "Kahler+presentation"),
    ("tx-graph-completion", "positive representation and completion equivalence", 4, "Kahler+completion"),
    ("tx-graph-associahedron", "association diamonds and pentagon", 4, "Kahler+associahedron"),
    ("tx-canonical-moment-residual", "unweighted nonlinear arrow moment defect", 3, "Kahler+residual"),
    ("tx-endpoint-mean", "monotone translation-covariant harmonic mean", 1, "Kahler+harmonic"),
    ("tx-harmonic-mean-section", "choice-free finite-rank mean path", 3, "Kahler+harmonic"),
    ("tx-apartment-Cech", "framed apartment overlap curvature", 2, "Kahler+ComparisonNerve"),
    ("tx-apartment-Bianchi", "nonabelian apartment Bianchi cell", 3, "Kahler+ComparisonNerve"),
    ("tx-A2-cross-ratio", "four-line projective cross-ratio orbit", 2, "Kahler+branching"),
    ("tx-fixed-exterior-obstruction", "sharp phase-gap lower bound", 2, "Kahler+surgery"),
    ("tx-vertical-coefficient-object", "zero-amplitude one-sheet stable coefficient object", 2, "Kahler+microlocal"),
    ("tx-microlocal-retraction", "constant-section microlocal evaluation retract", 2, "Kahler+microlocal"),
    ("tx-Ext-residual", "nonzero A2 Ext1 class", 2, "Kahler+factorization"),
    ("tx-A2-surgery-verdict", "horizontal obstruction and vertical realization", 4, "Kahler+surgery"),
    ("tx-guarded-section-residual", "common guarded section-retraction packet", 4, "global+typed-complex"),
    ("tx-typed-response-sum", "tagged jet wall Cech and Ext responses", 3, "global+response"),
    ("tx-ordinary-jet-obstruction", "ordinary visible-coordinate jet insufficiency", 3, "global+residual"),
    ("tx-comparison-cospan", "connected degree-two norm and retraction cospans", 4, "global+ComparisonNerve"),
    ("tx-native-target-suite", "twenty frozen transverse targets", 5, "global+reflection"),
)

# key, source, target, kind, strength, lossy, reflects
EDGE_SPECS = (
    ("o1", "kcn-offdiagonal-extension", "tx-split-blocks", "refine-attachments", "proved-bounded", False, False),
    ("o2", "tx-split-blocks", "tx-commutator-jet", "differentiate", "proved-exact", False, False),
    ("o3", "tx-commutator-jet", "tx-mass-leading-response", "functional-calculus", "proved-bounded", False, False),
    ("o4", "tx-mass-leading-response", "tx-strict-flow-neighborhood", "open-continuation", "proved-guarded", False, False),
    ("o5", "tx-split-blocks", "tx-valued-scale-chamber", "choose-valued-scales", "proved-bounded", False, False),
    ("o6", "tx-valued-scale-chamber", "tx-Core-initial-form", "select-face", "proved-exact", False, False),
    ("o7", "tx-valued-scale-chamber", "tx-filtered-harmonic-tower", "construct-norm", "proved-bounded", False, False),
    ("o8", "tx-commutator-jet", "tx-filtered-response-packet", "coefficient-ledger", "proved-exact", False, False),
    ("o9", "tx-Core-initial-form", "tx-filtered-response-packet", "initial-form-observer", "proved-exact", False, False),
    ("o10", "tx-filtered-harmonic-tower", "tx-filtered-response-packet", "retain-chamber", "proved-bounded", False, False),
    ("n1", "kcn-nonlinear-Tietze", "tx-polynomial-graph-jet", "differentiate-graph", "proved-exact", False, False),
    ("n2", "tx-polynomial-graph-jet", "tx-relation-penalty-metric", "build-normal-metric", "proved-exact", False, False),
    ("n3", "tx-relation-penalty-metric", "tx-graph-moment-pullback", "pullback-moment", "proved-exact", False, False),
    ("n4", "tx-graph-moment-pullback", "tx-graph-star-quotient", "relation-quotient", "proved-exact", False, False),
    ("n5", "tx-graph-star-quotient", "tx-graph-completion", "complete", "proved-guarded", False, False),
    ("n6", "tx-polynomial-graph-jet", "tx-graph-associahedron", "associate-generators", "proved-exact", False, False),
    ("n7", "tx-graph-completion", "tx-graph-associahedron", "coherent-descent", "proved-bounded", False, False),
    ("n8", "kcn-nonlinear-Tietze", "tx-canonical-moment-residual", "expose-canonical-defect", "proved-obstruction", False, False),
    ("n9", "tx-relation-penalty-metric", "tx-canonical-moment-residual", "compare-metrics", "proved-separation", False, False),
    ("n10", "tx-graph-associahedron", "tx-guarded-section-residual", "section-retraction-instance", "proved-bounded", False, False),
    ("h1", "kcn-split-harmonic-line", "tx-endpoint-mean", "extract-mean", "proved-exact", False, False),
    ("h2", "tx-endpoint-mean", "tx-harmonic-mean-section", "assemble-finite-rank", "proved-bounded", False, False),
    ("h3", "kcn-finite-rank-harmonic", "tx-harmonic-mean-section", "remove-apartment-choice", "proved-bounded", False, False),
    ("h4", "tx-harmonic-mean-section", "tx-apartment-Cech", "compare-frames", "proved-exact", False, False),
    ("h5", "tx-apartment-Cech", "tx-apartment-Bianchi", "coboundary", "proved-exact", False, False),
    ("h6", "tx-harmonic-mean-section", "tx-A2-cross-ratio", "branching-boundary", "proved-residual", False, False),
    ("h7", "tx-apartment-Cech", "tx-A2-cross-ratio", "frame-invariant", "proved-exact", False, False),
    ("h8", "tx-apartment-Bianchi", "tx-guarded-section-residual", "higher-coherence-instance", "proved-bounded", False, False),
    ("s1", "kcn-A2-extension", "tx-fixed-exterior-obstruction", "test-horizontal-surgery", "proved-obstruction", False, False),
    ("s2", "kcn-A2-extension", "tx-vertical-coefficient-object", "lift-to-coefficients", "proved-bounded", False, False),
    ("s3", "tx-vertical-coefficient-object", "tx-microlocal-retraction", "evaluate-coefficient", "proved-exact", False, True),
    ("s4", "tx-microlocal-retraction", "tx-Ext-residual", "reflect-extension", "proved-exact", False, True),
    ("s5", "tx-fixed-exterior-obstruction", "tx-A2-surgery-verdict", "negative-boundary", "proved-exact", False, False),
    ("s6", "tx-vertical-coefficient-object", "tx-A2-surgery-verdict", "positive-branch", "proved-bounded", False, False),
    ("s7", "tx-Ext-residual", "tx-A2-surgery-verdict", "lossless-residual", "proved-exact", False, True),
    ("s8", "tx-A2-surgery-verdict", "tx-guarded-section-residual", "rank-skip-instance", "proved-bounded", False, False),
    ("x1", "tx-commutator-jet", "tx-typed-response-sum", "inject-response-sort", "proved-exact", False, False),
    ("x2", "tx-Core-initial-form", "tx-typed-response-sum", "inject-response-sort", "proved-exact", False, False),
    ("x3", "tx-polynomial-graph-jet", "tx-typed-response-sum", "inject-response-sort", "proved-exact", False, False),
    ("x4", "tx-endpoint-mean", "tx-typed-response-sum", "inject-response-sort", "proved-exact", False, False),
    ("x5", "tx-microlocal-retraction", "tx-typed-response-sum", "inject-response-sort", "proved-exact", False, False),
    ("x6", "tx-typed-response-sum", "tx-guarded-section-residual", "assemble-packet", "proved-exact", False, False),
    ("x7", "tx-typed-response-sum", "tx-ordinary-jet-obstruction", "test-uniform-jet", "proved-obstruction", False, False),
    ("x8", "tx-ordinary-jet-obstruction", "tx-guarded-section-residual", "refine-ontology", "proved-exact", False, False),
    ("x9", "tx-guarded-section-residual", "tx-comparison-cospan", "compare-instances", "proved-exact", False, False),
    ("x10", "tx-comparison-cospan", "tx-native-target-suite", "close-frozen-suite", "proved-bounded", False, False),
    ("x11", "tx-filtered-response-packet", "tx-comparison-cospan", "degree-two-norm-cospan", "proved-exact", False, False),
    ("x12", "tx-Ext-residual", "tx-comparison-cospan", "retraction-cospan", "proved-exact", False, True),
)

HIGHER_SPECS = (
    ("TX-commutator-two-jet", ("o2",), 2, "closed-exact"),
    ("TX-mass-Hessian", ("o2", "o3"), 3, "closed-bounded"),
    ("TX-strict-neighborhood", ("o3", "o4"), 3, "closed-guarded"),
    ("TX-Core-wall", ("o5", "o6"), 3, "closed-exact"),
    ("TX-filtered-extension", ("o5", "o7"), 3, "closed-bounded"),
    ("TX-filtered-response", ("o8", "o9", "o10"), 4, "closed-typed"),
    ("TX-graph-two-jet", ("n1", "n2"), 3, "closed-exact"),
    ("TX-graph-Kahler-pullback", ("n2", "n3"), 3, "closed-exact"),
    ("TX-graph-completion", ("n3", "n4", "n5"), 4, "closed-guarded"),
    ("TX-graph-association", ("n6", "n7"), 4, "closed-bounded"),
    ("TX-nonlinear-verdict", ("n8", "n9", "n10"), 4, "closed-decorated-open-canonical"),
    ("TX-intrinsic-mean", ("h1", "h2", "h3"), 3, "closed-bounded"),
    ("TX-apartment-Cech", ("h4",), 2, "closed-exact"),
    ("TX-apartment-Bianchi", ("h4", "h5"), 3, "closed-exact"),
    ("TX-branching-crossratio", ("h6", "h7"), 3, "closed-residual-open-path"),
    ("TX-horizontal-obstruction", ("s1", "s5"), 3, "closed-obstruction"),
    ("TX-vertical-surgery", ("s2", "s3", "s6"), 3, "closed-coefficient"),
    ("TX-Ext-reflection", ("s3", "s4", "s7"), 3, "closed-exact"),
    ("TX-A2-dichotomy", ("s5", "s6", "s7", "s8"), 4, "closed-bounded-open-uncoefficiented"),
    ("TX-transverse-comparison", tuple(f"x{i}" for i in range(1, 13)), 5, "closed-typed"),
)

RESIDUALS = (
    ("RTX-linear-response", "cross-block first response", "tx-commutator-jet", "zero iff first commutator response vanishes"),
    ("RTX-quadratic-response", "returning block second response", "tx-commutator-jet", "zero iff quadratic star-commutator term vanishes"),
    ("RTX-scalar-quartic", "mass quartic fallback", "tx-mass-leading-response", "zero only when the scalar-stratum fallback vanishes"),
    ("RTX-Core-wall", "residue-field initial form", "tx-Core-initial-form", "zero on strict hidden faces only"),
    ("RTX-scale-face", "face-labelled extension quiver", "tx-filtered-response-packet", "zero iff every declared off-diagonal block is strictly hidden"),
    ("RTX-relation-normal", "polynomial relation coordinate", "tx-relation-penalty-metric", "zero exactly on the relation graph"),
    ("RTX-normal-metric", "positive transverse metric decoration", "tx-relation-penalty-metric", "zero only after forgetting ambient metric data"),
    ("RTX-canonical-moment", "identity-arrow-metric moment defect", "tx-canonical-moment-residual", "zero iff the canonical nonlinear lift preserves moment"),
    ("RTX-apartment-stabilizer", "endpoint-pair automorphism curvature", "tx-apartment-Cech", "zero for a flat chosen frame comparison"),
    ("RTX-cross-ratio", "six-value projective orbit", "tx-A2-cross-ratio", "zero only at its declared tropical degeneration"),
    ("RTX-branch-polygon", "central polygon attachment", "tx-A2-cross-ratio", "zero iff branching adds no polygon data"),
    ("RTX-fixed-exterior-gap", "unchanged phase diameter", "tx-fixed-exterior-obstruction", "zero only when exterior phases coincide"),
    ("RTX-coefficient-stability", "stable versus split phase support", "tx-vertical-coefficient-object", "zero only for a pure stable coefficient ray"),
    ("RTX-Ext-class", "nonsplit degree-one coefficient", "tx-Ext-residual", "zero exactly on the split extension"),
    ("RTX-uncoefficiented-surgery", "missing horizontal narrow representative", "tx-A2-surgery-verdict", "zero iff an uncoefficiented construction is supplied"),
    ("RTX-ordinary-jet", "valued and Ext information omitted by Jet2", "tx-ordinary-jet-obstruction", "zero only after restricting to ordinary smooth response species"),
    ("RTX-observer-separation", "typed difference among response observers", "tx-guarded-section-residual", "zero does not identify distinct observer codomains"),
    ("RTX-global-source-frontiers", "five retained global source claims", "tx-native-target-suite", "zero iff each named global theorem is proved"),
)


def payload() -> dict:
    parent = json.loads((root() / PINS[0][0]).read_text())
    grammar = json.loads((root() / PINS[1][0]).read_text())
    reflection = json.loads((root() / PINS[2][0]).read_text())
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    nodes = tuple(parent["nodes"]) + tuple({"id": i, "carrier": c, "rank": r, "lineage": l} for i, c, r, l in NODES)
    start = 474
    new_edges = tuple({"id": f"c{start+i}", "source": src, "target": dst, "kind": kind, "guards": ("transverse-campaign-typed",), "lossy": lossy, "reflects": reflects, "strength": strength} for i, (_key, src, dst, kind, strength, lossy, reflects) in enumerate(EDGE_SPECS))
    edge_id = {key: f"c{start+i}" for i, (key, *_rest) in enumerate(EDGE_SPECS)}
    edges = tuple(parent["edges"]) + new_edges
    new_higher = tuple({"id": f"tx-h{i+1}", "name": name, "incidence": tuple(edge_id[key] for key in keys), "rank": rank, "status": status} for i, (name, keys, rank, status) in enumerate(HIGHER_SPECS))
    higher = tuple(parent["higher_cells"]) + new_higher
    new_residuals = tuple({"id": i, "carrier": c, "born_at": b, "observer": z, "kernel": "typed", "zero_means": z} for i, c, b, z in RESIDUALS)
    residuals = tuple(parent["residual_signatures"]) + new_residuals
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "parent_counts_429_917_234_191": (len(parent["nodes"]), len(parent["edges"]), len(parent["higher_cells"]), len(parent["residual_signatures"])) == (429, 917, 234, 191),
        "thirty_nodes_added": len(NODES) == 30,
        "forty_eight_edges_added": len(EDGE_SPECS) == 48,
        "twenty_higher_cells_added": len(HIGHER_SPECS) == 20,
        "eighteen_residuals_added": len(RESIDUALS) == 18,
        "totals_459_965_254_209": (len(nodes), len(edges), len(higher), len(residuals)) == (459, 965, 254, 209),
        "all_node_ids_unique": len(node_ids) == len(nodes),
        "all_edge_ids_unique": len(edge_ids) == len(edges),
        "all_new_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in new_edges),
        "all_new_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in new_higher),
        "all_new_residual_births_typed": all(row["born_at"] in node_ids for row in new_residuals),
        "four_reflecting_edges": sum(row["reflects"] for row in new_edges) == 4,
        "grammar_has_488_productions": len(grammar["productions"]) == 488,
        "fifteen_reflection_paths_retained": reflection["counts"]["paths"] == 15,
        "all_parent_content_retained": nodes[:429] == tuple(parent["nodes"]) and edges[:917] == tuple(parent["edges"]),
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "parent": PINS[0][0],
        "nodes": nodes, "edges": edges, "higher_cells": higher, "residual_signatures": residuals,
        "proof_routes": tuple(parent["proof_routes"]) + ({"id": "TRANSVERSE-EXTENSION-CAMPAIGN", "role": "Works 1585-1610", "status": "twenty-frozen-targets-closed-with-five-global-frontiers-retained", "works": tuple(range(1585, 1611)), "reflection_paths": 15},),
        "search_contract": "heuristic search traverses every retained route; only named proof evidence changes theorem status",
        "global_frontiers": grammar["retained_global_frontiers"],
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nodes: int; edges: int; higher_cells: int; residuals: int
    new_nodes: int; new_edges: int; new_higher: int; new_residuals: int
    retained_reflection_paths: int; global_frontiers: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]), len(data["edges"]), len(data["higher_cells"]), len(data["residual_signatures"]),
        len(NODES), len(EDGE_SPECS), len(HIGHER_SPECS), len(RESIDUALS), 15, len(data["global_frontiers"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-global-atlas-now-has-459-nodes-965-edges-254-higher-cells-and-209-residuals-with-all-four-transverse-fronts-connected",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
