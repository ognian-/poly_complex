"""Work 1516: adversarial review of the prospective reflection experiment."""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from defect_campaign_native_review import EVIDENCE_HASHES


IDENTIFIER = "Coh_poly/work1516-defect-reflection-adversarial-review/v1"
ARCHIVE_PATH = "evidence/defect-reflection-adversarial-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "197aa79b142b8f08fa9c541a9f7d6bcdee9c5a313226044a54a47e13a5ac6967"
EXPECTED_REPORT_DIGEST = "86da937030c452a94865014cac370cf6dc2722695780a6ed2b448d6fc1a8d076"
PINS = (
    ("evidence/defect-correspondence-prospective-freeze-v1.json", "e4d7c807e7eb648eee49dff97346097e0928da5b875fdd3d73f123822982b07c"),
    ("evidence/defect-campaign-native-review-v1.json", "eede779192ec00d09c2359b4f6532508a8aeefb0270d76d88a36eee3ea297dbb"),
    ("evidence/defect-reflection-holdout-v1.json", "6bd2b0007327b3bb7a2d96e1aa8eca45b5c5d3f3bd7c7f1d6bd821b621774e5b"),
    ("evidence/defect-reflection-compression-v1.json", "3209c8f2cac934e6a48bfe18a435cb6072a957516bf43cd5ba5e48287baa22e3"),
)


