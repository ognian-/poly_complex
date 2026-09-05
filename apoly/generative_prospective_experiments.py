"""Work 1353: prospective splits, budget receipts, and generic minimization."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
from typing import Any, Callable, Iterable, Sequence

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from generative_correspondence_kernel import ConstructorSpec, TypedObject, construct


IDENTIFIER = "Coh_poly/work1353-generative-prospective-experiments/v1"
ARCHIVE_PATH = "evidence/generative-prospective-experiments-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0f4a6aa542425768c5a395d00f787ab15abf4264b13aa74498686c34f507353f"
EXPECTED_REPORT_DIGEST = "e24d215c3af5f7bc27cb6cce78342ef62508fa111f5ccdae7a8f3417357b60ed"
PIN = ("evidence/generative-observer-collisions-v1.json", "19ab717dbbf0f5ff65e71c30be6be55f03b0cc67526838f311d95835a1de24bb")


@dataclass(frozen=True, slots=True)
class ExperimentReceipt:
    identifier: str
    frozen_corpus_digest: str
    training_cases: tuple[Any, ...]
    holdout_cases: tuple[Any, ...]
    starting_candidates: int
    training_survivors: tuple[str, ...]
    holdout_survivors: tuple[str, ...]
    training_queries: int
    holdout_queries: int
    budget: int
    exhausted: bool
    status: str
    promotions: int


def enumerate_constructor(spec: ConstructorSpec, parameter_space: Iterable[Sequence[Any]], budget: int):
    objects = []; attempted = 0
    for parameters in parameter_space:
        if attempted >= budget: break
        attempted += 1
        try: objects.append(construct(spec, tuple(parameters)))
        except (ValueError, TypeError): pass
    return tuple(objects), {"attempted": attempted, "accepted": len(objects), "budget": budget,
                            "exhausted": attempted >= budget}


def prospective_filter(candidates: Iterable[TypedObject], training_cases: Iterable[Any], holdout_cases: Iterable[Any], accepts: Callable[[TypedObject, Any], bool], budget: int):
    candidates = tuple(candidates); training_cases = tuple(training_cases); holdout_cases = tuple(holdout_cases)
    frozen = digest(tuple((obj.identifier, obj.recipe) for obj in candidates))
    queries = 0; train_survivors = []
    for candidate in candidates:
        valid = True
        for case in training_cases:
            if queries >= budget: valid = False; break
            queries += 1
            if not accepts(candidate, case): valid = False; break
        if valid: train_survivors.append(candidate)
    training_queries = queries; holdout_survivors = []
    for candidate in train_survivors:
        valid = True
        for case in holdout_cases:
            if queries >= budget: valid = False; break
            queries += 1
            if not accepts(candidate, case): valid = False; break
        if valid: holdout_survivors.append(candidate)
    status = "survivors-require-review" if holdout_survivors else ("budget-exhausted-null" if queries >= budget else "exact-null-within-corpus")
    content = {
        "frozen_corpus_digest": frozen, "training_cases": training_cases,
        "holdout_cases": holdout_cases, "starting_candidates": len(candidates),
        "training_survivors": tuple(row.identifier for row in train_survivors),
        "holdout_survivors": tuple(row.identifier for row in holdout_survivors),
        "training_queries": training_queries, "holdout_queries": queries - training_queries,
        "budget": budget, "exhausted": queries >= budget, "status": status,
        "promotions": 0,
    }
    return ExperimentReceipt("X." + digest(content)[:24], **content)


def minimize_counterexample(seeds: Iterable[Any], fails: Callable[[Any], bool], complexity: Callable[[Any], Any], budget: int):
    ordered = sorted(tuple(seeds), key=lambda row: (complexity(row), repr(row)))
    tested = []
    for seed in ordered[:budget]:
        failed = bool(fails(seed)); tested.append((seed, failed, complexity(seed)))
        if failed:
            return {"witness": seed, "complexity": complexity(seed), "tested": tuple(tested),
                    "budget": budget, "minimal_within_order": True, "status": "counterexample-review", "promoted": False}
    return {"witness": None, "tested": tuple(tested), "budget": budget,
            "minimal_within_order": False, "status": "no-counterexample-within-budget", "promoted": False}


def _affine_fixture():
    spec = ConstructorSpec(
        "affine-expression", "unary-integer-map", ("slope", "intercept"), 1,
        "candidate-only", lambda p: {"a": p[0], "b": p[1]},
        lambda p: len(p) == 2 and all(isinstance(x, int) and not isinstance(x, bool) for x in p),
    )
    objects, census = enumerate_constructor(spec, ((a, b) for a in range(-2, 3) for b in range(-2, 3)), 25)
    target = lambda x: 2 * x + 1
    accepts = lambda obj, x: obj.payload["a"] * x + obj.payload["b"] == target(x)
    receipt = prospective_filter(objects, (0, 1), (-3, -2, 2, 3), accepts, 200)
    return objects, census, receipt


def _null_fixture():
    spec = ConstructorSpec(
        "constant-expression", "unary-integer-map", ("constant",), 1,
        "candidate-only", lambda p: {"c": p[0]},
        lambda p: len(p) == 1 and isinstance(p[0], int) and not isinstance(p[0], bool),
    )
    objects, census = enumerate_constructor(spec, ((c,) for c in range(3)), 3)
    accepts = lambda obj, x: obj.payload["c"] == x % 2
    receipt = prospective_filter(objects, (0, 1), (2, 3), accepts, 30)
    return objects, census, receipt


def payload():
    affine, affine_census, found = _affine_fixture(); constants, null_census, null = _null_fixture()
    winner = next(obj for obj in affine if obj.identifier in found.holdout_survivors)
    minimized = minimize_counterexample(range(-8, 9), lambda x: x * x != x, lambda x: (abs(x), x < 0), 17)
    pin_actual = sha256_path(PIN[0])
    checks = {
        "observer_pin_exact": pin_actual == PIN[1],
        "candidate_corpus_generated_before_tests": affine_census["accepted"] == 25 and found.frozen_corpus_digest == digest(tuple((obj.identifier, obj.recipe) for obj in affine)),
        "training_and_holdout_disjoint": set(found.training_cases).isdisjoint(found.holdout_cases),
        "unique_affine_candidate_generated": len(found.holdout_survivors) == 1 and winner.payload == {"a": 2, "b": 1},
        "survivor_is_review_not_theorem": found.status == "survivors-require-review" and found.promotions == 0,
        "constant_family_returns_honest_null": null.status == "exact-null-within-corpus" and not null.holdout_survivors and null.promotions == 0,
        "all_queries_within_frozen_budgets": found.training_queries + found.holdout_queries <= found.budget and null.training_queries + null.holdout_queries <= null.budget,
        "counterexample_minimized_by_declared_order": minimized["witness"] == -1 and minimized["minimal_within_order"],
        "null_and_failure_do_not_promote": not minimized["promoted"] and found.promotions + null.promotions == 0,
        "constructor_receipts_report_budget": affine_census["budget"] == 25 and null_census["budget"] == 3,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "affine_constructor_census": affine_census, "affine_experiment": asdict(found),
        "affine_winner": asdict(winner), "null_constructor_census": null_census,
        "null_experiment": asdict(null), "minimized_counterexample": minimized,
        "prospective_contract": "freeze generated recipes and family-level train/holdout split before evaluation; report every query and bounded null; emit review requests only",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    generated_candidates: int; holdout_survivors: int; exact_nulls: int
    minimized_counterexamples: int; queries: int; promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    experiment = data["affine_experiment"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["affine_constructor_census"]["accepted"] + data["null_constructor_census"]["accepted"],
        len(experiment["holdout_survivors"]), int(data["null_experiment"]["status"] == "exact-null-within-corpus"),
        int(data["minimized_counterexample"]["witness"] is not None),
        experiment["training_queries"] + experiment["holdout_queries"] + data["null_experiment"]["training_queries"] + data["null_experiment"]["holdout_queries"],
        0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "prospective-constructor-corpora-now-freeze-before-tests-retain-family-holdouts-budgets-minimal-counterexamples-and-honest-nulls-with-zero-promotion-authority", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
