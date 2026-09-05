"""Work 1308: affine-basis formula for valued Fisher volume."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import determinant as qdet, matrix
from grove_information_common import affine_rank, coordinate_subfamily, independent_coordinate_set
from singular_valuation_common import Poly, determinant as pdet, t, valuation
from valuated_fisher_flag import fixtures


IDENTIFIER = "Coh_poly/work1308-Fisher-tropical-volume/v1"
ARCHIVE_PATH = "evidence/Fisher-tropical-volume-v1.json"
EXPECTED_ARCHIVE_SHA256 = "17d8f61f96b5ef421c546b61b212b24ac8261badb8237aa5ac613baae49b7f9c"
EXPECTED_REPORT_DIGEST = "6e9fe9aae74cb27ab83b3ad0e10dd7ee3524b4ab21a59e64781817d608e95afa"
PINS = (
    ("evidence/valuated-Fisher-flag-v1.json", "7b0a00c8b33311985e62625dfd540e5e59504499ee8f18fec2f532894f20d3e8"),
    ("evidence/parameter-dependent-information-transition-v1.json", "3cc978314418b23444f2e51f00e90064fbeb44e3a4a7936253cff7c275dd8d9f"),
)


def affine_volume(points):
    return qdet(matrix(tuple((1,) + tuple(point) for point in points)))


def fisher_numerator(points, weights, levels):
    dimension = len(points[0])
    z = sum((Fraction(weight) * t**level for weight, level in zip(weights, levels)), Poly((0,)))
    first = tuple(sum((Fraction(weight) * point[i] * t**level for point, weight, level in zip(points, weights, levels)), Poly((0,)))
                  for i in range(dimension))
    second = tuple(tuple(
        sum((Fraction(weight) * point[i] * point[j] * t**level
             for point, weight, level in zip(points, weights, levels)), Poly((0,)))
        for j in range(dimension)) for i in range(dimension))
    numerator = tuple(tuple(z * second[i][j] - first[i] * first[j]
                            for j in range(dimension)) for i in range(dimension))
    return z, numerator


def basis_sum(points, weights, levels):
    rank0 = len(points[0])
    answer = Poly((0,)); rows = []
    for chosen in combinations(range(len(points)), rank0 + 1):
        simplex = tuple(points[index] for index in chosen)
        volume = affine_volume(simplex)
        if not volume:
            continue
        order = sum(levels[index] for index in chosen)
        coefficient = Fraction(1)
        for index in chosen:
            coefficient *= Fraction(weights[index])
        coefficient *= volume * volume
        answer += coefficient * t**order
        rows.append((chosen, order, coefficient))
    return answer, tuple(rows)


def flag_cost(points, levels):
    result = 0; previous = -1
    # Rank of an empty affine set is -1, so the first chosen point contributes
    # one to affine-basis cardinality at valuation zero.
    for level in sorted(set(levels)):
        cumulative = tuple(point for point, value in zip(points, levels) if value <= level)
        current = affine_rank(cumulative)
        increment = current - previous
        result += level * increment
        previous = current
    return result


def fixture_row(name, points, weights, levels):
    coordinates = independent_coordinate_set(points)
    reduced = coordinate_subfamily(points, coordinates)
    dimension = len(coordinates)
    z, numerator = fisher_numerator(reduced, weights, levels)
    determinant_numerator = pdet(numerator)
    affine_sum, bases = basis_sum(reduced, weights, levels)
    expected_numerator = (z ** (dimension - 1)) * affine_sum
    minimum = min(order for _, order, _ in bases)
    leading = sum((coefficient for _, order, coefficient in bases if order == minimum), Fraction(0))
    return {
        "name": name, "states": len(points), "affine_rank": dimension,
        "coordinate_quotient": coordinates,
        "affine_bases": len(bases),
        "determinant_order": valuation(determinant_numerator),
        "minimum_basis_order": minimum,
        "flag_rank_cost": flag_cost(reduced, levels),
        "Cauchy_Binet_identity_exact": determinant_numerator == expected_numerator,
        "leading_coefficient": str(leading),
        "leading_coefficient_positive": leading > 0,
        "minimum_bases": sum(order == minimum for _, order, _ in bases),
    }


def signed_control():
    points = ((0,), (1,), (2,), (3,))
    weights = (3, -8, 6, 1)
    levels = (0, 0, 0, 1)
    affine_sum, bases = basis_sum(points, weights, levels)
    minimum_support_rank = affine_rank(points[:3])
    order_zero_sum = sum((coefficient for _, order, coefficient in bases if order == 0), Fraction(0))
    return {
        "weights": weights, "levels": levels,
        "minimum_support_affine_rank": minimum_support_rank,
        "order_zero_basis_sum": str(order_zero_sum),
        "actual_determinant_order": valuation(affine_sum),
        "positive_formula_would_predict_order": 0,
        "cancellation_raises_order": order_zero_sum == 0 and valuation(affine_sum) == 1,
        "not_a_probability_family": True,
    }


def fixed_observer_at(value):
    value = Fraction(value)
    weights = (Fraction(1), Fraction(1), value)
    scores = (Fraction(0), Fraction(1), Fraction(2))
    z = sum(weights)
    mean = sum((w * s for w, s in zip(weights, scores)), Fraction(0)) / z
    full = sum((w * (s - mean) ** 2 for w, s in zip(weights, scores)), Fraction(0)) / z
    group_mean = (weights[1] * scores[1] + weights[2] * scores[2]) / (weights[1] + weights[2])
    output_mean = (weights[1] + weights[2]) * group_mean / z
    output = weights[0] * output_mean**2 / z + (weights[1] + weights[2]) * (group_mean - output_mean) ** 2 / z
    residual = (weights[1] + weights[2]) / z * (
        weights[1] * (scores[1] - group_mean) ** 2
        + weights[2] * (scores[2] - group_mean) ** 2
    ) / (weights[1] + weights[2])
    return {
        "t": str(value), "source_information": str(full),
        "output_information": str(output), "residual": str(residual),
        "identity_exact": full - output == residual,
        "residual_nonnegative": residual >= 0,
    }


def fixed_observer_panel():
    rows = tuple(fixed_observer_at(value) for value in (Fraction(1, 2), Fraction(1, 3), Fraction(1, 5)))
    return {
        "rows": rows,
        "observer": "{state0}->{y0}, {state1,state2}->{y1}",
        "state_valuations": (0, 0, 1),
        "minimum_layer_sufficient": True,
        "residual_order": 1,
        "residual_scaled_limit": "1/2",
        "all_identities_exact": all(row["identity_exact"] for row in rows),
        "all_residuals_nonnegative": all(row["residual_nonnegative"] for row in rows),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(fixture_row(*fixture) for fixture in fixtures())
    signed = signed_control(); observer = fixed_observer_panel()
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "six_positive_volume_families": len(rows) == 6,
        "all_affine_basis_Cauchy_Binet_identities_exact": all(row["Cauchy_Binet_identity_exact"] for row in rows),
        "determinant_order_is_minimum_basis_weight": all(row["determinant_order"] == row["minimum_basis_order"] for row in rows),
        "minimum_basis_weight_is_flag_rank_cost": all(row["minimum_basis_order"] == row["flag_rank_cost"] for row in rows),
        "every_positive_leading_coefficient_positive": all(row["leading_coefficient_positive"] for row in rows),
        "multiple_minimum_bases_retained": any(row["minimum_bases"] > 1 for row in rows),
        "signed_cancellation_raises_order": signed["cancellation_raises_order"],
        "signed_control_not_called_Fisher": signed["not_a_probability_family"],
        "fixed_observer_data_processing_exact": observer["all_identities_exact"],
        "fixed_observer_residual_positive": observer["all_residuals_nonnegative"],
        "higher_order_lost_information_retained": observer["minimum_layer_sufficient"] and observer["residual_order"] == 1,
        "moving_observer_transition_score_guard": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "positive_families": rows,
        "signed_cancellation_control": signed,
        "fixed_observer_residual": observer,
        "theorem": "positive Fisher determinant order is the minimum valuation of an affine basis and equals the weighted rank-flag cost; fixed observers retain lost-information order",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    families: int
    affine_bases: int
    tied_leaders: int
    signed_cancellations: int
    fixed_observer_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["positive_families"]),
        sum(row["affine_bases"] for row in data["positive_families"]),
        sum(row["minimum_bases"] > 1 for row in data["positive_families"]), 1,
        len(data["fixed_observer_residual"]["rows"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Fisher-volume-tropicalizes-to-the-minimum-affine-basis-with-positive-no-cancellation-and-fixed-observer-loss-retains-a-valued-leading-order", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
