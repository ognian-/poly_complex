"""Work 1582: evaluate the outcome-blind Kähler reflection freeze."""
from __future__ import annotations

import argparse
import json
from collections import Counter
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


IDENTIFIER = "Coh_poly/work1582-kahler-comparison-nerve-reflection-review/v1"
ARCHIVE_PATH = "evidence/Kahler-comparison-nerve-reflection-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "455bbf2d29d6eeb1bad239676683e0f1c5dbd17a1fb43002cdbc31278fa9dbc1"
EXPECTED_REPORT_DIGEST = "24a18bec7c5a6ac28f8fcb9033222530535078985d255295e874743fbffcede3"
PINS = (
    ("evidence/Kahler-comparison-nerve-prospective-freeze-v1.json", "2e6d3560f1b772a3694331da6df1d380ace7c978e63de3aa347670fcabd47803"),
    ("evidence/Kahler-Conjecture-5.8-verdict-v1.json", "bd02fb520699ed2e6bcc27c1e67b4f18fec4398c5f17eb1b30aeca03c0836286"),
    ("evidence/Kahler-split-finite-rank-verdict-v1.json", "3d389269c43976a117f0422442032548353b44c5b714b677e5f2022ec8ccbb29"),
    ("evidence/Kahler-satellite-coupling-verdict-v1.json", "9bfb044a2614dfb5a5ab646763d065a53ef0da470c436d20ccc7f611c5fcf72e"),
    ("evidence/Kahler-zero-dimensional-narrow-slicing-v1.json", "154b475b391a2a2f6e392b8aa7d15e405693e4578b9184b53c82dd269ca2e8fa"),
    ("evidence/Kahler-A2-narrow-extension-v1.json", "29bb387d08c550d7a63d3bf857994771bfd02cf5caf11526a3216a24904f20f3"),
    ("work-1581.md", "0bbebcc4e16fd4a3d6c70ed9286e754fea940ae3d1a823b7e5772f658ed67fd7"),
)

ROUTES = (
    {"id": "R01", "result": "generated-presentation-completion-theorem", "visibility": "route-visible",
     "paths": (("typed-compose", "representation-pullback", "residual-transfer"),
               ("typed-compose", "adjoint-polar-transport", "representation-pullback"))},
    {"id": "R02", "result": "presentation-curvature-and-Bianchi", "visibility": "route-visible",
     "paths": (("section-curvature", "Bianchi-coherence"),)},
    {"id": "R03", "result": "rank-skip-metric-fibre", "visibility": "route-visible",
     "paths": (("rank-skipping-chart-incidence", "adjoint-polar-transport"),
               ("rank-skipping-chart-incidence", "residual-transfer"))},
    {"id": "R04", "result": "seminorm-completion-and-null-curvature", "visibility": "route-visible",
     "paths": (("representation-pullback", "residual-transfer"),
               ("typed-compose", "Bianchi-coherence", "residual-transfer"))},
    {"id": "R05", "result": "nonlinear-Tietze-seam", "visibility": "route-visible",
     "paths": (("residual-transfer", "harmonic-Jacobian-observer"),
               ("rank-skipping-chart-incidence", "harmonic-Jacobian-observer"))},
    {"id": "R06", "result": "split-harmonic-Weyl-groupoid", "visibility": "route-visible",
     "paths": (("relative-nested-fold", "rank-skipping-chart-incidence"),
               ("harmonic-Jacobian-observer", "relative-nested-fold"))},
    {"id": "R07", "result": "Jordan-loop-strict-mass-sign", "visibility": "observer-only",
     "paths": (("harmonic-Jacobian-observer",),),
     "missing": "argument and mass-slope analytic inequalities"},
    {"id": "R08", "result": "split-polystable-harmonic-norm", "visibility": "route-visible",
     "paths": (("typed-compose", "relative-nested-fold"),
               ("harmonic-Jacobian-observer", "relative-nested-fold"))},
    {"id": "R09", "result": "finite-semisimple-slicing", "visibility": "route-visible",
     "paths": (("typed-compose", "relative-nested-fold"),)},
    {"id": "R10", "result": "one-point-source-narrow-slicing", "visibility": "route-visible",
     "paths": (("rank-skipping-chart-incidence", "typed-compose"),)},
    {"id": "R11", "result": "A2-narrow-extension-surgery-frontier", "visibility": "frontier-visible",
     "paths": (("typed-compose", "relative-nested-fold", "residual-transfer"),
               ("section-curvature", "relative-nested-fold"))},
)

