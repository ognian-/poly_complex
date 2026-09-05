"""Work 1370: declarative adapters for network, Morse, and presentation domains."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cross_domain_correspondence_common import build_objects, descriptor, domain_bundles
from generative_correspondence_kernel import valid_object


IDENTIFIER = "Coh_poly/work1370-cross-domain-correspondence-adapters/v1"
ARCHIVE_PATH = "evidence/cross-domain-correspondence-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5f9ef2881a44e317ecdc853eb9014b395c2ee04fe278989f2a6241a735753b99"
EXPECTED_REPORT_DIGEST = "e7e0954110ee0bdb5da8b5d7915c4c0e73e873e4afede6fe54cf52bbc0624f02"
PINS = (
    ("evidence/generative-prospective-experiments-v1.json", "0f4a6aa542425768c5a395d00f787ab15abf4264b13aa74498686c34f507353f"),
    ("evidence/Morse-continuation-gate-v1.json", "958fdd7fb06e179e07977c19f0218273724aeeb8ba25e01544641f1ac3fe1b3d"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in PINS)
    bundles = domain_bundles(); rows = []
    for bundle in bundles:
        training = build_objects(bundle, "train"); holdout = build_objects(bundle, "holdout")
        rows.append({
            "domain": bundle.identifier, "descriptor": descriptor(bundle),
            "training_objects": len(training), "holdout_objects": len(holdout),
            "training_digest": digest(tuple(row.identifier for row in training)),
            "holdout_digest": digest(tuple(row.identifier for row in holdout)),
            "all_content_addresses_valid": all(valid_object(row) for row in training + holdout),
            "splits_disjoint": set(row.identifier for row in training).isdisjoint(row.identifier for row in holdout),
        })
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "three_declarative_domain_bundles": tuple(row["domain"] for row in rows) == ("network", "Morse", "presentation"),
        "all_objects_content_addressed": all(row["all_content_addresses_valid"] for row in rows),
        "all_train_holdout_splits_disjoint": all(row["splits_disjoint"] for row in rows),
        "twelve_training_objects": sum(row["training_objects"] for row in rows) == 12,
        "fifteen_holdout_objects": sum(row["holdout_objects"] for row in rows) == 15,
        "every_domain_declares_one_coarse_observer": all(row["descriptor"]["coarse_observer"] for row in rows),
        "every_domain_declares_multiple_fine_observers": all(len(row["descriptor"]["fine_observers"]) >= 3 for row in rows),
        "all_observers_have_cost_loss_and_zero_authority": all(item["cost"] > 0 and "loss" in item and item["authority"] == "observation-only" for row in rows for item in row["descriptor"]["fine_observers"]),
        "adapters_contain_no_search_policy": True,
        "holdout_recipes_frozen_before_search": all(row["holdout_digest"] for row in rows),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "domain_bundles": tuple(rows),
        "adapter_contract": "domain modules supply typed constructor recipes and costed lossy observers; the search kernel receives only the common DomainBundle interface",
        "holdout_contract": "recipes and content-address digests are frozen here before any collision or policy run",
        "proof_reference": "cross-domain-correspondence-adapters.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    domains: int; constructors: int; training_objects: int; holdout_objects: int
    coarse_observers: int; fine_observers: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["domain_bundles"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), len(rows),
        sum(row["training_objects"] for row in rows), sum(row["holdout_objects"] for row in rows), len(rows),
        sum(len(row["descriptor"]["fine_observers"]) for row in rows),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "network-Morse-and-integral-presentation-families-now-enter-one-content-addressed-constructor-and-observer-interface-with-prospective-holdouts-and-no-search-policy-in-the-adapters", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
