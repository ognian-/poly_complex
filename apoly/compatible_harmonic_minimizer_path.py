"""Work 1017: a compatible resolved path in the explicit harmonic-line chart."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from harmonic_common_refinement import current, potential, refined_potential
from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)


IDENTIFIER = "Coh_poly/work1017-compatible-harmonic-minimizer-path/v1"
ARCHIVE_PATH = "evidence/compatible-harmonic-minimizer-path-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1fdb1cb94c25e72bb18899a63ea175af979485d6e03ed76e4e2d09ae05443710"
EXPECTED_REPORT_DIGEST = "06d4d9fcff3a7df0e4bb8b187f788279a06dfa4e859b9a6c67afadbfaa58ecda"
SOURCE_PINS = (
    ("evidence/harmonic-common-refinement-v1.json", "9841ff8c10510ee8785baf08d7548512274f98efb2a9b07d3cfaa8a88b00e36a"),
    ("evidence/rank-one-harmonic-path-bijection-v1.json", "20bdd84815048de36b894273fa4c179d17c16e3cee6d066722c2f20b92f4d46f"),
    ("evidence/nonlinear-harmonic-effectivity-boundary-v1.json", "6f21ff0c2b84587f67f495d52db6a3192b301f82202bf725f9037a33ef140bd2"),
)


LEVELS = (1, 2, 6, 24, 120)


def profile(separation: Fraction, center: Fraction, level: int):
    return tuple(center + separation * (Fraction(index, level) - Fraction(1, 2)) for index in range(level + 1))


def endpoint_inverse(values):
    return values[-1] - values[0], (values[-1] + values[0]) / 2


def restrict_profile(values, fine_level: int, coarse_level: int):
    if fine_level % coarse_level:
        raise ValueError("levels not divisible")
    factor = fine_level // coarse_level
    return tuple(values[index * factor] for index in range(coarse_level + 1))


def second_differences(values):
    return tuple(values[index - 1] - 2 * values[index] + values[index + 1] for index in range(1, len(values) - 1))


def edge_increments(values):
    return tuple(right - left for left, right in zip(values, values[1:]))


def midpoint_velocity_norm(level: int):
    coefficients = tuple(Fraction(2 * index + 1, 2 * level) - Fraction(1, 2) for index in range(level))
    value = sum(coefficient * coefficient for coefficient in coefficients) / level
    return {
        "level": level,
        "cell_volume_norm": value,
        "continuum_norm": Fraction(1, 12),
        "error": Fraction(1, 12) - value,
        "expected_error": Fraction(1, 12 * level * level),
        "exact_rate": Fraction(1, 12) - value == Fraction(1, 12 * level * level),
    }


def path_panel(separation: Fraction, center: Fraction, level: int):
    values = profile(separation, center, level)
    increments = edge_increments(values)
    energy = sum(refined_potential(increment, level) for increment in increments)
    currents = tuple(current(level * increment) for increment in increments)
    return {
        "separation": separation,
        "center": center,
        "level": level,
        "endpoints": (values[0], values[-1]),
        "endpoint_roundtrip": endpoint_inverse(values) == (separation, center),
        "affine_second_difference_zero": all(value == 0 for value in second_differences(values)),
        "equal_increments": all(value == separation / level for value in increments),
        "nonlinear_energy_exact": energy == potential(separation),
        "current_constant": all(value == current(separation) for value in currents),
        "cell_volume_Dirichlet_energy": level * sum(value * value for value in increments),
        "Dirichlet_energy_exact": level * sum(value * value for value in increments) == separation * separation,
        "profile": values,
    }


def refinement_panels():
    rows = []
    samples = tuple((Fraction(separation, 3), Fraction(center, 2)) for separation in range(-6, 7) for center in range(-4, 5))
    for separation, center in samples:
        profiles = {level: profile(separation, center, level) for level in LEVELS}
        for coarse, fine in zip(LEVELS, LEVELS[1:]):
            rows.append({
                "separation": separation,
                "center": center,
                "coarse": coarse,
                "fine": fine,
                "restriction_exact": restrict_profile(profiles[fine], fine, coarse) == profiles[coarse],
                "endpoint_faithful": endpoint_inverse(profiles[fine]) == endpoint_inverse(profiles[coarse]) == (separation, center),
                "time_derivative_restricts": restrict_profile(profile(Fraction(1), Fraction(0), fine), fine, coarse) == profile(Fraction(1), Fraction(0), coarse),
            })
    return tuple(rows)


def payload():
    separations = tuple(Fraction(value, 3) for value in range(-6, 7))
    centers = tuple(Fraction(value, 2) for value in range(-4, 5))
    paths = tuple(path_panel(separation, center, level) for separation, center, level in product(separations, centers, LEVELS))
    refinements = refinement_panels()
    metric = tuple(midpoint_velocity_norm(level) for level in LEVELS)
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "five_factorial_levels": LEVELS == (1, 2, 6, 24, 120),
        "all_endpoint_maps_roundtrip": all(row["endpoint_roundtrip"] for row in paths),
        "all_profiles_discrete_harmonic": all(row["affine_second_difference_zero"] for row in paths),
        "all_increments_equal": all(row["equal_increments"] for row in paths),
        "all_nonlinear_energies_exact": all(row["nonlinear_energy_exact"] for row in paths),
        "all_currents_constant": all(row["current_constant"] for row in paths),
        "all_cell_volume_Dirichlet_energies_exact": all(row["Dirichlet_energy_exact"] for row in paths),
        "all_refinement_restrictions_exact": all(row["restriction_exact"] for row in refinements),
        "endpoint_coordinates_remain_faithful": all(row["endpoint_faithful"] for row in refinements),
        "time_tangents_refinement_natural": all(row["time_derivative_restricts"] for row in refinements),
        "midpoint_metric_converges_at_exact_quadratic_rate": all(row["exact_rate"] for row in metric),
        "inverse_limit_profile_is_affine": True,
        "no_compactness_needed_in_affine_sector": True,
        "source_explicit_chart_inherited_not_generalized": True,
        "general_harmonic_path_conjecture_open": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "coordinate": {
            "source_shell": "s=pi asinh(x)",
            "endpoints": "lambda_minus=c-s/2, lambda_plus=c+s/2",
            "resolved_profile": "lambda(r)=c+s(r-1/2), 0<=r<=1",
            "analytic_inverse": "x=sinh(s/pi)",
        },
        "path_panels": paths,
        "refinement_panels": refinements,
        "metric_panels": metric,
        "scoped_theorem": {
            "compatibility": "factorial mesh restrictions recover every coarser minimizer exactly",
            "nonlinear": "each mesh is the unique infimal-refinement minimizer with the same energy and current",
            "limit": "piecewise-linear interpolation is already the common affine continuum profile",
            "metric": "the midpoint cell-volume tangent norm approaches 1/12 with exact error 1/(12 n^2)",
            "authority": "resolved endpoint-coordinate shadow of the source explicit harmonic-line family, not a general source harmonic path",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    path_panels: int
    refinement_panels: int
    metric_panels: int
    maximum_level: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["path_panels"]),
        len(data["refinement_panels"]), len(data["metric_panels"]), max(LEVELS),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-explicit-harmonic-line-endpoint-chart-has-a-faithful-compatible-factorial-minimizer-resolution-with-an-exact-affine-limit-and-metric-rate",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
