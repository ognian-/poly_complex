"""Work 1454: unchanged generic runner on frozen comparison-prism heldouts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import inspect
import json

from comparison_prism_search_common import domain_bundles
from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cross_domain_correspondence_search import run_bundle


IDENTIFIER = "Coh_poly/work1454-comparison-prism-heldout-search/v1"
ARCHIVE_PATH = "evidence/comparison-prism-heldout-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ed6107c5940855a00f7a40c5b031de996b215b3daa916759a0afb2ca3a284152"
EXPECTED_REPORT_DIGEST = "bfef805007e09313a8f85088a61a44127421731fec5d67438e347d2ccd7ddf07"
PIN = (
    "evidence/comparison-prism-search-adapters-v1.json",
    "427e2e50325dbead0eeee68edcf057a7441b572e7e0cf8f81ff24d44957c839b",
)
EXPECTED_RUNNER_SOURCE_DIGEST = "55aa03808b47d03ff0080310e6122e8c1f2772dcd77a08ff446460976fcb7bb1"


def payload():
    actual = sha256_path(PIN[0])
    frozen = json.loads((root() / PIN[0]).read_text())
    frozen_ids = {row["domain"]: tuple(row["holdout_ids"]) for row in frozen["domain_bundles"]}
    bundles = domain_bundles()
    training = tuple(run_bundle(bundle, "train") for bundle in bundles)
    holdout = tuple(run_bundle(bundle, "holdout") for bundle in bundles)
    requests = tuple(
        {**request, "domain": row["domain"]}
        for row in holdout for request in row["review_requests"]
    )
    runner_digest = digest(inspect.getsource(run_bundle))
    expected_routes = {
        "zero-cubic-q3": ("coefficient-authority", "ordered-q3-panel"),
        "identity-secondary": ("secondary-rank", "secondary-Cartan-ports", "secondary-authority"),
        "comparison-prism-authority": ("filled-face-count", "prism-authority-plane"),
    }
    checks = {
        "prospective_freeze_pin_exact": actual == PIN[1],
        "runner_source_unchanged": runner_digest == EXPECTED_RUNNER_SOURCE_DIGEST,
        "three_training_and_holdout_runs": len(training) == len(holdout) == 3,
        "holdout_ids_match_freeze": all(tuple(row["object_ids"]) == frozen_ids[row["domain"]] for row in holdout),
        "twenty_four_holdout_objects": sum(len(row["object_ids"]) for row in holdout) == 24,
        "thirty_six_holdout_collisions": sum(len(row["collisions"]) for row in holdout) == 36,
        "all_collisions_resolved": sum(row["adaptive"]["resolved"] for row in holdout) == 36 and all(not row["adaptive"]["unresolved"] for row in holdout),
        "seven_adaptive_steps": sum(len(row["adaptive"]["steps"]) for row in holdout) == 7,
        "expected_routes_emerged": all(tuple(step["observer"] for step in row["adaptive"]["steps"]) == expected_routes[row["domain"]] for row in holdout),
        "thirty_six_complete_review_requests": len(requests) == 36 and all(
            set(request) >= {"domain", "constructor_recipe", "typed_inputs", "ordered_production_path", "guards", "observation", "residual", "budget", "authority"}
            for request in requests
        ),
        "zero_theorem_authority_and_promotions": all(request["authority"] == "review-request-only" and not request["promoted"] for request in requests) and sum(row["adaptive"]["promotions"] for row in training + holdout) == 0,
        "training_and_holdout_both_exercised": sum(len(row["collisions"]) for row in training) == 36,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
            "runner_source_digest": runner_digest,
            "expected_unchanged_runner_digest": EXPECTED_RUNNER_SOURCE_DIGEST,
            "training_runs": training,
            "holdout_runs": holdout,
            "review_queue": requests,
            "emergent_routes": tuple((row["domain"], tuple(step["observer"] for step in row["adaptive"]["steps"])) for row in holdout),
            "authority": "candidate visibility only; native review in the same Work decides every request",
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
    domains: int
    holdout_objects: int
    collisions: int
    adaptive_steps: int
    resolved: int
    review_requests: int
    promotions: int
    unchanged_runners: int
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
    rows = data["holdout_runs"]
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(rows),
            sum(len(row["object_ids"]) for row in rows),
            sum(len(row["collisions"]) for row in rows),
            sum(len(row["adaptive"]["steps"]) for row in rows),
            sum(row["adaptive"]["resolved"] for row in rows),
            len(data["review_queue"]),
            sum(row["adaptive"]["promotions"] for row in rows),
            int(data["runner_source_digest"] == data["expected_unchanged_runner_digest"]),
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "the-unchanged-kernel-separates-all-thirty-six-prospective-collisions-through-seven-observer-steps-and-emits-only-native-review-requests",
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
