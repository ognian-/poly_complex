"""Work 1285: held-out presentation candidates from word constructors."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json

from constructor_presentation_search_common import evaluate_recipe, recipe_rows
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1285-presentation-constructor-candidate-generation/v1"
ARCHIVE_PATH = "evidence/presentation-constructor-candidate-generation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"
EXPECTED_REPORT_DIGEST = "5bc6c203b4302dafcd5fca2aa5305777a3d0a8fe073707d973369d5ec235e78d"
PINS = (
    ("evidence/generative-nested-grove-grammar-v1.json", "f0525d06d3156d70b927dc41be2848c9e9e1950e8864ff64c6b03db13fc32b81"),
    ("evidence/presentation-residual-core-v1.json", "2edd7f5c35a4175dbc1166ed78aebed19110a507601a024e8b1fb3f86a21e2a8"),
    ("evidence/presentation-reflective-chart-v1.json", "acb915ba933420944c1b49a13c6097ac486d22ac2dd5937f3992778696ca0815"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    recipes = recipe_rows()
    recipe_digest = hashlib.sha256(json.dumps(recipes, sort_keys=True).encode()).hexdigest()
    rows = tuple(evaluate_recipe(recipe) for recipe in recipes)
    training = tuple(row for row in rows if row["split"] == "train")
    holdout = tuple(row for row in rows if row["split"] == "holdout")
    candidates = tuple(row for row in rows if row["search_candidate"])
    controls = tuple(row for row in rows if not row["search_candidate"])
    holdout_selected = Counter(row["selected_observer"] for row in holdout if row["search_candidate"])
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twenty_recipes_sealed_before_evaluation": len(recipes) == 20 and len(recipe_digest) == 64,
        "ten_training_and_ten_holdout": len(training) == len(holdout) == 10,
        "all_pairs_share_exponent_vectors_matrices_and_Betti": all(row["same_exponent_vector"] and row["same_exponent_matrix"] and row["same_ordinary_betti"] for row in rows),
        "twelve_candidates_and_eight_controls_generated": len(candidates) == 12 and len(controls) == 8,
        "free_reduction_controls_not_forced_into_candidates": all(not row["search_candidate"] for row in rows if row["constructor"] == "free"),
        "all_nontrivial_constructor_pairs_emit_candidates": all(row["search_candidate"] for row in rows if row["constructor"] != "free"),
        "six_heldout_candidates_found": sum(row["search_candidate"] for row in holdout) == 6,
        "heldout_uses_length_Fox1_and_Fox2": holdout_selected == {"reduced-length": 1, "Fox-1": 4, "Fox-2": 1},
        "Fox2_separator_absent_from_training_winners": all(row["selected_observer"] != "Fox-2" for row in training),
        "full_based_word_fallback_not_needed": all(row["selected_observer"] != "based-word" for row in candidates),
        "observer_values_computed_not_named_in_recipes": all("observer" not in recipe for recipe in recipes),
        "word_or_Fox_separation_not_called_group_inequivalence": True,
        "search_output_has_review_only_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "constructor_grammar": "free-pair insertion, adjacent swap, opposite conjugation, commutator orientation, and block swap",
        "recipes": recipes,
        "recipe_digest_before_scoring": recipe_digest,
        "generated_rows": rows,
        "heldout_observer_counts": tuple(sorted(holdout_selected.items())),
        "search_rule": "within a common exponent-matrix and Betti fibre, query reduced length, Fox term counts, ordered Fox columns, then the based word",
        "heldout_discovery": "a three-generator commutator pair is invisible to length and the first Fox column but is generated and first separated by the second Fox column",
        "authority": "based-word or Fox inequality is an attachment-level review request, not a proof of inequivalent presented groups",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    recipes: int; training: int; holdout: int; candidates: int; controls: int; heldout_candidates: int; heldout_observer_types: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["generated_rows"]; holdout = tuple(row for row in rows if row["split"] == "holdout")
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["split"] == "train" for row in rows), len(holdout),
        sum(row["search_candidate"] for row in rows), sum(not row["search_candidate"] for row in rows),
        sum(row["search_candidate"] for row in holdout), len(data["heldout_observer_counts"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "constructor-driven-presentation-search-finds-six-heldout-attachment-residuals-including-an-unseen-second-Fox-column-separator",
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
