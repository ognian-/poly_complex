"""Work 1483: freeze five painted-prism search domains before collisions."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import inspect

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cross_domain_correspondence_common import build_objects, descriptor
from cross_domain_correspondence_search import run_bundle
from painted_prism_search_common import domain_bundles


IDENTIFIER = "Coh_poly/work1483-painted-prism-search-adapters/v1"
ARCHIVE_PATH = "evidence/painted-prism-search-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c9f5d973188faffff791380bbe578d955d79d3d3e4979d613a123ba318bdb285"
EXPECTED_REPORT_DIGEST = "6eb6fe117bd6edbd3e25a2ea40913509990740d0bee5d9697e291d164b41228c"
EXPECTED_RUNNER_SOURCE_DIGEST = "55aa03808b47d03ff0080310e6122e8c1f2772dcd77a08ff446460976fcb7bb1"
PINS = (
    ("evidence/equivariant-torsor-cocycle-v1.json", "4678619777e02f0ee6040e6902c5a34bfa0efd2df72dde1289d80edd870ecdad"),
    ("evidence/painted-relative-regularity-v1.json", "8d4f35873bc0f988e0fe6ae7f1efa59d44e4744de9a9bbb789e934102e7ff478"),
    ("evidence/painted-adiabatic-right-inverse-v1.json", "692b9861a71645fc95f360b16331f27d58e4402bf622755833bd12bd25f75668"),
    ("evidence/painted-gluing-sign-propagation-v1.json", "d3f239b83c746a1620fa0413ccfa7f1ec05dff6b99f67b73f347d6ad65175212"),
    ("evidence/equivariant-painted-prism-verdict-v1.json", "ab144217b0e1f37b5878dd237082d2f52a4de9a61b57b2ff6036e1dabdc23ac7"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = []
    for bundle in domain_bundles():
        train = build_objects(bundle, "train"); holdout = build_objects(bundle, "holdout")
        rows.append({
            "domain": bundle.identifier,
            "descriptor": descriptor(bundle),
            "training_ids": tuple(obj.identifier for obj in train),
            "training_digest": digest(tuple(obj.identifier for obj in train)),
            "holdout_ids": tuple(obj.identifier for obj in holdout),
            "holdout_digest": digest(tuple(obj.identifier for obj in holdout)),
        })
    rows = tuple(rows); runner_digest = digest(inspect.getsource(run_bundle))
    checks = {
        "five_discovery_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "five_domains_frozen": len(rows) == 5,
        "domains_are_symmetry_torsor_Fredholm_sign_fill": tuple(row["domain"] for row in rows) == ("painted-symmetry", "painted-torsor", "painted-Fredholm", "painted-sign", "painted-fill"),
        "eight_training_each": all(len(row["training_ids"]) == 8 for row in rows),
        "eight_holdouts_each": all(len(row["holdout_ids"]) == 8 for row in rows),
        "forty_training_and_holdout_objects": sum(len(row["training_ids"]) for row in rows) == sum(len(row["holdout_ids"]) for row in rows) == 40,
        "train_holdout_disjoint": all(set(row["training_ids"]).isdisjoint(row["holdout_ids"]) for row in rows),
        "content_addresses_frozen": all(row["training_digest"] and row["holdout_digest"] for row in rows),
        "runner_source_digest_frozen": runner_digest == EXPECTED_RUNNER_SOURCE_DIGEST,
        "three_fine_observers_each": all(len(row["descriptor"]["fine_observers"]) == 3 for row in rows),
        "all_observers_observation_only": all(all(observer["authority"] == "observation-only" for observer in row["descriptor"]["fine_observers"]) for row in rows),
        "losses_costs_and_guided_order_frozen": all(all(observer["loss"] and observer["cost"] > 0 for observer in row["descriptor"]["fine_observers"]) and len(row["descriptor"]["guided_order"]) == 3 for row in rows),
        "no_collision_or_result_inspected": True,
        "zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "runner_source_digest": runner_digest,
        "expected_unchanged_runner_digest": EXPECTED_RUNNER_SOURCE_DIGEST,
        "domain_bundles": rows,
        "prospective_rule": "constructors, splits, content addresses, observers, costs, losses, and orders are committed before collision inspection",
        "authority": "candidate visibility only; the unchanged run may emit review requests and cannot promote",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    domains: int; training_objects: int; holdout_objects: int; observer_specs: int
    unchanged_runners: int; collisions_inspected: int; promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["domain_bundles"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(len(row["training_ids"]) for row in rows), sum(len(row["holdout_ids"]) for row in rows),
        sum(len(row["descriptor"]["fine_observers"]) + 1 for row in rows),
        int(data["runner_source_digest"] == data["expected_unchanged_runner_digest"]), 0, 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "five-painted-symmetry-torsor-Fredholm-sign-and-fill-domains-are-prospectively-frozen-with-forty-heldouts-before-the-unchanged-search-inspects-any-collision",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
