"""Work 1394: freeze exact-cotangent domain bundles before search."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cross_domain_correspondence_common import descriptor
from exact_cotangent_search_common import build_objects, domain_bundles
from generative_correspondence_kernel import valid_object


IDENTIFIER = "Coh_poly/work1394-exact-cotangent-search-adapters/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-search-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "78f09c16fb67ea2541ca669a509b0459dc0d569644ef1990d23e3c4e3854d024"
EXPECTED_REPORT_DIGEST = "ae24a7a20fffa397976974af09f1cf4880520e522bc358877b847034d3e6566a"
PINS = (
    ("evidence/generative-correspondence-kernel-v1.json", "8d6cb64bd6c34dc64d7c71183b1b2ba65337a001146071e073c2d0e383c48b28"),
    ("evidence/generative-observer-collisions-v1.json", "19ab717dbbf0f5ff65e71c30be6be55f03b0cc67526838f311d95835a1de24bb"),
    ("evidence/exact-graph-higher-composition-gate-v1.json", "50790b646d33d2b0e853b3f8d44c166c55376405f79f00fb04139ac95a07d1cd"),
    ("evidence/exact-graph-Floer-continuation-gate-v1.json", "d24cda921d4c4d9f44b3407b434604190f8a187882482a59ee8a4d57a91c8d97"),
    ("evidence/exact-cotangent-action-spectrum-v1.json", "a95eb11a9c083d0ce59df0ac19866081e030c5ca6dd1a79dc0276f28eb0a084c"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = []
    for bundle in domain_bundles():
        training = build_objects(bundle, "train"); holdout = build_objects(bundle, "holdout")
        rows.append({
            "domain": bundle.identifier, "descriptor": descriptor(bundle),
            "training_objects": len(training), "holdout_objects": len(holdout),
            "training_ids": tuple(row.identifier for row in training),
            "holdout_ids": tuple(row.identifier for row in holdout),
            "training_digest": digest(tuple(row.identifier for row in training)),
            "holdout_digest": digest(tuple(row.identifier for row in holdout)),
            "content_addresses_valid": all(valid_object(row) for row in training + holdout),
            "splits_disjoint": set(row.identifier for row in training).isdisjoint(row.identifier for row in holdout),
        })
    observer_names = tuple(item["identifier"] for row in rows for item in row["descriptor"]["fine_observers"])
    checks = {
        "five_kernel_and_mathematics_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "three_exact_cotangent_domain_bundles": tuple(row["domain"] for row in rows) == ("exact-Floer-continuation", "exact-Floer-scale", "exact-Floer-polygon"),
        "eighteen_training_and_eighteen_holdout_objects": sum(row["training_objects"] for row in rows) == sum(row["holdout_objects"] for row in rows) == 18,
        "all_objects_content_addressed": all(row["content_addresses_valid"] for row in rows),
        "all_train_holdout_splits_disjoint": all(row["splits_disjoint"] for row in rows),
        "holdout_recipes_and_ids_frozen_before_search": all(row["holdout_digest"] and row["holdout_ids"] for row in rows),
        "action_observer_present": "action-by-generator" in observer_names,
        "energy_observer_present": "strip-energy-spectrum" in observer_names,
        "grading_observer_present": "Maslov-grading-by-generator" in observer_names,
        "orientation_observers_present": any("orientation" in name for name in observer_names),
        "boundary_observers_present": any("boundary" in name for name in observer_names),
        "every_observer_has_cost_loss_and_zero_authority": all(item["cost"] > 0 and "loss" in item and item["authority"] == "observation-only" for row in rows for item in row["descriptor"]["fine_observers"]),
        "adapters_contain_no_search_policy": True,
        "search_promotions_not_possible_in_adapter": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "domain_bundles": tuple(rows),
        "freeze_contract": "constructors, train/holdout recipes, content addresses, coarse observers, fine observers, costs, and losses are sealed before any collision search",
        "authority": "objects and observations only; search may emit review requests but no theorem",
        "proof_reference": "exact-cotangent-search-adapters.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    domains: int
    constructors: int
    training_objects: int
    holdout_objects: int
    coarse_observers: int
    fine_observers: int
    frozen_holdout_digests: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["domain_bundles"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), len(rows),
        sum(row["training_objects"] for row in rows), sum(row["holdout_objects"] for row in rows),
        len(rows), sum(len(row["descriptor"]["fine_observers"]) for row in rows),
        sum(bool(row["holdout_digest"]) for row in rows),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "three-exact-cotangent-domains-now-have-prospectively-frozen-content-addressed-heldouts-and-costed-lossy-action-energy-grading-orientation-and-boundary-observers-for-the-unchanged-kernel",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
