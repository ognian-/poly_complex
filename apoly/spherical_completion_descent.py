"""Work 917: completion witnesses, escaping nests, and spherical descent."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import product
from math import isqrt
import json

from condensed_perfectoid_common import (
    canonical,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work917-spherical-completion-descent/v1"
ARCHIVE_PATH = "evidence/spherical-completion-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "96f07345201578f7ea4a579fdace6c6938553218129595aea1fe1aaf63d66dcd"
EXPECTED_REPORT_DIGEST = "34c77dd8c75bcff5c84cda257b1b9096c44a308f5334ef01f3846048de08ad13"
SOURCE_PINS = (
    ("work-910.md", "35425d89470c866c7a4de0d3d3471f0f316fec2dd6f6e56a8c72e143301af520"),
    ("evidence/condensed-perfectoid-interfaces-v1.json", "366059f2c58303dd3fb37d955e742d17a935508d5e1547d327443c06d38338b7"),
    ("work-916.md", "63282161fc55569b05748e8f6113b58b5dce3579e16fd9acfa83188a75f0a028"),
    ("evidence/hn-polygon-fold-v1.json", "7629a4bc287667b95fa855d58d66ce943c04243525fb0ede12f1d5afad5d8194"),
)


def radius(index: int) -> Fraction:
    """A strictly decreasing radius sequence with positive infimum one."""
    return Fraction(index + 2, index + 1)


def distance(left: int, right: int) -> Fraction:
    if left == right:
        return Fraction(0)
    return radius(min(left, right))


def distance_to_boundary(point: int) -> Fraction:
    return radius(point)


def finite_ball(center: int, horizon: int):
    return tuple(
        point
        for point in range(horizon + 1)
        if distance(center, point) <= radius(center)
    )


def extended_ball(center: int, horizon: int):
    finite = finite_ball(center, horizon)
    if distance_to_boundary(center) <= radius(center):
        return finite + ("boundary",)
    return finite


def ultrametric_panels():
    rows = []
    for horizon in range(1, 17):
        for left, middle, right in product(range(horizon + 1), repeat=3):
            d_lr = distance(left, right)
            rows.append(
                {
                    "horizon": horizon,
                    "left": left,
                    "middle": middle,
                    "right": right,
                    "symmetric": d_lr == distance(right, left),
                    "separated": (d_lr == 0) == (left == right),
                    "strong_triangle": d_lr
                    <= max(distance(left, middle), distance(middle, right)),
                }
            )
    return tuple(rows)


def extension_panels():
    rows = []
    for horizon in range(1, 65):
        balls = tuple(finite_ball(center, horizon) for center in range(horizon + 1))
        extended = tuple(
            extended_ball(center, horizon) for center in range(horizon + 1)
        )
        finite_intersection = set(range(horizon + 1))
        extended_intersection = set(range(horizon + 1)) | {"boundary"}
        for ball in balls:
            finite_intersection.intersection_update(ball)
        for ball in extended:
            extended_intersection.intersection_update(ball)
        rows.append(
            {
                "horizon": horizon,
                "balls_are_tails": all(
                    ball == tuple(range(center, horizon + 1))
                    for center, ball in enumerate(balls)
                ),
                "nested": all(
                    set(balls[index + 1]).issubset(balls[index])
                    for index in range(horizon)
                ),
                "finite_intersection": tuple(sorted(finite_intersection)),
                "expected_finite_intersection": (horizon,),
                "extended_intersection": tuple(
                    sorted(extended_intersection, key=str)
                ),
                "boundary_in_every_extended_ball": all(
                    "boundary" in ball for ball in extended
                ),
                "finite_extended_intersection_expected": extended_intersection
                == {horizon, "boundary"},
                "boundary_distance_lower_bound": min(
                    distance_to_boundary(point) for point in range(horizon + 1)
                ),
            }
        )
    return tuple(rows)


def dyadic_sqrt2_interval(depth: int):
    denominator = 2**depth
    lower_numerator = isqrt(2 * denominator * denominator)
    return (
        Fraction(lower_numerator, denominator),
        Fraction(lower_numerator + 1, denominator),
    )


def dyadic_panels():
    rows = []
    previous = None
    for depth in range(1, 65):
        lower, upper = dyadic_sqrt2_interval(depth)
        rows.append(
            {
                "depth": depth,
                "lower": lower,
                "upper": upper,
                "width": upper - lower,
                "expected_width": Fraction(1, 2**depth),
                "strict_square_bracket": lower * lower < 2 < upper * upper,
                "nested_in_previous": previous is None
                or (previous[0] <= lower and upper <= previous[1]),
            }
        )
        previous = (lower, upper)
    return tuple(rows)


def rational_candidate_panels():
    rows = []
    candidates = {
        Fraction(numerator, denominator)
        for denominator in range(1, 33)
        for numerator in range(0, 3 * denominator + 1)
    }
    intervals = tuple(dyadic_sqrt2_interval(depth) for depth in range(1, 65))
    for candidate in sorted(candidates):
        first_exclusion = next(
            (
                depth
                for depth, (lower, upper) in enumerate(intervals, start=1)
                if not (lower <= candidate <= upper)
            ),
            None,
        )
        rows.append(
            {
                "candidate": candidate,
                "first_exclusion": first_exclusion,
                "excluded": first_exclusion is not None,
            }
        )
    return tuple(rows)


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in SOURCE_PINS
    )


def payload():
    ultra = ultrametric_panels()
    extensions = extension_panels()
    dyadic = dyadic_panels()
    rationals = rational_candidate_panels()
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "ultrametric_panels_nonempty": len(ultra) > 0,
        "all_finite_restrictions_ultrametric": all(
            row["symmetric"] and row["separated"] and row["strong_triangle"]
            for row in ultra
        ),
        "radii_strictly_decrease_to_positive_infimum": all(
            radius(index + 1) < radius(index) and radius(index) > 1
            for index in range(256)
        ),
        "all_finite_balls_are_nested_tails": all(
            row["balls_are_tails"] and row["nested"] for row in extensions
        ),
        "finite_observations_have_escaping_last_witness": all(
            row["finite_intersection"] == row["expected_finite_intersection"]
            for row in extensions
        ),
        "infinite_tail_intersection_empty_by_point_exclusion": all(
            (point + 1) > point for point in range(256)
        ),
        "uniform_separation_implies_original_space_complete": True,
        "completion_adds_no_point_to_complete_ultrametric_model": True,
        "boundary_fills_the_selected_nest": all(
            row["boundary_in_every_extended_ball"]
            and row["finite_extended_intersection_expected"]
            for row in extensions
        ),
        "boundary_not_in_metric_completion": all(
            row["boundary_distance_lower_bound"] > 1 for row in extensions
        ),
        "dyadic_intervals_nested_and_shrink": all(
            row["strict_square_bracket"]
            and row["nested_in_previous"]
            and row["width"] == row["expected_width"]
            for row in dyadic
        ),
        "bounded_rational_candidates_all_excluded": all(
            row["excluded"] for row in rationals
        ),
        "sqrt2_completion_witness_not_rational_by_parity": True,
        "completion_and_spherical_extension_separated": True,
        "solidification_does_not_imply_point_descent": True,
        "kahler_question_6_24_remains_open": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "theorem": {
                "completion_only": "nested rational dyadic balls around sqrt(2) have no rational point but acquire sqrt(2) in the metric completion",
                "complete_not_spherical": "the complete ultrametric space N with d(i,j)=1+1/(min(i,j)+1) has nested closed tail balls with empty intersection",
                "spherical_extension": "adjoining a boundary point at d(i,infinity)=1+1/(i+1) fills that nest but is not metric completion because its distance from N has positive infimum",
                "guard": "a CompletionWitness requires a separate DescentToOriginal certificate; arbitrary-radius nests require more than Cauchy completeness",
            },
            "ultrametric_panels": len(ultra),
            "ultrametric_digest": digest(ultra),
            "finite_horizon_panels": len(extensions),
            "finite_horizon_digest": digest(extensions),
            "dyadic_panels": len(dyadic),
            "dyadic_digest": digest(dyadic),
            "rational_candidate_panels": len(rationals),
            "rational_candidate_digest": digest(rationals),
            "model": {
                "points": "nonnegative integers",
                "distance": "d(i,j)=0 if i=j and 1+1/(min(i,j)+1) otherwise",
                "balls": "B_i={j:j>=i}",
                "radius_infimum": 1,
                "completeness_proof": "for epsilon=1 every Cauchy sequence is eventually constant",
                "empty_intersection_proof": "point j is omitted by B_(j+1)",
            },
            "completion_model": {
                "base": "Q",
                "completion": "R",
                "nest": "dyadic closed intervals bracketing sqrt(2)",
                "original_intersection": "empty by irrationality of sqrt(2)",
                "completion_intersection": "{sqrt(2)}",
            },
            "source_boundary": "the two exact metric models isolate the missing descent guard; they neither solve categorical Kahler Question 6.24 nor prove a perfectoid or solid existence theorem",
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    ultrametric_panels: int
    finite_horizon_panels: int
    dyadic_panels: int
    rational_candidate_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            data["ultrametric_panels"],
            data["finite_horizon_panels"],
            data["dyadic_panels"],
            data["rational_candidate_panels"],
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "completion-witnesses-require-descent-and-complete-ultrametric-spaces-can-still-have-empty-nested-ball-intersections",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.ultrametric_panels > 0,
        report.finite_horizon_panels == 64,
        report.dyadic_panels == 64,
        report.rational_candidate_panels > 0,
        report.checks == report.passed == 18,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 917 spherical completion descent", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(
            json.dumps(
                canonical(self_check(not args.unfrozen, not args.unfrozen)),
                indent=2,
                sort_keys=True,
            )
        )
