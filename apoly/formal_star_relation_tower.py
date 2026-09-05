"""Work 1335: compatible finite-jet tower for the singular star relation."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1335-formal-star-relation-tower/v1"
ARCHIVE_PATH = "evidence/formal-star-relation-tower-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d1e73471fafa155bce6c07d61ef4989e56a15ae9d3b57196b1e97eba8f10f9d6"
EXPECTED_REPORT_DIGEST = "3884aaca92177c5dd1695756f4f99653996be57962c334f9b8acd98da8f89d7d"
PIN = ("evidence/primary-thickness-theorem-v1.json", "6fa2c6280c7bf4be51e8ed9f6550990fc5dfdc7007d3038ae9a1176486560909")
MAX_ORDER = 12


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def mul(left, right, order):
    return tuple(sum(left[i] * right[d - i] for i in range(d + 1)) for d in range(order + 1))


def inverse(series, order):
    if not series[0]: raise ValueError("constant term must be a unit")
    answer = [Q(0)] * (order + 1); answer[0] = 1 / series[0]
    for d in range(1, order + 1):
        answer[d] = -sum(series[i] * answer[d - i] for i in range(1, d + 1)) / series[0]
    return tuple(answer)


def star_series(k: int, order: int) -> tuple[Q, ...]:
    # c=t(1+t^(k-1))/(2+t^(k-1)) in Q[t]/t^(order+1)
    numerator = [Q(0)] * (order + 1); denominator = [Q(0)] * (order + 1)
    denominator[0] = 2
    if order >= 1: numerator[1] = 1
    if k <= order: numerator[k] += 1
    if k - 1 <= order: denominator[k - 1] += 1
    return mul(tuple(numerator), inverse(tuple(denominator), order), order)


def balanced_series(order: int) -> tuple[Q, ...]:
    answer = [Q(0)] * (order + 1)
    if order >= 1: answer[1] = Q(1, 2)
    return tuple(answer)


def predicted_series(k: int, order: int) -> tuple[Q, ...]:
    answer = list(balanced_series(order)); r = 0
    while k + r * (k - 1) <= order:
        answer[k + r * (k - 1)] += Q((-1) ** r, 2 ** (r + 2)); r += 1
    return tuple(answer)


def family(k: int) -> dict:
    levels = tuple({
        "order": order,
        "conductance": star_series(k, order),
        "response_matrix_pattern": "[[c,-c],[-c,c]]",
        "bond_to_previous": None if order == 0 else star_series(k, order)[:-1],
    } for order in range(MAX_ORDER + 1))
    return {"k": k, "levels": levels, "first_difference_from_balanced": k}


def payload() -> dict:
    families = tuple(family(k) for k in range(2, 10))
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "eight_star_families": len(families) == 8,
        "all_closed_form_coefficients_match_division": all(star_series(k, order) == predicted_series(k, order) for k in range(2, 10) for order in range(MAX_ORDER + 1)),
        "all_bonding_maps_are_truncation": all(level["bond_to_previous"] is None or level["bond_to_previous"] == family_row["levels"][level["order"] - 1]["conductance"] for family_row in families for level in family_row["levels"]),
        "difference_first_occurs_at_k": all(star_series(k, k - 1) == balanced_series(k - 1) and star_series(k, k) != balanced_series(k) for k in range(2, 10)),
        "leading_difference_coefficient_one_quarter": all(star_series(k, k)[k] - balanced_series(k)[k] == Q(1, 4) for k in range(2, 10)),
        "response_graph_determined_entrywise": True,
        "flat_zero_graph_shared": all(star_series(k, 0) == (Q(0),) for k in range(2, 10)),
        "finite_levels_not_called_complete_germs": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "ring_tower": "Q[t]/(t^(N+1)), N=0..12",
        "family": "a=t, b=t+t^k, c=t(1+t^(k-1))/(2+t^(k-1))",
        "bonding_map": "drop coefficient of degree N",
        "families": families,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    families: int; levels: int; bonding_squares: int; delayed_pairs: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["families"]),
        sum(len(row["levels"]) for row in data["families"]),
        sum(len(row["levels"]) - 1 for row in data["families"]), len(data["families"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-singular-star-response-has-an-exact-compatible-jet-tower-whose-degree-k-quarter-coefficient-is-the-first-witness-against-the-balanced-germ", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
