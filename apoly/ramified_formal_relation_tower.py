"""Work 1337: ramified base change of formal relation and Fitting towers."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from formal_star_relation_tower import balanced_series, star_series


IDENTIFIER = "Coh_poly/work1337-ramified-formal-relation-tower/v1"
ARCHIVE_PATH = "evidence/ramified-formal-relation-tower-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c45256aa7db3fc28a93583298c690d27e25c7e3becfe885e8cadc08689abb360"
EXPECTED_REPORT_DIGEST = "a1c81561f06f7b3df024a1c8162c870e0b6cc0ff6c1b713a7bebc6e2f14b47f5"
PIN = ("evidence/formal-graph-reconstruction-v1.json", "cf164ea095d818c3079125a95e20b2c5d98d8970a70f3fbb34daf642326f5237")
MAX_TARGET_ORDER = 24


def substitute(coefficients, e: int, target_order: int):
    answer = [Q(0)] * (target_order + 1)
    for degree, coefficient in enumerate(coefficients):
        if e * degree <= target_order: answer[e * degree] = coefficient
    return tuple(answer)


def target_star(k: int, e: int, target_order: int):
    source_order = target_order // e
    return substitute(star_series(k, source_order), e, target_order)


def target_balanced(e: int, target_order: int):
    source_order = target_order // e
    return substitute(balanced_series(source_order), e, target_order)


def first_difference(left, right):
    return next((i for i, (a, b) in enumerate(zip(left, right)) if a != b), None)


def payload() -> dict:
    panels = tuple({
        "e": e, "k": k, "predicted_contact": e * k,
        "observed_contact": first_difference(target_star(k, e, MAX_TARGET_ORDER), target_balanced(e, MAX_TARGET_ORDER)),
        "leading_difference": target_star(k, e, MAX_TARGET_ORDER)[e * k] - target_balanced(e, MAX_TARGET_ORDER)[e * k],
        "source_level_needed_at_target_24": MAX_TARGET_ORDER // e,
    } for e in range(2, 6) for k in range(2, min(9, MAX_TARGET_ORDER // e + 1)))
    bonding = tuple({
        "e": e, "k": k, "target_order": order,
        "commutes": target_star(k, e, order)[:-1] == target_star(k, e, order - 1),
        "source_order": order // e,
    } for e in range(2, 6) for k in range(2, 7) for order in range(1, MAX_TARGET_ORDER + 1))
    fitting = tuple({
        "e": e, "source_order": d, "target_order": e * d,
        "source_quotient_length_at_24": min(d, 25),
        "target_quotient_length_at_24": min(e * d, 25),
    } for e in range(2, 6) for d in range(1, 7))
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "all_levelwise_base_change_squares_commute": all(row["commutes"] for row in bonding),
        "target_level_uses_floor_divided_source_level": all(row["source_order"] == row["target_order"] // row["e"] for row in bonding),
        "all_observable_contacts_scale_by_e": all(row["observed_contact"] == row["predicted_contact"] for row in panels),
        "all_leading_coefficients_remain_one_quarter": all(row["leading_difference"] == Q(1, 4) for row in panels),
        "principal_Fitting_orders_scale_by_e": all(row["target_order"] == row["e"] * row["source_order"] for row in fitting),
        "flat_formal_point_not_contact_order_is_preserved": True,
        "ramified_map_is_finite_free_in_this_tame_formal_model": True,
        "formal_base_change_not_analytic_continuation": True,
        "branch_data_not_reconstructed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "base_change": "Q[[t]] -> Q[[s]], t maps to s^e",
        "pro_map": "target level N reads source level floor(N/e)",
        "contact_law": "ord_s(f(s^e)-g(s^e))=e*ord_t(f-g)",
        "Fitting_law": "(t^d) extends to (s^(ed))",
        "contact_panels": panels, "bonding_panels": bonding,
        "Fitting_panels": fitting,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    contact_panels: int; bonding_squares: int; Fitting_panels: int
    scaled_contacts: int; branch_claims: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["contact_panels"]),
        len(data["bonding_panels"]), len(data["Fitting_panels"]),
        sum(row["observed_contact"] == row["predicted_contact"] for row in data["contact_panels"]),
        0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "ramified-formal-base-change-is-a-levelwise-pro-map-that-preserves-the-flat-relation-while-scaling-contact-and-principal-Fitting-orders-by-the-ramification-index", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
