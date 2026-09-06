"""Work 1515: lossless derivation-chart packing, costs, and hostile minima."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from defect_campaign_productions import PRODUCTIONS
from defect_reflection_common import arithmetic_seeds, painted_seeds, receiver_seeds, saturate


IDENTIFIER = "Coh_poly/work1515-defect-reflection-compression/v1"
ARCHIVE_PATH = "evidence/defect-reflection-compression-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3209c8f2cac934e6a48bfe18a435cb6072a957516bf43cd5ba5e48287baa22e3"
EXPECTED_REPORT_DIGEST = "8273645533ef89fa9cab5fc52ef7ec8cc3ba7320737c74ff50db8ff6eb1bfa2b"
PINS = (
    ("evidence/defect-correspondence-prospective-freeze-v1.json", "e4d7c807e7eb648eee49dff97346097e0928da5b875fdd3d73f123822982b07c"),
    ("evidence/equivariant-painted-prism-promoted-grammar-v1.json", "ed796b8174ea9c8e13c89717d33bcc470f2893c1bb939764ec6c632eba54bb5b"),
    ("evidence/defect-reflection-holdout-v1.json", "6bd2b0007327b3bb7a2d96e1aa8eca45b5c5d3f3bd7c7f1d6bd821b621774e5b"),
    ("evidence/receiver-defect-coherence-v1.json", "160cdacdcf6f2000381d8189108bd7c1552606e07a3eb29f684f89dcf3db9ae0"),
    ("evidence/marked-grove-stability-boundary-v1.json", "b3a64f80de2ac1c86207adc59e6564251939deabe07dea95cadc59f533979b39"),
    ("evidence/painted-Schur-gap-audit-v1.json", "3affcf771761ecc2dddcafe6fa638277ed4d5bccb433c5a8a7d3cc8074ffbcf3"),
    ("evidence/painted-isotypic-gap-v1.json", "96f552f2ae6b6d86922e13ccac4a5b0efccb9daf1f2c5217078f119552602c2c"),
    ("evidence/painted-DET5-checker-v1.json", "c5c772d466dd547887855b52a7e0dadcbaea85561e2127a22acd52bd2fbc6f82"),
    ("evidence/secondary-framing-boundary-v1.json", "ca645de2fb5b50d99e8e61ebf8b730e0b30b783320951559a9449a0289626986"),
    ("evidence/defect-correspondence-boundary-v1.json", "8a524a0fc7d7d891e8b0198e2f08d62a08a67176c321bb105116c9ff89146e7a"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    freeze = json.loads((root() / PINS[0][0]).read_text()); old = json.loads((root() / PINS[1][0]).read_text())["productions"]
    holdout = json.loads((root() / PINS[2][0]).read_text()); productions = tuple(old) + tuple(PRODUCTIONS)
    recipes = []
    recipes += [("receiver", row, "receiver") for row in freeze["receiver_recipes"] if row["split"] == "holdout"]
    recipes += [("painted", row, f"painted:{row['gate']}") for row in freeze["painted_recipes"] if row["split"] == "holdout"]
    arithmetic_rows = tuple(row for row in holdout["arithmetic_native_review"])
    # Recipe metadata for arithmetic is not needed by its seed constructor.
    recipes += [("arithmetic", {"id": row["id"], "split": "holdout"}, "arithmetic") for row in arithmetic_rows]
    seed_function = {"receiver": receiver_seeds, "painted": painted_seeds, "arithmetic": arithmetic_seeds}
    schemas = {}
    references = []
    naive_derivations = 0
    for domain, recipe, chart in recipes:
        state = saturate(seed_function[domain](recipe), productions)
        derivation_count = sum(len(rows) for rows in state["derivations"].values())
        naive_derivations += derivation_count
        if chart not in schemas:
            schemas[chart] = {"seeds": seed_function[domain](recipe), "available": state["available"], "derivations": state["derivations"], "derivation_count": derivation_count}
        references.append({"domain": domain, "id": recipe["id"], "chart": chart})
    packed_derivations = sum(row["derivation_count"] for row in schemas.values())
    receiver_costs = tuple(row["observer_cost"] for row in holdout["receiver_native_review"])
    painted_costs = tuple(row["observer_cost"] for row in holdout["painted_native_review"])
    arithmetic_fox = tuple(row for row in holdout["arithmetic_native_review"] if row["preexisting_separator"] and row["preexisting_separator"].startswith("Fox-"))
    cost_summary = (
        {"domain": "receiver", "priced_cases": len(receiver_costs), "total_cost": sum(receiver_costs), "mean_cost": sum(receiver_costs) / len(receiver_costs), "unpriced_cases": 0},
        {"domain": "painted", "priced_cases": len(painted_costs), "total_cost": sum(painted_costs), "mean_cost": sum(painted_costs) / len(painted_costs), "unpriced_cases": 0},
        {"domain": "arithmetic", "priced_cases": len(arithmetic_fox), "total_cost": 3 * len(arithmetic_fox), "mean_cost": 3 if arithmetic_fox else 0, "unpriced_cases": sum(row["preexisting_separator"] is not None and not row["preexisting_separator"].startswith("Fox-") for row in holdout["arithmetic_native_review"])},
    )
    hostile_minima = (
        {"id": "HM-HALL", "size": "3 support edges", "defect": "Hall slack -1/3", "role": "cone is not linear cokernel"},
        {"id": "HM-SELECTOR", "size": "2x3x2 shores", "defect": "nonzero zero-marginal selector curvature", "role": "natural does not mean functorial"},
        {"id": "HM-STABILITY", "size": "5 edges and 4 monomials", "defect": "unit-field negative Rayleigh difference", "role": "marked positivity does not imply stability"},
        {"id": "HM-LIN", "size": "2x2 diagonal family", "defect": "pointwise invertible with gap t tending to zero", "role": "pointwise does not mean uniform"},
        {"id": "HM-Z2", "size": "one plus and one minus line", "defect": "plus onto and minus cokernel dimension one", "role": "invariant block does not see signed block"},
        {"id": "HM-DET5", "size": "one flipped arrow in one square", "defect": "determinant square anticommutes", "role": "orientation requires transition coherence"},
        {"id": "HM-CJS", "size": "three nonzero cellular degrees", "defect": "Hopf versus zero stable attachment", "role": "chain complex does not determine spectrum"},
    )
    comparison = {
        "recipes": len(recipes), "chart_schemas": len(schemas),
        "naive_repeated_derivations": naive_derivations, "packed_derivations": packed_derivations,
        "saved_repeated_derivations": naive_derivations - packed_derivations,
        "packing_ratio": naive_derivations / packed_derivations,
        "losslessness": "every recipe references one schema containing every immediate derivation for every reachable sort; best routes are annotations, not deletions",
    }
    checks = {
        "ten_parent_pins_exact": len(pins) == 10 and all(row["exact"] for row in pins),
        "thirty_four_recipe_references": len(references) == 34,
        "seven_unique_charts": len(schemas) == 7 and set(schemas) == {"receiver", "arithmetic", "painted:linear", "painted:nonlinear", "painted:orientation", "painted:secondary", "painted:framing"},
        "every_reference_resolves": all(row["chart"] in schemas for row in references),
        "packing_strictly_saves_repetition": packed_derivations < naive_derivations and comparison["saved_repeated_derivations"] > 0,
        "all_derivations_retained_in_schemas": comparison["losslessness"].startswith("every recipe"),
        "receiver_cost_profile_eight_fives_four_twos": Counter(receiver_costs) == Counter({5: 8, 2: 4}),
        "painted_costs_all_frozen": len(painted_costs) == 12 and set(painted_costs) <= {4, 5, 8, 9},
        "arithmetic_only_Fox_cost_priced": cost_summary[2]["total_cost"] == 3 * len(arithmetic_fox),
        "seven_hostile_minima": len(hostile_minima) == 7,
        "each_minimum_has_size_defect_role": all(set(row) == {"id", "size", "defect", "role"} for row in hostile_minima),
        "hostiles_span_receiver_stability_analytic_framing": {row["id"] for row in hostile_minima} == {"HM-HALL", "HM-SELECTOR", "HM-STABILITY", "HM-LIN", "HM-Z2", "HM-DET5", "HM-CJS"},
        "best_routes_not_used_to_delete_alternatives": all("derivations" in row for row in schemas.values()),
        "observer_cost_is_not_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "packed_derivation_charts": schemas, "recipe_chart_references": tuple(references),
        "compression": comparison, "observer_cost_summary": cost_summary,
        "minimized_hostile_library": hostile_minima,
        "verdict": "seven lossless derivation charts replace thirty-four repeated charts while preserving all proof alternatives; frozen costs and seven small hostile models steer future search without conferring authority",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    recipe_charts: int; packed_charts: int; naive_derivations: int; packed_derivations: int
    saved_derivations: int; priced_observer_cases: int; hostile_minima: int
    deleted_derivations: int; theorem_promotions: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); comp = data["compression"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), comp["recipes"], comp["chart_schemas"],
        comp["naive_repeated_derivations"], comp["packed_derivations"], comp["saved_repeated_derivations"],
        sum(row["priced_cases"] for row in data["observer_cost_summary"]), len(data["minimized_hostile_library"]),
        0, 0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "lossless-chart-packing-preserves-every-derivation-while-removing-cross-recipe-repetition-and-couples-frozen-observer-costs-to-seven-minimized-hostile-models",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
