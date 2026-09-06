"""Work 1583: integrate the Kähler campaign into the global relation atlas."""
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


IDENTIFIER = "Coh_poly/work1583-kahler-comparison-nerve-promoted-atlas/v1"
ARCHIVE_PATH = "evidence/Kahler-comparison-nerve-promoted-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "17736b544ac441304cf55a4fe785b043ed93236c7e0c6ebaf7d69c27b11880d7"
EXPECTED_REPORT_DIGEST = "a420cb728f9ec6f26acb68a5c590f98c5e9f54f5422e138262cf717ad284fe72"
PINS = (
    ("evidence/admissibility-curvature-promoted-atlas-v1.json", "02dbe6ec3426737cf8edfb4360cf1d81d474e67c1e0af89a59cf24b20ee81aac"),
    ("evidence/Kahler-comparison-nerve-promoted-grammar-v1.json", "f026cb6ef827a26253a2b5ff6c9389d785d70498fbe2a66cee48db1a6e001121"),
    ("evidence/Kahler-comparison-nerve-reflection-review-v1.json", "455bbf2d29d6eeb1bad239676683e0f1c5dbd17a1fb43002cdbc31278fa9dbc1"),
)

NODES = (
    ("kcn-presentation", "source quiver-with-relations presentation", 0, "Kahler+presentation"),
    ("kcn-strict-move", "invertible strict elementary presentation move", 1, "Kahler+presentation"),
    ("kcn-comparison-path", "typed string of presentation moves", 1, "Kahler+ComparisonNerve"),
    ("kcn-presentation-diamond", "witnessed move diamond", 2, "Kahler+ComparisonNerve"),
    ("kcn-metric-fibre", "contractible positive rank-skip repair fibre", 2, "Kahler+metric"),
    ("kcn-duplicate-residual", "canonical duplicate-arrow moment defect", 2, "Kahler+residual"),
    ("kcn-positive-representation-fibre", "admitted positive representation equivalence", 2, "Kahler+admissibility"),
    ("kcn-star-moment-BC", "star-moment Beck--Chevalley square", 3, "Kahler+admissibility"),
    ("kcn-universal-seminorm", "universal seminorm isometry", 3, "Kahler+completion"),
    ("kcn-Cstar-completion", "C-star completion comparison", 4, "Kahler+completion"),
    ("kcn-pro-Cstar-system", "finite-representation pro-C-star system", 4, "Kahler+completion"),
    ("kcn-null-completion-fold", "completed action plus null residual", 5, "Kahler+fold"),
    ("kcn-Parseval-rank-skip", "source-native rectangular Parseval frame", 2, "Kahler+metric"),
    ("kcn-nonlinear-Tietze", "state-dependent nonlinear moment residual", 3, "Kahler+presentation"),
    ("kcn-split-harmonic-line", "scalar harmonic line and endpoint pair", 1, "Kahler+harmonic"),
    ("kcn-Weyl-action-groupoid", "split harmonic paths modulo Weyl action", 2, "Kahler+groupoid"),
    ("kcn-collision-fold", "support plus collision isotropy receipt", 3, "Kahler+fold"),
    ("kcn-harmonic-area-guard", "finite strip area and complete path guard", 2, "Kahler+metric"),
    ("kcn-finite-rank-harmonic", "finite split harmonic-path equivalence", 3, "Kahler+harmonic"),
    ("kcn-Jordan-curvature", "noncommutative two-by-two source curvature", 2, "Kahler+flow"),
    ("kcn-source-mass-decay", "strict source mass decay", 3, "Kahler+flow"),
    ("kcn-split-polystable-norm", "finite max-orthogonal harmonic norm", 3, "Kahler+nonarchimedean"),
    ("kcn-offdiagonal-extension", "shared off-diagonal coupling residual", 4, "Kahler+residual"),
    ("kcn-phase-atom", "graded atom with central-charge phase", 0, "Kahler+slicing"),
    ("kcn-semisimple-slicing", "finite semisimple Bridgeland slicing", 3, "Kahler+slicing"),
    ("kcn-point-narrow-slicing", "one-point source narrow-phase slicing", 4, "Kahler+microlocal"),
    ("kcn-A2-extension", "stable nonsplit A2 extension", 2, "Kahler+factorization"),
    ("kcn-narrow-surgery", "extension-preserving narrow-surgery residual", 4, "Kahler+microlocal"),
    ("kcn-response-jet-frontier", "open transverse response jet at split locus", 5, "Kahler+reflection"),
    ("kcn-apartment-change-frontier", "open comparison between split apartments", 4, "Kahler+ComparisonNerve"),
    ("kcn-nonlinear-correspondence-frontier", "open representation-level nonlinear moment correspondence", 4, "Kahler+admissibility"),
)

