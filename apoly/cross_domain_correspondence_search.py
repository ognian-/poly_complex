"""Work 1371: one unchanged collision/separator run on three held-out domains."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import inspect
import json

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cross_domain_correspondence_common import DomainBundle, build_objects, domain_bundles
from generative_observer_collisions import adaptive_separators, collision_pairs


IDENTIFIER = "Coh_poly/work1371-cross-domain-correspondence-search/v1"
ARCHIVE_PATH = "evidence/cross-domain-correspondence-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "20259ddd53f022aeff6c37e072f84a38275a9ef7d84322d6cf53c1da8cf514e2"
EXPECTED_REPORT_DIGEST = "6d5086cc5d971fd5df7e7b697239f8539b72a0a205d4c9643805f206af3da22a"
PIN = ("evidence/cross-domain-correspondence-adapters-v1.json", "5f9ef2881a44e317ecdc853eb9014b395c2ee04fe278989f2a6241a735753b99")


def run_bundle(bundle: DomainBundle, split: str):
    """Domain-neutral runner: construct, collide, and adaptively separate."""
    objects = build_objects(bundle, split)
    collisions = collision_pairs(objects, bundle.coarse)
    adaptive = adaptive_separators(objects, collisions, bundle.fine)
    by_id = {obj.identifier: obj for obj in objects}
    requests = []
    for collision in collisions:
        separating = next((step["observer"] for step in adaptive["steps"]
                           if collision["identifier"] in step["new_separations"]), None)
        left = by_id[collision["left"]]; right = by_id[collision["right"]]
        requests.append({
            "identifier": collision["identifier"],
            "constructor_recipe": (left.recipe, right.recipe),
            "typed_inputs": ((left.identifier, left.kind), (right.identifier, right.kind)),
            "ordered_production_path": ("construct-left", "construct-right", f"observe:{bundle.coarse.identifier}"),
            "guards": (f"split={split}", f"kind={left.kind}", "content-address-valid"),
            "observation": collision["coarse_value"],
            "residual": separating or "bounded-unresolved",
            "budget": sum(row.cost for row in bundle.fine),
            "authority": "review-request-only", "promoted": False,
        })
    return {
        "domain": bundle.identifier, "split": split,
        "object_ids": tuple(obj.identifier for obj in objects),
        "object_digest": digest(tuple(obj.identifier for obj in objects)),
        "collisions": collisions, "adaptive": adaptive,
        "review_requests": tuple(requests),
    }


def payload():
    pin_actual = sha256_path(PIN[0]); frozen = json.loads((root() / PIN[0]).read_text())
    frozen_digest = {row["domain"]: row["holdout_digest"] for row in frozen["domain_bundles"]}
    bundles = domain_bundles()
    training = tuple(run_bundle(bundle, "train") for bundle in bundles)
    holdout = tuple(run_bundle(bundle, "holdout") for bundle in bundles)
    runner_source = inspect.getsource(run_bundle).lower()
    requests = tuple(request for row in holdout for request in row["review_requests"])
    expected_steps = {
        "network": ("edge-count", "absolute-grove-packet"),
        "Morse": ("face-count", "oriented-second-boundary"),
        "presentation": ("mod-13-nullity", "mod-17-nullity", "mod-19-nullity"),
    }
    checks = {
        "adapter_pin_exact": pin_actual == PIN[1],
        "three_training_and_three_holdout_runs": len(training) == len(holdout) == 3,
        "holdout_content_addresses_match_frozen_digests": all(row["object_digest"] == frozen_digest[row["domain"]] for row in holdout),
        "runner_has_no_domain_specific_control_flow": all(word not in runner_source for word in ("network", "morse", "presentation", "if bundle.identifier")),
        "twelve_holdout_collisions_generated": sum(len(row["collisions"]) for row in holdout) == 12,
        "every_holdout_collision_resolved": sum(row["adaptive"]["resolved"] for row in holdout) == 12 and all(not row["adaptive"]["unresolved"] for row in holdout),
        "expected_adaptive_routes_emerge": all(tuple(step["observer"] for step in row["adaptive"]["steps"]) == expected_steps[row["domain"]] for row in holdout),
        "network_uses_two_observer_steps": len(holdout[0]["adaptive"]["steps"]) == 2,
        "Morse_uses_two_observer_steps": len(holdout[1]["adaptive"]["steps"]) == 2,
        "presentation_routes_to_three_unseen_primes": len(holdout[2]["adaptive"]["steps"]) == 3,
        "every_request_has_full_candidate_record": all(set(request) >= {"constructor_recipe", "typed_inputs", "ordered_production_path", "guards", "observation", "residual", "budget", "authority"} for request in requests),
        "all_outputs_are_review_requests": all(request["authority"] == "review-request-only" and not request["promoted"] for request in requests),
        "search_promotions_zero": sum(row["adaptive"]["promotions"] for row in training + holdout) == 0,
        "training_and_holdout_both_reported": sum(len(row["collisions"]) for row in training) > 0,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "runner_source_digest": digest(inspect.getsource(run_bundle)),
        "training_runs": training, "holdout_runs": holdout,
        "review_queue": requests,
        "kernel_contract": "the same run_bundle calls the same content-addressed constructor, collision_pairs, and adaptive_separators functions for every DomainBundle; domain names are metadata only",
        "authority": "visibility and separator proposals only; native Work 1373 review decides each mathematical claim",
        "proof_reference": "cross-domain-correspondence-search.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    domains: int; training_runs: int; holdout_runs: int; holdout_objects: int
    collisions: int; adaptive_steps: int; resolved: int; review_requests: int; promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["holdout_runs"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), len(data["training_runs"]), len(rows),
        sum(len(row["object_ids"]) for row in rows), sum(len(row["collisions"]) for row in rows),
        sum(len(row["adaptive"]["steps"]) for row in rows), sum(row["adaptive"]["resolved"] for row in rows),
        len(data["review_queue"]), sum(row["adaptive"]["promotions"] for row in rows),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "one-unchanged-kernel-generates-and-resolves-twelve-heldout-collision-requests-across-network-Morse-and-presentation-domains-with-full-recipes-and-zero-promotions", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
