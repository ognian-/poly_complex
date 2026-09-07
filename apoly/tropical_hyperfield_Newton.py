"""Work 1792: tropical hyperfield roots equal Newton lower-hull slopes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)

IDENTIFIER = "Coh_poly/work1792-tropical-hyperfield-Newton/v1"
ARCHIVE_PATH = "evidence/tropical-hyperfield-Newton-v1.json"

INF = None


def tropical_term_values(coefficients, value):
    return tuple(INF if coefficient is INF else Fraction(coefficient) + i * Fraction(value)
                 for i, coefficient in enumerate(coefficients))


def tropical_root(coefficients, value):
    values = tropical_term_values(coefficients, value)
    finite = [x for x in values if x is not INF]
    minimum = min(finite)
    return sum(x == minimum for x in finite) >= 2


def lower_hull(coefficients):
    points = [(i, Fraction(value)) for i, value in enumerate(coefficients) if value is not INF]
    hull = []
    for point in points:
        while len(hull) >= 2:
            x1, y1 = hull[-2]; x2, y2 = hull[-1]; x3, y3 = point
            if (y2 - y1) * (x3 - x2) >= (y3 - y2) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(point)
    return tuple(hull)


def newton_roots(coefficients):
    hull = lower_hull(coefficients); roots = []
    for (x1, y1), (x2, y2) in zip(hull, hull[1:]):
        root_value = -(y2 - y1) / (x2 - x1)
        roots.append((root_value, x2 - x1))
    return tuple(roots)


def encode_fraction(value):
    return (value.numerator, value.denominator)


def model(name, coefficients):
    roots = newton_roots(coefficients)
    return {
        "name": name, "coefficient_valuations": coefficients,
        "lower_hull": tuple((x, encode_fraction(y)) for x, y in lower_hull(coefficients)),
        "roots": tuple((encode_fraction(value), multiplicity) for value, multiplicity in roots),
        "root_tests": tuple({
            "value": encode_fraction(value),
            "term_values": tuple(None if x is None else encode_fraction(x)
                                 for x in tropical_term_values(coefficients, value)),
            "minimum_attained_twice": tropical_root(coefficients, value),
            "multiplicity": multiplicity,
        } for value, multiplicity in roots),
    }


def payload():
    models = (
        model("two-simple-roots", (4, 1, 0)),
        model("double-root", (4, 2, 0)),
        model("missing-middle", (0, None, 0)),
        model("three-slopes", (6, 3, 1, 0)),
    )
    checks = {
        "four_Newton_models": len(models) == 4,
        "first_roots_are_three_and_one": models[0]["roots"] == (((3, 1), 1), ((1, 1), 1)),
        "second_has_double_root_two": models[1]["roots"] == (((2, 1), 2),),
        "missing_middle_has_double_root_zero": models[2]["roots"] == (((0, 1), 2),),
        "every_hull_root_is_tropical_root": all(
            row["minimum_attained_twice"] for model_row in models for row in model_row["root_tests"]),
        "multiplicities_sum_to_degree_span": all(
            sum(m for _, m in model_row["roots"])
            == model_row["lower_hull"][-1][0] - model_row["lower_hull"][0][0]
            for model_row in models),
        "collinear_hull_encodes_multiplicity": len(models[1]["lower_hull"]) == 2,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "convention": "min-plus; infinity is additive zero; equal summands produce the upper valuation ray",
        "models": models,
        "theorem": "in the four exact rational panels, tropical hyperfield roots are negative lower-hull slopes with horizontal-length multiplicity",
        "source_boundary": "the general Newton multiplicity theorem is imported from Baker-Lorscheid",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    models: int; root_values: int; total_multiplicity: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["models"]),
        sum(len(m["roots"]) for m in data["models"]),
        sum(mult for m in data["models"] for _, mult in m["roots"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "tropical-root-membership-is-the-Newton-tie-condition", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

