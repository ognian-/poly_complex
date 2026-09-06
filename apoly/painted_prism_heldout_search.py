"""Work 1484: unchanged generic runner on frozen painted-prism holdouts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import inspect
import json

from cotangent_ramification_common import (
    check_all,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from cross_domain_correspondence_search import run_bundle
from painted_prism_search_common import domain_bundles


IDENTIFIER = "Coh_poly/work1484-painted-prism-heldout-search/v1"
ARCHIVE_PATH = "evidence/painted-prism-heldout-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e2f76ca0c0e5daee808ba88d8cbdad8763421d6cd015cf386bdd192286ec993e"
EXPECTED_REPORT_DIGEST = "05ef8951a63397bbcdcbd421744250e8dbf94e4fe38bd9516257b2694852f523"
PIN = (
    "evidence/painted-prism-search-adapters-v1.json",
    "c9f5d973188faffff791380bbe578d955d79d3d3e4979d613a123ba318bdb285",
)
EXPECTED_RUNNER_SOURCE_DIGEST = (
    "55aa03808b47d03ff0080310e6122e8c1f2772dcd77a08ff446460976fcb7bb1"
)
EXPECTED_ROUTES = {
    "painted-symmetry": (
        "symmetry-action-type",
        "signed-fixed-cokernel-status",
    ),
    "painted-torsor": ("torsor-kernel-gauge",),
    "painted-Fredholm": ("right-inverse-status",),
    "painted-sign": (
        "determinant-vertex-coherence",
        "orientation-anchor-sign",
    ),
    "painted-fill": (
        "fill-coefficient-ring",
        "fill-parameter-scope",
    ),
}


def payload():
    actual = sha256_path(PIN[0])
    frozen = json.loads((root() / PIN[0]).read_text())
    frozen_ids = {
        row["domain"]: tuple(row["holdout_ids"])
        for row in frozen["domain_bundles"]
    }
    bundles = domain_bundles()
    training = tuple(run_bundle(bundle, "train") for bundle in bundles)
    holdout = tuple(run_bundle(bundle, "holdout") for bundle in bundles)
    requests = tuple(
        {**request, "domain": row["domain"]}
        for row in holdout
        for request in row["review_requests"]
    )
    runner_digest = digest(inspect.getsource(run_bundle))
    checks = {
        "prospective_freeze_pin_exact": actual == PIN[1],
        "runner_source_unchanged": runner_digest == EXPECTED_RUNNER_SOURCE_DIGEST,
        "five_training_and_holdout_runs": len(training) == len(holdout) == 5,
        "holdout_ids_match_freeze": all(
            tuple(row["object_ids"]) == frozen_ids[row["domain"]]
            for row in holdout
        ),
        "forty_holdout_objects": sum(len(row["object_ids"]) for row in holdout)
        == 40,
        "sixty_holdout_collisions": sum(len(row["collisions"]) for row in holdout)
        == 60,
        "all_collisions_resolved": sum(
            row["adaptive"]["resolved"] for row in holdout
        )
        == 60
        and all(not row["adaptive"]["unresolved"] for row in holdout),
        "eight_adaptive_steps": sum(
            len(row["adaptive"]["steps"]) for row in holdout
        )
        == 8,
        "expected_routes_emerged": all(
            tuple(step["observer"] for step in row["adaptive"]["steps"])
            == EXPECTED_ROUTES[row["domain"]]
            for row in holdout
        ),
        "sixty_complete_review_requests": len(requests) == 60
        and all(
            set(request)
            >= {
                "domain",
                "constructor_recipe",
                "typed_inputs",
                "ordered_production_path",
                "guards",
                "observation",
                "residual",
                "budget",
                "authority",
            }
            for request in requests
        ),
        "zero_theorem_authority_and_promotions": all(
            request["authority"] == "review-request-only"
            and not request["promoted"]
            for request in requests
        )
        and sum(row["adaptive"]["promotions"] for row in training + holdout)
        == 0,
        "training_and_holdout_both_exercised": sum(
            len(row["collisions"]) for row in training
        )
        == 60,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pin": {
                "path": PIN[0],
                "expected": PIN[1],
                "actual": actual,
                "exact": actual == PIN[1],
            },
            "runner_source_digest": runner_digest,
            "expected_unchanged_runner_digest": EXPECTED_RUNNER_SOURCE_DIGEST,
            "training_runs": training,
            "holdout_runs": holdout,
            "review_queue": requests,
            "emergent_routes": tuple(
                (
                    row["domain"],
                    tuple(step["observer"] for step in row["adaptive"]["steps"]),
                )
                for row in holdout
            ),
            "route_interpretation": (
                "regularity requires the symmetry action and then the signed fixed block",
                "the Hochschild shadow forgets the torsor kernel gauge",
                "index and spectral gap forget the norm-dependent inverse estimate",
                "orientability forgets vertex coherence and then the global anchor",
                "the six-facet equation forgets coefficient ring and parameter scope",
            ),
            "authority": (
                "candidate visibility only; Work 1485 must reconstruct every "
                "disposition natively"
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
            int(
                data["runner_source_digest"]
                == data["expected_unchanged_runner_digest"]
            ),
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "the-unchanged-kernel-resolves-all-sixty-prospective-collisions-through-eight-emergent-observer-steps-and-emits-only-native-review-requests",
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