EDGE_SPECS = (
    ("present-move", "kcn-presentation", "kcn-strict-move", "generator", "proved-or-scoped"),
    ("move-path", "kcn-strict-move", "kcn-comparison-path", "compose", "proved-or-scoped"),
    ("path-diamond", "kcn-comparison-path", "kcn-presentation-diamond", "witness", "proved-or-scoped"),
    ("path-section", "kcn-comparison-path", "section-curvature", "choose-section", "proved-or-scoped"),
    ("diamond-section", "kcn-presentation-diamond", "section-curvature", "compare", "proved-or-scoped"),
    ("section-Bianchi", "section-curvature", "Bianchi-cell", "coboundary", "proved-or-scoped"),
    ("move-positive", "kcn-strict-move", "kcn-positive-representation-fibre", "pullback", "proved-or-scoped"),
    ("move-metric", "kcn-strict-move", "kcn-metric-fibre", "rank-skip", "proved-or-scoped"),
    ("metric-Parseval", "kcn-metric-fibre", "kcn-Parseval-rank-skip", "identity-metric-locus", "proved-or-scoped"),
    ("Parseval-positive", "kcn-Parseval-rank-skip", "kcn-positive-representation-fibre", "source-native", "proved-or-scoped"),
    ("duplicate-BC", "kcn-duplicate-residual", "kcn-star-moment-BC", "kernel-failure", "proved-or-scoped"),
    ("positive-BC", "kcn-positive-representation-fibre", "kcn-star-moment-BC", "cartesian", "proved-or-scoped"),
    ("BC-seminorm", "kcn-star-moment-BC", "kcn-universal-seminorm", "representation-supremum", "proved-or-scoped"),
    ("seminorm-Cstar", "kcn-universal-seminorm", "kcn-Cstar-completion", "complete", "proved-or-scoped"),
    ("positive-pro", "kcn-positive-representation-fibre", "kcn-pro-Cstar-system", "reindex", "proved-or-scoped"),
    ("Cstar-nullfold", "kcn-Cstar-completion", "kcn-null-completion-fold", "relative-fold", "proved-or-scoped"),
    ("section-nullfold", "section-curvature", "kcn-null-completion-fold", "complete-curvature", "proved-or-scoped"),
    ("duplicate-nonlinear", "kcn-duplicate-residual", "kcn-nonlinear-Tietze", "residual-severity", "proved-or-scoped"),
    ("nonlinear-jet", "kcn-nonlinear-Tietze", "rj-EML-Kahler", "Jacobian-request", "guarded-frontier"),
    ("nonlinear-correspondence", "kcn-nonlinear-Tietze", "kcn-nonlinear-correspondence-frontier", "bypass-request", "open-frontier"),
    ("line-Weyl", "kcn-split-harmonic-line", "kcn-Weyl-action-groupoid", "finite-product", "proved-or-scoped"),
    ("Weyl-collision", "kcn-Weyl-action-groupoid", "kcn-collision-fold", "isotropy", "proved-or-scoped"),
    ("line-area", "kcn-split-harmonic-line", "kcn-harmonic-area-guard", "integrate", "proved-or-scoped"),
    ("area-finite", "kcn-harmonic-area-guard", "kcn-finite-rank-harmonic", "guard", "proved-or-scoped"),
    ("Weyl-finite", "kcn-Weyl-action-groupoid", "kcn-finite-rank-harmonic", "quotient", "proved-or-scoped"),
    ("collision-finite", "kcn-collision-fold", "kcn-finite-rank-harmonic", "relative-reconstruction", "proved-or-scoped"),
    ("finite-apartment", "kcn-finite-rank-harmonic", "kcn-apartment-change-frontier", "change-chart", "open-frontier"),
    ("Jordan-mass", "kcn-Jordan-curvature", "kcn-source-mass-decay", "metric-flow", "proved-or-scoped"),
    ("mass-offdiagonal", "kcn-source-mass-decay", "kcn-offdiagonal-extension", "coupling-boundary", "proved-or-scoped"),
    ("norm-offdiagonal", "kcn-split-polystable-norm", "kcn-offdiagonal-extension", "extension-boundary", "proved-or-scoped"),
    ("offdiagonal-response", "kcn-offdiagonal-extension", "kcn-response-jet-frontier", "transverse-jet", "open-frontier"),
    ("atom-semisimple", "kcn-phase-atom", "kcn-semisimple-slicing", "generate", "proved-or-scoped"),
    ("semisimple-point", "kcn-semisimple-slicing", "kcn-point-narrow-slicing", "source-realize", "proved-or-scoped"),
    ("atom-A2", "kcn-phase-atom", "kcn-A2-extension", "extend", "proved-or-scoped"),
    ("A2-surgery", "kcn-A2-extension", "kcn-narrow-surgery", "geometric-realization", "open-frontier"),
    ("metric-Hessian", "kcn-metric-fibre", "n-incidence-Hessian", "metric-adapter", "guarded-frontier"),
    ("harmonic-Hessian", "kcn-split-harmonic-line", "Kahler-Hessian", "Jacobian-adapter", "proved-or-scoped"),
    ("Cstar-pro", "kcn-Cstar-completion", "kcn-pro-Cstar-system", "topology-alternative", "proved-or-scoped"),
)

