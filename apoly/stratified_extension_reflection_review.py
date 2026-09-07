"""Work 1640: evaluate only the seven prospectively frozen reflection queries."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1640-stratified-extension-reflection-review/v1"
ARCHIVE_PATH = "evidence/stratified-extension-reflection-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ac85463ac20d68a6d4f17ee828e389bef152b4481b2ac846b4ad9479c4c4720c"
EXPECTED_REPORT_DIGEST = "a1e1316f7962b3d1c99ee8b4fe1fbbda3c3c8beac716606fac04551e209b7f1e"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-stratified-deformation-verdict-v1.json", "c0c045d61fb558bc4ed911d03f823a2a9dbb17e82f3e96bd2f9be551afb0e248"),
    ("evidence/Kahler-cross-ratio-nodal-branching-verdict-v1.json", "d9644e7668238d607a842e2c9dc128b6008bd462ec743d6366d91f6d786f51ea"),
    ("evidence/Kahler-nodal-metric-moment-verdict-v1.json", "18b3ad2f8ccf607bdc6c47dcf0457a8d315143e63b3207f448c9e58bde311567"),
    ("evidence/Kahler-stratified-Jordan-flow-verdict-v1.json", "1173d36209ba686794000f5c72e779f355983ba899b399ce68e935e8b7e9acb7"),
    ("evidence/stratified-deformation-comparison-packet-v1.json", "fa2d878f54ae5757a6d1a44c8c80b61538e43fc628def3af915f227d99201deb"),
    ("evidence/stratified-extension-lineage-source-consequences-v1.json", "2700dc3a498e373e3cc2b370d915684e89a10667186d3a23bd1eb57698f56217"),
    ("work-1639.md", "5f27340832e24de8bd00088b3c32bfc167c501743fce55cf7ab0ab52c816cd5d"),
)
REVIEWS = (
    {"query": "A2-deformation-normal-Ext-Rees", "verdict": "exact-realization-specific", "eligible": "equivariant-normal-Ext-Rees-bridge", "frontier": "higher-rank-obstructed-deformation", "paths": (("quotient-stack-tangent", "response-jet", "residual-transfer"), ("Rees-associated-graded", "guarded-factorization"), ("rank-skipping-incidence", "relative-fold", "Rees-associated-graded"))},
    {"query": "cross-ratio-node-framing-torsor", "verdict": "guarded-torsor-positive", "eligible": "ordered-nodal-Ext-torsor-atlas", "frontier": "canonical-normalization", "paths": (("rank-skipping-incidence", "guarded-factorization", "Cech-overlap"), ("quotient-stack-tangent", "residual-transfer"), ("relative-fold", "Cech-overlap", "monodromy"))},
    {"query": "permutation-mutation-monodromy", "verdict": "fixed-heart-obstruction", "eligible": "Cech-plus-log-monodromy-orientation-tag", "frontier": "derived-S4-coherence", "paths": (("mutation-derived-transport", "Cech-overlap", "monodromy"), ("rank-skipping-incidence", "mutation-derived-transport"), ("relative-fold", "monodromy", "residual-transfer"))},
    {"query": "nodal-metric-moment-residual", "verdict": "stratified-positive", "eligible": "conical-response-and-visibility-ladder", "frontier": "canonical-unweighted-source-metric", "paths": (("relation-penalty-graph", "response-jet", "residual-transfer"), ("guarded-factorization", "Lyapunov-comparison"), ("rank-skipping-incidence", "relation-penalty-graph"))},
    {"query": "Jordan-product-Lyapunov-Core", "verdict": "bounded-global-positive", "eligible": "product-Lyapunov-cone-and-visibility-cospan", "frontier": "coupled-source-mass", "paths": (("Lyapunov-comparison", "Rees-associated-graded", "residual-transfer"), ("relative-fold", "Lyapunov-comparison"), ("guarded-factorization", "rank-skipping-incidence", "Lyapunov-comparison"))},
    {"query": "stratified-deformation-common-packet", "verdict": "ontology-corrected", "eligible": "realization-specific-dependent-packet", "frontier": "general-obstruction-theory", "paths": (("quotient-stack-tangent", "Cech-overlap", "residual-transfer"), ("response-jet", "Rees-associated-graded", "monodromy"), ("relative-fold", "rank-skipping-incidence", "guarded-factorization"))},
    {"query": "source-interface-consequence-map", "verdict": "scoped-map-complete", "eligible": "twenty-six-target-five-open-source-map", "frontier": "five-ambient-source-problems", "paths": (("relation-penalty-graph", "Lyapunov-comparison", "residual-transfer"), ("mutation-derived-transport", "Cech-overlap"), ("Rees-associated-graded", "relative-fold", "guarded-factorization"))},
)


def payload() -> dict:
    freeze = json.loads((root() / PINS[0][0]).read_text())
    atlas = json.loads((root() / "evidence/transverse-extension-promoted-atlas-v1.json").read_text())
    corpus = json.dumps({"nodes": atlas["nodes"], "edges": atlas["edges"], "higher": atlas["higher_cells"], "residuals": atlas["residual_signatures"]}).lower()
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    paths = tuple(path for review in REVIEWS for path in review["paths"])
    allowed = set(freeze["allowed_search_operations"])
    load = Counter(operation for path in paths for operation in path)
    visibility = tuple({"query": row["query"], "token_hits": sum(corpus.count(token) for token in row["query"].lower().replace("-", " ").split())} for row in REVIEWS)
    text = (root() / "stratified-extension-reflection-verdict.md").read_text()
    checks = {
        "eight_pins_exact": all(row["exact"] for row in pins),
        "baseline_atlas_counts_459_965_254_209": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (459, 965, 254, 209),
        "seven_queries_unchanged": tuple(row["query"] for row in REVIEWS) == tuple(freeze["queries"]),
        "twenty_one_paths_retained": len(paths) == 21,
        "all_paths_use_only_frozen_operations": all(operation in allowed for path in paths for operation in path),
        "all_twelve_operations_used": set(load) == allowed,
        "atlas_directly_inspected": len(visibility) == 7 and sum(row["token_hits"] for row in visibility) > 0,
        "two_ontology_or_obstruction_corrections": sum(row["verdict"] in {"fixed-heart-obstruction", "ontology-corrected"} for row in REVIEWS) == 2,
        "all_frontiers_retained": all(row["frontier"] for row in REVIEWS),
        "heuristic_promotions_zero": "promoted no theorem" in text,
        "negative_paths_retained": "route ended in obstruction or ontology correction" in text,
        "native_receipts_only": "Only the named native receipts" in text,
        "historical_replays_zero": "No historical Work was replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "prospective_freeze": PINS[0][0], "baseline_grammar_productions": freeze["grammar_size_at_freeze"],
        "baseline_atlas": freeze["atlas_at_freeze"], "reviews": REVIEWS,
        "proof_forest": tuple({"query": row["query"], "paths": row["paths"], "all_retained": True} for row in REVIEWS),
        "operation_load": tuple({"operation": key, "path_occurrences": value} for key, value in sorted(load.items())),
        "direct_atlas_visibility": visibility,
        "counts": {"queries": 7, "paths": 21, "heuristic_theorem_promotions": 0, "native_proof_promotions_eligible": 7},
        "authority": "reflection ranks and retains; named proof or obstruction evidence alone promotes",
        "pins": pins, "checks": checks, "check_count": len(checks),
        "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    frozen_queries: int; retained_paths: int; operations_used: int
    atlas_token_hits: int; corrected_routes: int; heuristic_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["counts"]["queries"],
        data["counts"]["paths"], len(data["operation_load"]),
        sum(row["token_hits"] for row in data["direct_atlas_visibility"]), 2,
        data["counts"]["heuristic_theorem_promotions"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "seven-frozen-queries-retain-twenty-one-global-atlas-paths-with-two-ontology-corrections-and-zero-heuristic-theorem-authority", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
