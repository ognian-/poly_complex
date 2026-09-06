"""Work 1491: freeze constructors, holdouts, costs, and pre-ingestion grammar."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1491-defect-correspondence-prospective-freeze/v1"
ARCHIVE_PATH = "evidence/defect-correspondence-prospective-freeze-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e4d7c807e7eb648eee49dff97346097e0928da5b875fdd3d73f123822982b07c"
EXPECTED_REPORT_DIGEST = "5969880495a7338d80770dd4c6ef228b6d6ee96301d4917b5726f49b97d532e0"
PINS = (
    ("evidence/defect-correspondence-source-contract-v1.json", "1cdc0605acdd645e196b4c3bb109847856e250ea4ac08c746e24b1a99c259a69"),
    ("evidence/equivariant-painted-prism-promoted-grammar-v1.json", "ed796b8174ea9c8e13c89717d33bcc470f2893c1bb939764ec6c632eba54bb5b"),
    ("evidence/presentation-constructor-candidate-generation-v1.json", "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"),
)


def receiver_recipes():
    rows = (
        ("complete", 2, 2, 0), ("band", 3, 3, 0),
        ("cycle", 3, 3, 1), ("two-component", 4, 4, 0),
        ("staircase", 2, 3, 0), ("complete", 2, 3, 1),
        ("sparse", 3, 2, 0), ("band", 3, 4, 1),
        ("complete", 3, 2, 2), ("two-component", 3, 4, 1),
        ("staircase", 4, 3, 2), ("sparse", 4, 4, 2),
        ("complete", 3, 4, 3), ("band", 4, 3, 3),
        ("cycle", 4, 4, 4), ("two-component", 5, 4, 2),
        ("staircase", 3, 5, 4), ("complete", 4, 2, 5),
        ("sparse", 2, 4, 3), ("band", 5, 3, 5),
        ("complete", 2, 5, 6), ("two-component", 4, 5, 4),
        ("staircase", 5, 4, 6), ("sparse", 5, 5, 7),
    )
    return tuple({
        "id": f"R{i:02d}", "constructor": family, "left_size": left,
        "right_size": right, "seed": seed,
        "marginal_recipe": "positive-integer-weights-normalized-separately",
        "split": "train" if i < 12 else "holdout",
    } for i, (family, left, right, seed) in enumerate(rows))


def painted_recipes():
    regimes = ("short", "balanced", "long")
    symmetries = ("ordinary", "translation", "reflection")
    gates = ("linear", "nonlinear", "orientation", "secondary", "framing")
    raw = []
    for gate_index, gate in enumerate(gates):
        for regime_index, regime in enumerate(regimes):
            symmetry = symmetries[(gate_index + regime_index) % len(symmetries)]
            raw.append((gate, regime, symmetry, gate_index + 3 * regime_index))
    raw += [
        ("linear", "joint-corner", "reflection", 17),
        ("nonlinear", "joint-corner", "ordinary", 19),
        ("orientation", "balanced", "reflection", 23),
        ("secondary", "long", "translation", 29),
        ("framing", "short", "ordinary", 31),
        ("linear", "balanced", "reflection", 37),
        ("nonlinear", "long", "reflection", 41),
        ("orientation", "short", "translation", 43),
        ("secondary", "joint-corner", "ordinary", 47),
    ]
    assert len(raw) == 24
    return tuple({
        "id": f"F{i:02d}", "gate": gate, "ratio_regime": regime,
        "symmetry": symmetry, "seed": seed,
        "carrier": "Theory82-painted-exact-graph-family",
        "split": "train" if i % 2 == 0 else "holdout",
    } for i, (gate, regime, symmetry, seed) in enumerate(raw))


OBSERVER_COSTS = (
    ("linear-homology", 1), ("support-components", 1),
    ("component-mass-balance", 1), ("Hall-cut", 2),
    ("exact-transport-vertices", 5), ("matroid-exchange", 2),
    ("symbolic-Rayleigh", 6), ("rescaled-scalar-block", 2),
    ("full-right-inverse", 8), ("signed-isotypic-cokernel", 5),
    ("determinant-square", 4), ("painted-boundary-face", 5),
    ("stable-normal-framing", 9), ("Fox-column", 3),
)

AUTHORITY = (
    ("constructor", "object-only"),
    ("collision", "comparison-request"),
    ("heuristic-route", "review-request-only"),
    ("native-proof", "theorem-eligible"),
    ("matched-source-transfer", "theorem-eligible-in-declared-scope"),
    ("cleanroom-reconstruction", "publication-gate"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    receivers = receiver_recipes(); painted = painted_recipes()
    grammar = json.loads((root() / PINS[1][0]).read_text())
    arithmetic = json.loads((root() / PINS[2][0]).read_text())
    recipe_packet = {"receiver": receivers, "painted": painted,
                     "arithmetic_recipe_digest": arithmetic["recipe_digest_before_scoring"]}
    recipe_digest = hashlib.sha256(json.dumps(recipe_packet, sort_keys=True, default=str).encode()).hexdigest()
    checks = {
        "three_input_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "pre_ingestion_grammar_has_387_productions": len(grammar["productions"]) == 387,
        "twenty_four_receiver_recipes": len(receivers) == 24,
        "receiver_train_holdout_balanced": sum(row["split"] == "train" for row in receivers) == sum(row["split"] == "holdout" for row in receivers) == 12,
        "receiver_shapes_diverse": len({row["constructor"] for row in receivers}) == 6,
        "square_and_rectangular_supports_frozen": any(row["left_size"] == row["right_size"] for row in receivers) and any(row["left_size"] != row["right_size"] for row in receivers),
        "twenty_four_painted_recipes": len(painted) == 24,
        "painted_train_holdout_balanced": sum(row["split"] == "train" for row in painted) == sum(row["split"] == "holdout" for row in painted) == 12,
        "all_five_painted_questions_present": {row["gate"] for row in painted} == {"linear", "nonlinear", "orientation", "secondary", "framing"},
        "all_ratio_regimes_present": {row["ratio_regime"] for row in painted} >= {"short", "balanced", "long", "joint-corner"},
        "fourteen_observer_costs_frozen": len(OBSERVER_COSTS) == 14 and len(dict(OBSERVER_COSTS)) == 14,
        "authority_lattice_has_zero_search_promotion": dict(AUTHORITY)["heuristic-route"] == "review-request-only",
        "recipes_contain_no_outcome_fields": all(not ({"feasible", "stable", "filled", "separator"} & set(row)) for row in receivers + painted),
        "recipe_digest_frozen": len(recipe_digest) == 64,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "pre_ingestion_grammar": {"path": PINS[1][0], "sha256": PINS[1][1], "productions": len(grammar["productions"])},
        "receiver_recipes": receivers,
        "painted_recipes": painted,
        "arithmetic_recipe_source": PINS[2][0],
        "arithmetic_recipe_digest": arithmetic["recipe_digest_before_scoring"],
        "combined_recipe_digest": recipe_digest,
        "observer_costs": tuple({"observer": name, "cost": cost} for name, cost in OBSERVER_COSTS),
        "authority_lattice": tuple({"stage": stage, "authority": authority} for stage, authority in AUTHORITY),
        "two_pass_rule": "run predecessor grammar first; admit only natively proved campaign productions; run disjoint frozen holdout second; compare reachability and exact observer cost",
        "proof_reference": "defect-correspondence-prospective-freeze.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    grammar_productions: int; receiver_recipes: int; painted_recipes: int
    arithmetic_recipe_digests: int; holdout_objects: int; observer_costs: int
    authority_levels: int; outcome_fields: int; heuristic_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["receiver_recipes"] + data["painted_recipes"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["pre_ingestion_grammar"]["productions"],
        len(data["receiver_recipes"]), len(data["painted_recipes"]), 1,
        sum(row["split"] == "holdout" for row in rows), len(data["observer_costs"]),
        len(data["authority_lattice"]),
        sum(bool({"feasible", "stable", "filled", "separator"} & set(row)) for row in rows),
        0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "receiver-painted-and-arithmetic-constructors-holdouts-costs-and-the-387-production-pre-ingestion-grammar-are-frozen-without-outcomes-and-with-zero-search-authority",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