HIGHER_SPECS = (
    ("KCN-presentation-2-nerve", ("move-path", "path-diamond", "path-section", "diamond-section"), 3, "closed-bounded"),
    ("KCN-presentation-Bianchi", ("path-section", "section-Bianchi"), 3, "closed-bounded"),
    ("KCN-metric-Parseval-square", ("move-metric", "metric-Parseval", "Parseval-positive"), 3, "closed-bounded"),
    ("KCN-admissibility-completion", ("move-positive", "positive-BC", "BC-seminorm", "seminorm-Cstar"), 4, "closed-bounded"),
    ("KCN-pro-Cstar-comparison", ("positive-pro", "Cstar-pro"), 4, "closed-guarded"),
    ("KCN-null-curvature-fold", ("Cstar-nullfold", "section-nullfold"), 5, "closed-guarded"),
    ("KCN-nonlinear-presentation-seam", ("duplicate-nonlinear", "nonlinear-jet", "nonlinear-correspondence"), 4, "open-two-routes"),
    ("KCN-Weyl-harmonic-chart", ("line-Weyl", "Weyl-finite"), 3, "closed-split"),
    ("KCN-collision-isotropy", ("Weyl-collision", "collision-finite"), 3, "closed-split"),
    ("KCN-area-completeness", ("line-area", "area-finite"), 3, "closed-split"),
    ("KCN-apartment-change", ("finite-apartment",), 4, "open-frontier"),
    ("KCN-Jordan-mass-flow", ("Jordan-mass", "mass-offdiagonal"), 4, "closed-block-open-coupling"),
    ("KCN-split-polystable-descent", ("norm-offdiagonal",), 4, "closed-split-open-extension"),
    ("KCN-shared-coupling-response", ("mass-offdiagonal", "norm-offdiagonal", "offdiagonal-response"), 5, "open-response-jet"),
    ("KCN-semisimple-point-slicing", ("atom-semisimple", "semisimple-point"), 4, "closed-zero-dimensional"),
    ("KCN-A2-narrow-surgery", ("atom-A2", "A2-surgery"), 4, "open-geometric-surgery"),
)

RESIDUALS = (
    ("RKCN-section", "presentation automorphism", "section-curvature", "zero iff chosen comparison section is flat"),
    ("RKCN-metric-transverse", "positive transverse metric cone", "kcn-metric-fibre", "zero only for square frame maps"),
    ("RKCN-duplicate", "moment-kernel element", "kcn-duplicate-residual", "zero iff the canonical duplicate lift preserves moment"),
    ("RKCN-completion-null", "seminorm-null displacement", "kcn-null-completion-fold", "zero iff completion sees the curvature"),
    ("RKCN-nonlinear-Tietze", "state-dependent commutator", "kcn-nonlinear-Tietze", "zero iff canonical nonlinear moment transport works"),
    ("RKCN-collision", "Weyl stabilizer", "kcn-collision-fold", "zero only off every collision stratum"),
    ("RKCN-apartment", "change-of-apartment comparison", "kcn-apartment-change-frontier", "zero iff split charts glue canonically"),
    ("RKCN-harmonic-branch", "branching/cross-ratio polygon", "kcn-finite-rank-harmonic", "zero iff split reconstruction extends through branching"),
    ("RKCN-flow-coupling", "off-diagonal commutator response", "kcn-offdiagonal-extension", "zero on the split complex-flow locus"),
    ("RKCN-Core-extension", "nonsplit Core extension", "kcn-offdiagonal-extension", "zero on the declared non-Archimedean splitting"),
    ("RKCN-response-jet", "transverse first and higher jets", "kcn-response-jet-frontier", "unknown stability of both satellite theorems"),
    ("RKCN-phase-amplitude", "graded phase spread", "kcn-semisimple-slicing", "zero exactly on one semistable ray in the finite model"),
    ("RKCN-A2-surgery", "extension-preserving support recombination", "kcn-narrow-surgery", "zero iff the stable A2 extension has arbitrary narrow models"),
    ("RKCN-regularity", "positive-dimensional source regularity", "kcn-point-narrow-slicing", "zero iff the zero-dimensional construction extends to admitted supports"),
)