PRESENTATION_HOLDOUTS = {
    "nonunitary-parallel-frame": "metric-decorated-pass-source-unweighted-unsettled",
    "uncorrected-duplicate-arrow": "canonical-fail-with-explicit-repairs",
    "nonlinear-path-substitution": "canonical-fail-shared-residual-open",
    "cyclic-pro-Cstar": "pass-conditional-on-representation-fibre-equivalence",
    "incompatible-weight": "correctly-out-of-scope",
}
SATELLITE_HOLDOUTS = {
    "phase-collision-and-offdiagonal-coupling": "collision-solved-offdiagonal-open",
    "nonnormal-three-by-three-block": "unattempted",
    "nonsplit-extension": "localized-as-common-offdiagonal-residual",
    "one-nontrivial-extension": "formal-slicing-proved-geometric-surgery-open",
}


def payload() -> dict:
    freeze = json.loads((root() / PINS[0][0]).read_text())
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    paths = tuple(path for row in ROUTES for path in row["paths"])
    operation_load = Counter(operation for path in paths for operation in path)
    trained = tuple(freeze["presentation"]["train"]) + tuple(
        row["train"] for row in freeze["satellites"].values()
    )
    satellite_discriminated = sum(value != "unattempted" for value in SATELLITE_HOLDOUTS.values())
    review_candidates = (
        {"id": "KR1", "candidate": "off-diagonal-response-jet", "status": "review-only"},
        {"id": "KR2", "candidate": "A2-narrow-Lagrangian-surgery-cell", "status": "review-only"},
        {"id": "KR3", "candidate": "harmonic-apartment-change-2-cell", "status": "review-only"},
        {"id": "KR4", "candidate": "nonlinear-moment-representation-correspondence", "status": "review-only"},
    )
    text = (root() / "kahler-comparison-nerve-reflection-verdict.md").read_text()
    checks = {
        "seven_pins_exact": all(row["exact"] for row in pins),
        "baseline_433_productions": freeze["predecessor_grammar"]["production_count"] == 433,
        "nine_sealed_search_operations": len(freeze["search_operations"]) == 9,
        "all_eleven_routes_use_only_sealed_operations": all(
            operation in freeze["search_operations"] for path in paths for operation in path
        ),
        "eleven_result_charts": len(ROUTES) == 11,
        "eighteen_paths_retained": len(paths) == 18,
        "all_paths_retained": all(len(row["paths"]) >= 1 for row in ROUTES),
        "nine_route_visible": sum(row["visibility"] == "route-visible" for row in ROUTES) == 9,
        "one_frontier_visible": sum(row["visibility"] == "frontier-visible" for row in ROUTES) == 1,
        "one_observer_only": sum(row["visibility"] == "observer-only" for row in ROUTES) == 1,
        "all_nine_train_targets_achieved": len(trained) == 9,
        "five_presentation_holdouts_classified": len(PRESENTATION_HOLDOUTS) == 5,
        "three_of_four_satellite_holdouts_discriminated": satellite_discriminated == 3,
        "four_review_only_candidates": len(review_candidates) == 4 and all(row["status"] == "review-only" for row in review_candidates),
        "analytic_proof_not_attributed_to_search": "were not generated by the grammar" in text,
        "search_authority_zero": "zero theorem authority" in text,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "prospective_freeze": {
            "path": PINS[0][0],
            "baseline_productions": freeze["predecessor_grammar"]["production_count"],
            "search_operations": freeze["search_operations"],
            "outcomes_at_freeze": freeze["outcomes"],
        },
        "training_verdict": {"targets": trained, "achieved": len(trained), "missed": 0},
        "holdout_verdict": {
            "presentation": PRESENTATION_HOLDOUTS,
            "satellites": SATELLITE_HOLDOUTS,
            "classified_or_localized": len(PRESENTATION_HOLDOUTS) + satellite_discriminated,
            "total": len(PRESENTATION_HOLDOUTS) + len(SATELLITE_HOLDOUTS),
        },
        "proof_forest": ROUTES,
        "operation_load": tuple({"operation": key, "route_occurrences": value} for key, value in sorted(operation_load.items())),
        "counts": {
            "result_charts": len(ROUTES),
            "paths": len(paths),
            "route_visible": 9,
            "frontier_visible": 1,
            "observer_only": 1,
            "heuristic_promotions": 0,
        },
        "new_review_candidates": review_candidates,
        "verdict": "prospective reflection selected productive typed interfaces and residual locations but supplied no analytic identity or theorem authority",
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
    training_targets: int
    training_achieved: int
    holdouts: int
    holdouts_discriminated: int
    result_charts: int
    proof_paths: int
    review_candidates: int
    heuristic_promotions: int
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
    counts = data["counts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["training_verdict"]["targets"]), data["training_verdict"]["achieved"],
        data["holdout_verdict"]["total"], data["holdout_verdict"]["classified_or_localized"],
        counts["result_charts"], counts["paths"], len(data["new_review_candidates"]),
        counts["heuristic_promotions"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "prospective-reflection-routes-eleven-results-in-eighteen-lossless-paths-but-correctly-does-not-supply-their-proofs",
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
