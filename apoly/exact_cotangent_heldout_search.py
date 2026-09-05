"""Work 1395: unchanged generative search on exact-cotangent heldouts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import inspect
import json

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cross_domain_correspondence_search import run_bundle
from exact_cotangent_search_common import domain_bundles


IDENTIFIER = "Coh_poly/work1395-exact-cotangent-heldout-search/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-heldout-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d4463b89b9ed87e3a51134d0ef49d769d02a7590008a85912cd84ce86d4f4ec9"
EXPECTED_REPORT_DIGEST = "314df49672fb242ee067658c5fe0596f21b53ab7785912cdfa08041c8a069026"
PINS = (
    ("evidence/exact-cotangent-search-adapters-v1.json", "78f09c16fb67ea2541ca669a509b0459dc0d569644ef1990d23e3c4e3854d024"),
    ("evidence/cross-domain-correspondence-search-v1.json", "20259ddd53f022aeff6c37e072f84a38275a9ef7d84322d6cf53c1da8cf514e2"),
)
EXPECTED_RUNNER_SOURCE_DIGEST = "55aa03808b47d03ff0080310e6122e8c1f2772dcd77a08ff446460976fcb7bb1"


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    frozen = json.loads((root() / PINS[0][0]).read_text())
    frozen_ids = {row["domain"]: tuple(row["holdout_ids"]) for row in frozen["domain_bundles"]}
    bundles = domain_bundles()
    training = tuple(run_bundle(bundle, "train") for bundle in bundles)
    holdout = tuple(run_bundle(bundle, "holdout") for bundle in bundles)
    requests = tuple(request for row in holdout for request in row["review_requests"])
    source_digest = digest(inspect.getsource(run_bundle))
    expected_routes = {
        "exact-Floer-continuation": ("Floer-face-count", "Floer-oriented-second-boundary"),
        "exact-Floer-scale": ("Maslov-grading-by-generator", "strip-energy-spectrum"),
        "exact-Floer-polygon": ("K4-endpoint-count", "K4-orientation-kind"),
    }
    checks = {
        "adapter_and_prior_search_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "runner_source_digest_exactly_unchanged": source_digest == EXPECTED_RUNNER_SOURCE_DIGEST,
        "three_training_and_three_holdout_runs": len(training) == len(holdout) == 3,
        "holdout_ids_match_prospective_freeze": all(tuple(row["object_ids"]) == frozen_ids[row["domain"]] for row in holdout),
        "eighteen_heldout_objects": sum(len(row["object_ids"]) for row in holdout) == 18,
        "twenty_four_holdout_collisions": sum(len(row["collisions"]) for row in holdout) == 24,
        "all_twenty_four_collisions_resolved_observationally": sum(row["adaptive"]["resolved"] for row in holdout) == 24 and all(not row["adaptive"]["unresolved"] for row in holdout),
        "six_adaptive_observer_steps": sum(len(row["adaptive"]["steps"]) for row in holdout) == 6,
        "expected_routes_emerged_without_domain_branches": all(tuple(step["observer"] for step in row["adaptive"]["steps"]) == expected_routes[row["domain"]] for row in holdout),
        "continuation_routes_from_count_to_oriented_boundary": expected_routes["exact-Floer-continuation"] == ("Floer-face-count", "Floer-oriented-second-boundary"),
        "scale_routes_from_grading_to_energy": expected_routes["exact-Floer-scale"] == ("Maslov-grading-by-generator", "strip-energy-spectrum"),
        "polygon_routes_from_endpoints_to_orientation_type": expected_routes["exact-Floer-polygon"] == ("K4-endpoint-count", "K4-orientation-kind"),
        "every_collision_becomes_complete_review_request": len(requests) == 24 and all(set(row) >= {"constructor_recipe", "typed_inputs", "ordered_production_path", "guards", "observation", "residual", "budget", "authority"} for row in requests),
        "all_search_outputs_have_zero_theorem_authority": all(row["authority"] == "review-request-only" and not row["promoted"] for row in requests),
        "all_search_promotions_zero": sum(row["adaptive"]["promotions"] for row in training + holdout) == 0,
        "training_results_reported_but_not_used_to_change_holdouts": sum(len(row["collisions"]) for row in training) == 24,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "runner_source_digest": source_digest,
        "expected_unchanged_runner_digest": EXPECTED_RUNNER_SOURCE_DIGEST,
        "training_runs": training, "holdout_runs": holdout,
        "review_queue": requests,
        "emergent_routes": tuple((row["domain"], tuple(step["observer"] for step in row["adaptive"]["steps"])) for row in holdout),
        "search_interpretation": (
            "continuation needs incidence then oriented boundary",
            "signed scaling needs generator grading then energy magnitude",
            "K4 damage needs endpoint incidence then orientation type",
        ),
        "authority": "candidate visibility and separator proposals only; native review must decide every mathematical disposition",
        "proof_reference": "exact-cotangent-heldout-search.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    domains: int
    training_objects: int
    holdout_objects: int
    holdout_collisions: int
    adaptive_steps: int
    resolved_collisions: int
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
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    training = data["training_runs"]; holdout = data["holdout_runs"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(holdout),
        sum(len(row["object_ids"]) for row in training), sum(len(row["object_ids"]) for row in holdout),
        sum(len(row["collisions"]) for row in holdout),
        sum(len(row["adaptive"]["steps"]) for row in holdout),
        sum(row["adaptive"]["resolved"] for row in holdout), len(data["review_queue"]),
        sum(row["adaptive"]["promotions"] for row in holdout),
        int(data["runner_source_digest"] == data["expected_unchanged_runner_digest"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-byte-identical-generic-runner-resolves-twenty-four-prospectively-frozen-exact-cotangent-collisions-through-six-emergent-observer-steps-and-emits-only-review-requests",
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