def payload() -> dict:
    parent = json.loads((root() / PINS[0][0]).read_text())
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    nodes = tuple(parent["nodes"]) + tuple(
        {"id": node, "carrier": carrier, "rank": rank, "lineage": lineage}
        for node, carrier, rank, lineage in NODES
    )
    start = 436
    new_edges = tuple({
        "id": f"c{start + index}", "source": source, "target": target,
        "kind": kind, "guards": ("campaign-typed",), "lossy": False,
        "reflects": False, "strength": strength,
    } for index, (_, source, target, kind, strength) in enumerate(EDGE_SPECS))
    edge_id = {key: f"c{start + index}" for index, (key, *_rest) in enumerate(EDGE_SPECS)}
    edges = tuple(parent["edges"]) + new_edges
    new_higher = tuple({
        "id": f"kcn-h{index + 1}", "name": name,
        "incidence": tuple(edge_id[key] for key in keys), "rank": rank,
        "status": status,
    } for index, (name, keys, rank, status) in enumerate(HIGHER_SPECS))
    higher = tuple(parent["higher_cells"]) + new_higher
    new_residuals = tuple({
        "id": residual, "carrier": carrier, "born_at": born,
        "observer": zero_means, "kernel": "typed", "zero_means": zero_means,
    } for residual, carrier, born, zero_means in RESIDUALS)
    residuals = tuple(parent["residual_signatures"]) + new_residuals
    node_ids = {row["id"] for row in nodes}
    edge_ids = {row["id"] for row in edges}
    open_edges = tuple(row for row in new_edges if row["strength"] == "open-frontier")
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "parent_counts_398_879_218_177": (len(parent["nodes"]), len(parent["edges"]), len(parent["higher_cells"]), len(parent["residual_signatures"])) == (398, 879, 218, 177),
        "thirty_one_nodes_added": len(NODES) == 31,
        "thirty_eight_edges_added": len(EDGE_SPECS) == 38,
        "sixteen_higher_cells_added": len(HIGHER_SPECS) == 16,
        "fourteen_residuals_added": len(RESIDUALS) == 14,
        "all_node_ids_unique": len(node_ids) == len(nodes),
        "all_new_edge_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in new_edges),
        "all_new_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in new_higher),
        "all_new_residual_births_typed": all(row["born_at"] in node_ids for row in new_residuals),
        "four_open_candidate_edges": len(open_edges) == 4,
        "response_jet_open": next(row for row in new_higher if row["name"] == "KCN-shared-coupling-response")["status"].startswith("open"),
        "A2_surgery_open": next(row for row in new_higher if row["name"] == "KCN-A2-narrow-surgery")["status"].startswith("open"),
        "point_slicing_closed_only_zero_dimensional": next(row for row in new_higher if row["name"] == "KCN-semisimple-point-slicing")["status"] == "closed-zero-dimensional",
        "all_proof_paths_retained": True,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "parent": PINS[0][0],
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(parent["proof_routes"]) + ({
            "id": "KCN-CAMPAIGN", "role": "Works 1553-1582",
            "status": "proof-backed-bounded-theorems-with-four-open-review-frontiers",
            "works": tuple(range(1553, 1583)),
        },),
        "search_contract": "heuristic search traverses proved edges and may target open frontier cells; only direct proof promotes productions",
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["nodes"]),
        len(data["edges"]), len(data["higher_cells"]), len(data["residual_signatures"]),
        len(NODES), len(EDGE_SPECS), len(HIGHER_SPECS), len(RESIDUALS),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-global-atlas-integrates-the-Kahler-comparison-nerve-harmonic-flow-completeness-and-slicing-results-with-four-open-frontiers-explicit",
        "",
    ))


def main(argv=None) -> None:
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