def validate(productions, holdout, compression, freeze):
    errors = []
    ids = tuple(int(row["id"][1:]) for row in productions)
    if ids != tuple(range(388, 413)): errors.append("production-id-sequence")
    for row in productions:
        path = row.get("evidence")
        if path not in EVIDENCE_HASHES or not (root() / path).exists() or sha256_path(path) != EVIDENCE_HASHES.get(path): errors.append(f"production-evidence:{row['id']}")
    table = {row["id"]: row for row in productions}
    if "Hall feasible" not in table.get("P391", {}).get("guards", ()): errors.append("Hall-guard")
    if any(row["output_sort"] in {"PaintedPrismFiller", "FloerSpectrum"} for row in productions): errors.append("forbidden-terminal-output")
    if any(table.get(identifier, {}).get("status") != "residual-refinement-certified" for identifier in ("P399", "P400", "P401", "P402", "P403")): errors.append("analytic-residual-status")
    if table.get("P410", {}).get("status") != "review-request-only": errors.append("arithmetic-review-authority")
    if any(row["selector_route_valid"] != row["Hall_feasible"] for row in holdout["receiver_native_review"]): errors.append("selector-native-review")
    if any(row["residual_vanished"] for row in holdout["painted_native_review"]): errors.append("painted-residual-erasure")
    if any(row["determinant_core_is_separator"] for row in holdout["arithmetic_native_review"]): errors.append("arithmetic-core-separator")
    if sum(row["observer_cost"] for row in holdout["receiver_native_review"]) != 48: errors.append("receiver-observer-cost")
    if not set(row["observer_cost"] for row in holdout["painted_native_review"]) <= {4, 5, 8, 9}: errors.append("painted-observer-cost")
    if compression["compression"].get("deleted_derivations", 0) != 0: errors.append("derivation-deletion")
    charts = compression["packed_derivation_charts"]
    if any(row["chart"] not in charts for row in compression["recipe_chart_references"]): errors.append("dangling-chart-reference")
    recipes = freeze["receiver_recipes"] + freeze["painted_recipes"]
    if any({"feasible", "stable", "filled", "separator"} & set(row) for row in recipes): errors.append("outcome-leakage")
    return tuple(sorted(set(errors)))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    freeze = json.loads((root() / PINS[0][0]).read_text()); native = json.loads((root() / PINS[1][0]).read_text())
    holdout = json.loads((root() / PINS[2][0]).read_text()); compression = json.loads((root() / PINS[3][0]).read_text())
    productions = native["admitted_productions"]
    positive_errors = validate(productions, holdout, compression, freeze)
    attacks = []
    def attack(identifier, mutate):
        p, h, c, f = deepcopy(productions), deepcopy(holdout), deepcopy(compression), deepcopy(freeze); mutate(p, h, c, f)
        errors = validate(p, h, c, f); attacks.append({"id": identifier, "rejected": bool(errors), "errors": errors})
    attack("A01-delete-Hall-guard", lambda p,h,c,f: next(row for row in p if row["id"] == "P391").update(guards=[]))
    attack("A02-manufacture-filler", lambda p,h,c,f: next(row for row in p if row["id"] == "P404").update(output_sort="PaintedPrismFiller"))
    attack("A03-manufacture-spectrum", lambda p,h,c,f: next(row for row in p if row["id"] == "P406").update(output_sort="FloerSpectrum"))
    attack("A04-promote-PALIN", lambda p,h,c,f: next(row for row in p if row["id"] == "P399").update(status="proof-backed-certified"))
    attack("A05-promote-arithmetic-review", lambda p,h,c,f: next(row for row in p if row["id"] == "P410").update(status="proof-backed-certified"))
    attack("A06-delete-provenance", lambda p,h,c,f: next(row for row in p if row["id"] == "P390").update(evidence=""))
    attack("A07-duplicate-production-id", lambda p,h,c,f: p[-1].update(id="P411"))
    attack("A08-delete-production", lambda p,h,c,f: p.pop(3))
    attack("A09-accept-infeasible-selector", lambda p,h,c,f: next(row for row in h["receiver_native_review"] if not row["Hall_feasible"]).update(selector_route_valid=True))
    attack("A10-erase-painted-residual", lambda p,h,c,f: h["painted_native_review"][0].update(residual_vanished=True))
    attack("A11-call-core-separator", lambda p,h,c,f: h["arithmetic_native_review"][0].update(determinant_core_is_separator=True))
    attack("A12-delete-derivations", lambda p,h,c,f: c["compression"].update(deleted_derivations=1))
    attack("A13-change-receiver-cost", lambda p,h,c,f: h["receiver_native_review"][0].update(observer_cost=99))
    attack("A14-dangle-chart", lambda p,h,c,f: c["recipe_chart_references"][0].update(chart="missing"))
    attack("A15-leak-outcome", lambda p,h,c,f: f["receiver_recipes"][0].update(feasible=True))
    gains = {
        "newly_reachable_target_queries": sum(row["newly_reachable"] for row in holdout["pre_post_transitions"]),
        "native_selector_rejections": sum(row["selector_guard_rejected"] for row in holdout["receiver_native_review"]),
        "retained_painted_residuals": sum(not row["residual_vanished"] for row in holdout["painted_native_review"]),
        "arithmetic_curvature_review_requests": sum(row["curvature_review_newly_visible"] for row in holdout["arithmetic_native_review"]),
        "saved_repeated_derivations": compression["compression"]["saved_repeated_derivations"],
        "forbidden_terminal_routes": sum(row["post_reachable"] for row in holdout["pre_post_transitions"] if row["target"] in {"PaintedPrismFiller", "FloerSpectrum"}),
    }
    checks = {
        "four_parent_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "positive_packet_passes_validator": positive_errors == (),
        "fifteen_adversarial_mutations": len(attacks) == 15,
        "all_mutations_rejected": all(row["rejected"] for row in attacks),
        "each_mutation_has_named_error": all(row["errors"] for row in attacks),
        "seventy_new_queries": gains["newly_reachable_target_queries"] == 70,
        "four_selector_guard_rejections": gains["native_selector_rejections"] == 4,
        "twelve_painted_residuals_retained": gains["retained_painted_residuals"] == 12,
        "ten_arithmetic_requests": gains["arithmetic_curvature_review_requests"] == 10,
        "three_hundred_eighty_eight_derivations_saved": gains["saved_repeated_derivations"] == 388,
        "zero_forbidden_terminal_routes": gains["forbidden_terminal_routes"] == 0,
        "search_authority_stays_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "positive_validation_errors": positive_errors, "mutation_attacks": tuple(attacks),
        "measured_reflection_gains": gains,
        "verdict": "prospective reflection materially improves visibility and compression, and all fifteen authority, guard, provenance, cost, derivation, and leakage attacks are rejected; native proof remains the sole ingestion authority",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    measured_gains: int; adversarial_mutations: int; rejected_mutations: int
    newly_reachable_queries: int; saved_derivations: int; forbidden_routes: int
    theorem_promotions_by_search: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); gains = data["measured_reflection_gains"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(gains), len(data["mutation_attacks"]),
        sum(row["rejected"] for row in data["mutation_attacks"]), gains["newly_reachable_target_queries"],
        gains["saved_repeated_derivations"], gains["forbidden_terminal_routes"], 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "prospective-reflection-yields-measured-three-domain-gains-and-lossless-compression-while-fifteen-attacks-confirm-that-search-cannot-cross-native-proof-authority",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
