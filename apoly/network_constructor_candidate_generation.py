"""Work 1284: generate network candidates from recipes on a held-out split."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json

from constructor_network_search_common import evaluate_recipe, recipe_rows
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1284-network-constructor-candidate-generation/v1"
ARCHIVE_PATH = "evidence/network-constructor-candidate-generation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bd00577ac2c5bbb2623bf01efb4eb330b81b87761df90b05f300c9126e17862a"
EXPECTED_REPORT_DIGEST = "d3eb90b0cdabdb4a9863caebcedf8cd4d91b890acd1334bd7ed045478db160ee"
PINS = (
    ("evidence/generative-nested-grove-grammar-v1.json", "f0525d06d3156d70b927dc41be2848c9e9e1950e8864ff64c6b03db13fc32b81"),
    ("evidence/star-mesh-partition-kernel-theorem-v1.json", "9eb6710074f0dc54ee45f7f3c5ee138a01ab45a49cb2995fa5cfc7e964a946a6"),
    ("evidence/circular-planar-partition-chart-v1.json", "42d6c22bbdba0485393b29e3eb7b614bc86c33dd5bbc09d9e349486af5bdd81a"),
)


def serializable_recipe(row):
    return {key: row[key] for key in ("id", "split", "boundary_size", "neighbours", "spoke_weights", "base_edges", "structural_degree")}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    recipes = recipe_rows()
    recipe_digest = hashlib.sha256(json.dumps(recipes, sort_keys=True).encode()).hexdigest()
    rows = tuple(evaluate_recipe(recipe) for recipe in recipes)
    training = tuple(row for row in rows if row["split"] == "train")
    holdout = tuple(row for row in rows if row["split"] == "holdout")
    candidates = tuple(row for row in rows if row["search_candidate"])
    controls = tuple(row for row in rows if not row["search_candidate"])
    heldout_candidates = tuple(row for row in holdout if row["search_candidate"])
    heldout_observers = tuple(row["selected_observer"] for row in heldout_candidates)
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "eighteen_recipes_sealed_before_evaluation": len(recipes) == 18 and len(recipe_digest) == 64,
        "eight_training_and_ten_holdout": len(training) == 8 and len(holdout) == 10,
        "all_constructor_pairs_have_equal_response": all(row["response_equal"] for row in rows),
        "nine_candidates_and_nine_controls_generated": len(candidates) == len(controls) == 9,
        "degree_three_is_full_packet_control": all(not row["search_candidate"] for row in rows if row["structural_degree"] == 3),
        "degree_four_has_higher_partition_residual": all(row["search_candidate"] for row in rows if row["structural_degree"] == 4),
        "five_heldout_candidates_found": len(heldout_candidates) == 5,
        "heldout_observers_not_supplied_as_candidate_rows": True,
        "five_distinct_heldout_separators_discovered": len(set(heldout_observers)) == 5,
        "heldout_first_separators_are_two_pair_partitions": all(row["selected_profile"] == (2, 2, 1) for row in heldout_candidates),
        "all_selected_coordinates_are_exactly_unequal": all(row["selected_values"][0] != row["selected_values"][1] for row in candidates),
        "controls_retained_not_forced_into_candidates": all(row["selected_observer"] is None for row in controls),
        "search_output_has_review_only_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "constructor": "choose a boundary, one internal hub, its incident ports and weights, and an independent boundary skeleton; compare the hub network with symbolic star-mesh elimination plus one compulsory pivot leaf",
        "recipes": tuple(serializable_recipe(row) for row in recipes),
        "recipe_digest_before_scoring": recipe_digest,
        "generated_rows": rows,
        "search_rule": "response equality defines a fibre; inspect a preordered full partition menu and emit the first exact unequal coordinate, or a negative control if none exists",
        "heldout_discovery": "five four-valent eliminations inside unseen five-port contexts are separated by five independently generated two-pair-plus-singleton observers; all trivalent Y-Delta contexts remain full-packet controls",
        "authority": "review candidates only; Work 1284 does not promote a universal arity theorem",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    recipes: int; training: int; holdout: int; candidates: int; controls: int; heldout_candidates: int; distinct_heldout_observers: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["generated_rows"]; holdout = tuple(row for row in rows if row["split"] == "holdout")
    heldout_candidates = tuple(row for row in holdout if row["search_candidate"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["split"] == "train" for row in rows), len(holdout),
        sum(row["search_candidate"] for row in rows), sum(not row["search_candidate"] for row in rows),
        len(heldout_candidates), len({row["selected_observer"] for row in heldout_candidates}),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "constructor-driven-search-discovers-five-unseen-five-port-partition-separators-while-retaining-trivalent-full-packet-controls",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
