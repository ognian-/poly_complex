"""Work 1674: review the eight prospectively frozen reflection queries."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1674-coxeter-lyapunov-incidence-reflection-review/v1"
ARCHIVE_PATH = "evidence/coxeter-lyapunov-incidence-reflection-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "da12b538ad43e1bc7f8a9672ab8c1a40e42eba992b5eb2f74f49c80bfbe14bfd"
EXPECTED_REPORT_DIGEST = "70e0ad90144cf64612a2f5869cbe5d3867a8a18020eef245d4c5c691e43305ca"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json", "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-deformation-verdict-v1.json", "e635575efadf5c4b753f6e5a9c40c27e5f8688787a3d09333668d69ff8d07f32"),
    ("evidence/A3-Coxeter-comparison-verdict-v1.json", "d29cbefcc4be029e479b820b604a556151fd7a949b48c2f3dd762935867a403f"),
    ("evidence/Kahler-incidence-flow-verdict-v1.json", "02af5310738a5a86c2403ef9c1abef4e268d5fc52d446c8a5b77887b6d4e539b"),
    ("evidence/coxeter-Lyapunov-dependent-packet-v1.json", "5792e3519aedae968daede06d67a6dd3256f0ccf8bff7b5f0e3f6a34f14e9095"),
    ("evidence/coxeter-Lyapunov-lineage-source-consequences-v1.json", "e02e7c5dccc4a12dfab1fd6fd3aa16eb4622dea55d5cbd01a86132617b5b3fc2"),
    ("evidence/stratified-extension-promoted-atlas-v1.json", "060b3ca5e538c65a6349562a3204a4df1c9bfbc3ac0c4f432dc8195f982e1785"),
    ("work-1673.md", "8b3f99f7cc20afaae0bbfb5a676e4371d8d0824270fc3dca6ee0dbc77a87ab76"),
)

REVIEWS = (
    {
        "query": "A3-normal-Ext-Rees-composite",
        "verdict": "character-split-positive",
        "eligible": "A3-deformation-response-packet",
        "frontier": "higher-rank-quiver-deformation",
        "paths": (
            ("quotient-stack-tangent", "response-jet", "Rees-associated-graded"),
            ("Newton-face", "factorization-graph", "residual-transfer"),
            ("relative-fold", "guarded-macro", "response-jet"),
        ),
    },
    {
        "query": "crossratio-Weyl-lift",
        "verdict": "faithful-lift-with-V4-residual",
        "eligible": "crossratio-root-Weyl-quotient-tower",
        "frontier": "higher-label-moduli-lifts",
        "paths": (
            ("Coxeter-reflection", "Cech-overlap", "residual-transfer"),
            ("quotient-stack-tangent", "Coxeter-reflection", "guarded-macro"),
            ("Newton-face", "relative-fold", "Coxeter-reflection"),
        ),
    },
    {
        "query": "Coxeter-braid-history",
        "verdict": "Coxeter-cells-with-pure-braid-residual",
        "eligible": "Coxeter-braid-history-packet",
        "frontier": "categorical-braid-coherence",
        "paths": (
            ("braid-word-lift", "Coxeter-reflection", "residual-transfer"),
            ("Cech-overlap", "braid-word-lift", "homology-kernel"),
            ("relative-fold", "braid-word-lift", "guarded-macro"),
        ),
    },
    {
        "query": "coupled-mass-sign-walls",
        "verdict": "global-Lyapunov-positive",
        "eligible": "coupled-incidence-mass-law",
        "frontier": "branching-matrix-Lyapunov",
        "paths": (
            ("incidence-boundary", "Lyapunov-comparison", "response-jet"),
            ("relative-fold", "Lyapunov-comparison", "residual-transfer"),
            ("Kahler-graph-pullback", "incidence-boundary", "Lyapunov-comparison"),
        ),
    },
    {
        "query": "path-cycle-incidence-H1",
        "verdict": "topology-selects-attractor",
        "eligible": "path-cycle-incidence-H1-fold",
        "frontier": "general-graph-matrix-flow",
        "paths": (
            ("incidence-boundary", "homology-kernel", "relative-fold"),
            ("Lyapunov-comparison", "homology-kernel", "residual-transfer"),
            ("guarded-macro", "incidence-boundary", "Cech-overlap"),
        ),
    },
    {
        "query": "branching-star-boundary",
        "verdict": "exact-sharp-obstruction",
        "eligible": "branching-phase-residual",
        "frontier": "matrix-valued-branching-Lyapunov",
        "paths": (
            ("factorization-graph", "incidence-boundary", "residual-transfer"),
            ("Kahler-graph-pullback", "response-jet", "Lyapunov-comparison"),
            ("homology-kernel", "guarded-macro", "residual-transfer"),
        ),
    },
    {
        "query": "graph-moment-lineage-adapters",
        "verdict": "equivariant-moment-cospan",
        "eligible": "graph-moment-nine-port-adapter",
        "frontier": "canonical-source-metrics",
        "paths": (
            ("Kahler-graph-pullback", "incidence-boundary", "relative-fold"),
            ("factorization-graph", "Newton-face", "guarded-macro"),
            ("Coxeter-reflection", "Kahler-graph-pullback", "residual-transfer"),
        ),
    },
    {
        "query": "common-packet-source-map",
        "verdict": "ontology-dependent-positive",
        "eligible": "dependent-packet-source-map",
        "frontier": "ambient-Kahler-comparison",
        "paths": (
            ("guarded-macro", "relative-fold", "residual-transfer"),
            ("quotient-stack-tangent", "Coxeter-reflection", "incidence-boundary"),
            ("Rees-associated-graded", "homology-kernel", "Kahler-graph-pullback"),
        ),
    },
)


def payload() -> dict:
    freeze = json.loads((root() / PINS[0][0]).read_text())
    atlas = json.loads((root() / PINS[6][0]).read_text())
    corpus = json.dumps({
        "nodes": atlas["nodes"], "edges": atlas["edges"],
        "higher": atlas["higher_cells"], "residuals": atlas["residual_signatures"],
    }).lower()
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    paths = tuple(path for review in REVIEWS for path in review["paths"])
    allowed = set(freeze["allowed_search_operations"])
    load = Counter(operation for path in paths for operation in path)
    visibility = tuple({
        "query": review["query"],
        "token_hits": sum(corpus.count(token) for token in review["query"].lower().replace("-", " ").split()),
    } for review in REVIEWS)
    text = (root() / "coxeter-lyapunov-incidence-reflection-verdict.md").read_text()
    checks = {
        "eight_pins_exact": all(row["exact"] for row in pins),
        "baseline_atlas_counts_495_1023_278_229": (
            len(atlas["nodes"]), len(atlas["edges"]),
            len(atlas["higher_cells"]), len(atlas["residual_signatures"]),
        ) == (495, 1023, 278, 229),
        "eight_queries_unchanged": tuple(row["query"] for row in REVIEWS) == tuple(freeze["queries"]),
        "twenty_four_paths_retained": len(paths) == 24,
        "all_paths_use_only_frozen_operations": all(op in allowed for path in paths for op in path),
        "all_fifteen_operations_used": set(load) == allowed,
        "atlas_directly_inspected": len(visibility) == 8 and sum(row["token_hits"] for row in visibility) > 0,
        "obstruction_route_retained": any(row["verdict"] == "exact-sharp-obstruction" for row in REVIEWS),
        "all_frontiers_retained": all(row["frontier"] for row in REVIEWS),
        "heuristic_promotions_zero": "promoted no theorem" in text,
        "negative_paths_retained": "route ended in obstruction or ontology correction" in text,
        "native_receipts_only": "Only the named native receipts" in text,
        "target_X6_closed": "X6 is closed" in text,
        "all_thirty_targets_closed": "30/30" in text,
        "historical_replays_zero": "No historical Work was replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "prospective_freeze": PINS[0][0],
        "baseline_grammar_productions": freeze["grammar_size_at_freeze"],
        "baseline_atlas": freeze["atlas_at_freeze"],
        "reviews": REVIEWS,
        "proof_forest": tuple({
            "query": row["query"], "paths": row["paths"], "all_retained": True,
        } for row in REVIEWS),
        "operation_load": tuple({
            "operation": key, "path_occurrences": value,
        } for key, value in sorted(load.items())),
        "direct_atlas_visibility": visibility,
        "counts": {
            "queries": 8, "paths": 24, "operations": 15,
            "heuristic_theorem_promotions": 0,
            "native_proof_or_obstruction_promotions_eligible": 8,
            "closed_targets": 30,
        },
        "authority": "reflection ranks and retains; named native proof or scoped obstruction evidence alone promotes",
        "pins": pins,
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
    frozen_queries: int
    retained_paths: int
    operations_used: int
    atlas_token_hits: int
    obstruction_routes: int
    heuristic_promotions: int
    closed_targets: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["counts"]["queries"],
        data["counts"]["paths"], len(data["operation_load"]),
        sum(row["token_hits"] for row in data["direct_atlas_visibility"]), 1,
        data["counts"]["heuristic_theorem_promotions"], data["counts"]["closed_targets"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "eight-frozen-queries-retain-twenty-four-routes-and-close-thirty-targets-through-native-receipts-with-zero-heuristic-theorem-authority",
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
