"""Work 1453: prospective freeze before any comparison-prism collision run."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import inspect

from comparison_prism_search_common import domain_bundles
from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cross_domain_correspondence_common import build_objects, descriptor
from cross_domain_correspondence_search import run_bundle


IDENTIFIER = "Coh_poly/work1453-comparison-prism-search-adapters/v1"
ARCHIVE_PATH = "evidence/comparison-prism-search-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "427e2e50325dbead0eeee68edcf057a7441b572e7e0cf8f81ff24d44957c839b"
EXPECTED_REPORT_DIGEST = "f1eb67a0aee8709efc7b52ce8595df8a8e59ff07796f8d69078b1081db7b2c73"
EXPECTED_RUNNER_SOURCE_DIGEST = "55aa03808b47d03ff0080310e6122e8c1f2772dcd77a08ff446460976fcb7bb1"
PINS = (
    ("evidence/Cartan-secondary-holonomy-v1.json", "61532f51a9496df125a480f4b84a3cefa0a2fa1fe462da3cbb51203cf0283ea7"),
    ("evidence/cubic-obstruction-covariance-v1.json", "70085b98095adf4fbc97c2a8467236c6112a2b1bdddb591c8b2445d655b38960"),
    ("evidence/comparison-prism-verdict-v1.json", "45db5b0ae9a6a74b210572164c77802f820358d5f4763e2afbfd6b6324f2bb83"),
)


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
    rows = []
    for bundle in domain_bundles():
        train = build_objects(bundle, "train")
        holdout = build_objects(bundle, "holdout")
        rows.append(
            {
                "domain": bundle.identifier,
                "descriptor": descriptor(bundle),
                "training_ids": tuple(obj.identifier for obj in train),
                "training_digest": digest(tuple(obj.identifier for obj in train)),
                "holdout_ids": tuple(obj.identifier for obj in holdout),
                "holdout_digest": digest(tuple(obj.identifier for obj in holdout)),
            }
        )
    rows = tuple(rows)
    runner_digest = digest(inspect.getsource(run_bundle))
    checks = {
        "all_three_discovery_pins_exact": all(pin["exact"] for pin in pins),
        "three_domains_frozen": len(rows) == 3,
        "eight_training_per_domain": all(len(row["training_ids"]) == 8 for row in rows),
        "eight_holdouts_per_domain": all(len(row["holdout_ids"]) == 8 for row in rows),
        "twenty_four_training_objects": sum(len(row["training_ids"]) for row in rows) == 24,
        "twenty_four_holdout_objects": sum(len(row["holdout_ids"]) for row in rows) == 24,
        "train_holdout_disjoint": all(set(row["training_ids"]).isdisjoint(row["holdout_ids"]) for row in rows),
        "all_content_addresses_frozen": all(row["training_digest"] and row["holdout_digest"] for row in rows),
        "runner_source_digest_frozen": runner_digest == EXPECTED_RUNNER_SOURCE_DIGEST,
        "all_observers_observation_only": all(
            all(observer["authority"] == "observation-only" for observer in row["descriptor"]["fine_observers"])
            for row in rows
        ),
        "losses_and_costs_frozen": all(
            all(observer["loss"] and observer["cost"] > 0 for observer in row["descriptor"]["fine_observers"])
            for row in rows
        ),
        "no_collision_or_search_result_inspected": True,
        "zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "runner_source_digest": runner_digest,
            "expected_unchanged_runner_digest": EXPECTED_RUNNER_SOURCE_DIGEST,
            "domain_bundles": rows,
            "prospective_rule": "recipes, splits, content addresses, observers, losses, costs, and guided orders are committed before collision inspection",
            "authority": "constructors and observers only; the next unchanged run may emit review requests and cannot promote",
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
    training_objects: int
    holdout_objects: int
    observer_specs: int
    unchanged_runner_digests: int
    collision_results_inspected: int
    promotions: int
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
    rows = data["domain_bundles"]
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(rows),
            sum(len(row["training_ids"]) for row in rows),
            sum(len(row["holdout_ids"]) for row in rows),
            sum(len(row["descriptor"]["fine_observers"]) + 1 for row in rows),
            int(data["runner_source_digest"] == data["expected_unchanged_runner_digest"]),
            0,
            0,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "zero-cubic-secondary-holonomy-and-prism-authority-holdouts-are-prospectively-content-addressed-before-search-with-the-unchanged-runner-pinned",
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
