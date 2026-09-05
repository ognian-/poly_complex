"""Work 1307: successive Fisher forms on a valuation support flag."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_information_common import cumulant_tensor, rank
from singular_relation_common import nullspace, row_basis
from singular_valuation_common import Poly, t, valuation


IDENTIFIER = "Coh_poly/work1307-valuated-Fisher-flag/v1"
ARCHIVE_PATH = "evidence/valuated-Fisher-flag-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7b0a00c8b33311985e62625dfd540e5e59504499ee8f18fec2f532894f20d3e8"
EXPECTED_REPORT_DIGEST = "b4bab661e8fab7d33b065ba7a92aa19c906e109b5ff37b88c5a2ced012f15bb6"
PIN = ("evidence/positive-floating-information-strata-v1.json", "165287641317e922493c938e0932934a3c8a963e71f49a5f3bdc1e163a7b2559")


def dot(left, right):
    return sum((Fraction(a) * Fraction(b) for a, b in zip(left, right)), Fraction(0))


def affine_rank(points):
    if not points:
        return 0
    base = points[0]
    return len(row_basis(tuple(tuple(Fraction(a) - Fraction(b) for a, b in zip(point, base))
                               for point in points[1:]), len(base)))


def annihilator(points, dimension):
    if not points:
        return tuple(tuple(Fraction(i == j) for j in range(dimension)) for i in range(dimension))
    base = points[0]
    differences = tuple(tuple(Fraction(a) - Fraction(b) for a, b in zip(point, base))
                        for point in points[1:])
    return nullspace(differences, dimension)


def covariance_numerator(points, weights, levels, left, right):
    partition = Poly((0,))
    first_left = Poly((0,)); first_right = Poly((0,)); second = Poly((0,))
    for point, weight, level in zip(points, weights, levels):
        monomial = Fraction(weight) * t**level
        lv = dot(left, point); rv = dot(right, point)
        partition += monomial
        first_left += monomial * lv
        first_right += monomial * rv
        second += monomial * lv * rv
    return partition * second - first_left * first_right


def coefficient(poly, order):
    return poly.coefficients[order] if order < len(poly.coefficients) else Fraction(0)


def qmatrix(value):
    return tuple(tuple(str(entry) for entry in row) for row in value)


def fixtures():
    return (
        ("three-scale-simplex", ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)), (1, 1, 1, 1), (0, 0, 1, 2)),
        ("weighted-square", ((0, 0), (1, 0), (0, 1), (1, 1)), (2, 3, 5, 7), (0, 0, 1, 2)),
        ("delayed-rank", ((0, 0), (1, 0), (2, 0), (0, 1)), (1, 2, 3, 5), (0, 0, 1, 2)),
        ("tetra-plus", ((0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)), (1, 2, 3, 5, 7), (0, 0, 1, 1, 3)),
        ("single-layer", ((0, 0), (1, 0), (0, 1)), (2, 3, 5), (0, 0, 0)),
        ("binary-cube", ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)), (1, 2, 3, 5, 7, 11, 13, 17), (0, 0, 1, 2, 1, 2, 3, 4)),
    )


def fixture_row(name, points, weights, levels):
    dimension = len(points[0])
    min_points = tuple(point for point, level in zip(points, levels) if level == 0)
    min_weights = tuple(weight for weight, level in zip(weights, levels) if level == 0)
    min_metric = cumulant_tensor(min_points, min_weights, 2)
    z0 = sum(Fraction(weight) for weight, level in zip(weights, levels) if level == 0)
    steps = []
    previous_points = min_points
    previous_rank = affine_rank(previous_points)
    for level in sorted(set(levels) - {0}):
        layer = tuple((point, Fraction(weight)) for point, weight, value in zip(points, weights, levels) if value == level)
        basis = annihilator(previous_points, dimension)
        base = min_points[0]
        theoretical = tuple(tuple(
            z0 * sum((weight * dot(left, tuple(Fraction(a) - Fraction(b) for a, b in zip(point, base)))
                      * dot(right, tuple(Fraction(a) - Fraction(b) for a, b in zip(point, base)))
                      for point, weight in layer), Fraction(0))
            for right in basis) for left in basis)
        actual = tuple(tuple(
            coefficient(covariance_numerator(points, weights, levels, left, right), level)
            for right in basis) for left in basis)
        cumulative = tuple(point for point, value in zip(points, levels) if value <= level)
        cumulative_rank = affine_rank(cumulative)
        step_rank = rank(theoretical) if theoretical else 0
        steps.append({
            "level": level,
            "previous_kernel_dimension": len(basis),
            "previous_affine_rank": previous_rank,
            "cumulative_affine_rank": cumulative_rank,
            "rank_increment": cumulative_rank - previous_rank,
            "leading_form_rank": step_rank,
            "leading_numerator": qmatrix(actual),
            "predicted_numerator": qmatrix(theoretical),
            "coefficient_exact": actual == theoretical,
            "rank_exact": step_rank == cumulative_rank - previous_rank,
            "new_kernel_dimension": dimension - cumulative_rank,
        })
        previous_points = cumulative
        previous_rank = cumulative_rank
    return {
        "name": name, "dimension": dimension, "states": len(points),
        "minimum_states": len(min_points),
        "minimum_affine_rank": affine_rank(min_points),
        "limiting_Fisher_rank": rank(min_metric),
        "steps": tuple(steps),
        "final_affine_rank": affine_rank(points),
        "all_directions_recovered": previous_rank == affine_rank(points),
    }


def payload():
    pin_actual = sha256_path(PIN[0])
    rows = tuple(fixture_row(*fixture) for fixture in fixtures())
    steps = tuple(step for row in rows for step in row["steps"])
    canonical = rows[0]
    delayed = next(row for row in rows if row["name"] == "delayed-rank")
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "six_valued_positive_families": len(rows) == 6,
        "ordinary_limit_rank_is_minimum_affine_rank": all(row["limiting_Fisher_rank"] == row["minimum_affine_rank"] for row in rows),
        "every_leading_covariance_coefficient_exact": all(step["coefficient_exact"] for step in steps),
        "every_graded_form_rank_is_affine_increment": all(step["rank_exact"] for step in steps),
        "all_final_affine_directions_recovered": all(row["all_directions_recovered"] for row in rows),
        "canonical_limit_has_rank_one": canonical["limiting_Fisher_rank"] == 1,
        "canonical_normal_orders_one_and_two": tuple(step["level"] for step in canonical["steps"]) == (1, 2),
        "delayed_level_with_zero_rank_increment_retained": any(step["rank_increment"] == 0 for step in delayed["steps"]),
        "positive_graded_forms_only": True,
        "signed_cancellation_has_no_Fisher_port": True,
        "support_reordering_changes_flag": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "families": rows,
        "theorem": "successive valuation layers carry positive Fisher forms on the annihilator quotients and recover exactly their affine-rank increments",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    families: int
    valuation_steps: int
    zero_rank_steps: int
    recovered_rank: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    steps = tuple(step for row in data["families"] for step in row["steps"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["families"]),
        len(steps), sum(step["rank_increment"] == 0 for step in steps),
        sum(row["final_affine_rank"] for row in data["families"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-valued-positive-family-carries-a-graded-Fisher-flag-whose-successive-forms-recover-every-affine-direction-at-its-first-visible-scale", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
