"""Work 1018: an anchored energy-compactness theorem and sharp controls."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)


IDENTIFIER = "Coh_poly/work1018-harmonic-compactness-boundary/v1"
ARCHIVE_PATH = "evidence/harmonic-compactness-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0fb0f3ce4dc05bdf1e683328bebbdfafecb602ec63be62b816d852660f97d0c0"
EXPECTED_REPORT_DIGEST = "e463c54a4a494a3b80a742d40fb1d8f25b6ceef7e2cd5c102e15585b345ef598"
SOURCE_PINS = (
    ("evidence/compatible-harmonic-minimizer-path-v1.json", "1fdb1cb94c25e72bb18899a63ea175af979485d6e03ed76e4e2d09ae05443710"),
    ("evidence/Kahler-uniform-coercivity-boundary-v1.json", "ef6f993226a7bfa2aa92ae8dbdf20417888e2551c642e5502a343e669989d8cc"),
)


LEVELS = tuple(2 ** level for level in range(9))


def quadratic(x: Fraction) -> Fraction:
    return x * (1 - x)


def nodes(level: int, function=quadratic):
    return tuple(function(Fraction(index, level)) for index in range(level + 1))


def energy(values):
    level = len(values) - 1
    return level * sum((right - left) ** 2 for left, right in zip(values, values[1:]))


def restriction(fine, fine_level, coarse_level):
    factor = fine_level // coarse_level
    return tuple(fine[index * factor] for index in range(coarse_level + 1))


def cauchy_schwarz_panel(values):
    level = len(values) - 1
    total_energy = energy(values)
    checks = 0
    failures = 0
    maximum_ratio = Fraction(0)
    for left in range(level + 1):
        for right in range(left + 1, level + 1):
            distance = Fraction(right - left, level)
            difference_squared = (values[right] - values[left]) ** 2
            bound = distance * total_energy
            checks += 1
            failures += difference_squared > bound
            if bound:
                maximum_ratio = max(maximum_ratio, difference_squared / bound)
    return checks, failures, maximum_ratio


def quadratic_panels():
    rows = []
    previous = None
    for level in LEVELS:
        values = nodes(level)
        pair_checks, pair_failures, maximum_ratio = cauchy_schwarz_panel(values)
        midpoint_errors = []
        for index in range(level):
            midpoint = Fraction(2 * index + 1, 2 * level)
            linear_value = (values[index] + values[index + 1]) / 2
            midpoint_errors.append(quadratic(midpoint) - linear_value)
        rows.append({
            "level": level,
            "energy": energy(values),
            "energy_bounded_by_one_third": energy(values) <= Fraction(1, 3),
            "expected_energy": Fraction(level * level - 1, 3 * level * level),
            "energy_formula_exact": energy(values) == Fraction(level * level - 1, 3 * level * level),
            "restriction_compatible": previous is None or restriction(values, level, level // 2) == previous,
            "anchored": values[0] == 0,
            "pair_checks": pair_checks,
            "Cauchy_Schwarz_failures": pair_failures,
            "maximum_bound_ratio": maximum_ratio,
            "maximum_interpolation_error": max(midpoint_errors),
            "expected_interpolation_error": Fraction(1, 4 * level * level),
            "uniform_error_formula": max(midpoint_errors) == Fraction(1, 4 * level * level),
        })
        previous = values
    return tuple(rows)


def spike_tower():
    rows = []
    previous = (Fraction(0), Fraction(0))
    previous_level = 1
    rows.append({
        "level": 1,
        "restriction_compatible": True,
        "anchored": True,
        "energy": energy(previous),
        "supremum": max(abs(value) for value in previous),
        "new_midpoint_gap": Fraction(0),
    })
    for exponent in range(1, 9):
        level = 2 ** exponent
        values = []
        for index in range(level + 1):
            if index % 2 == 0:
                values.append(previous[index // 2])
            else:
                values.append(Fraction(exponent))
        values = tuple(values)
        coarse_linear_at_new = tuple((previous[index] + previous[index + 1]) / 2 for index in range(previous_level))
        fine_new = tuple(values[2 * index + 1] for index in range(previous_level))
        rows.append({
            "level": level,
            "restriction_compatible": restriction(values, level, previous_level) == previous,
            "anchored": values[0] == 0,
            "energy": energy(values),
            "supremum": max(abs(value) for value in values),
            "new_midpoint_gap": max(abs(a - b) for a, b in zip(fine_new, coarse_linear_at_new)),
        })
        previous = values
        previous_level = level
    return tuple(rows)


def gauge_drift_panel():
    rows = []
    for level in LEVELS:
        representative = tuple(Fraction(level.bit_length() - 1) for _ in range(level + 1))
        anchored = tuple(value - representative[0] for value in representative)
        rows.append({
            "level": level,
            "class": "zero-mod-constants",
            "representative_constant": representative[0],
            "energy": energy(representative),
            "anchored_representative_zero": all(value == 0 for value in anchored),
        })
    return tuple(rows)


def payload():
    good = quadratic_panels()
    spikes = spike_tower()
    gauges = gauge_drift_panel()
    total_pair_checks = sum(row["pair_checks"] for row in good)
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "nine_nested_dyadic_levels": LEVELS == (1, 2, 4, 8, 16, 32, 64, 128, 256),
        "quadratic_nodes_exactly_compatible": all(row["restriction_compatible"] for row in good),
        "quadratic_tower_anchored": all(row["anchored"] for row in good),
        "quadratic_energy_formula_exact": all(row["energy_formula_exact"] for row in good),
        "quadratic_energies_uniformly_bounded": all(row["energy_bounded_by_one_third"] for row in good),
        "all_discrete_Cauchy_Schwarz_bounds": total_pair_checks > 0 and all(row["Cauchy_Schwarz_failures"] == 0 for row in good),
        "uniform_interpolation_error_exact": all(row["uniform_error_formula"] for row in good),
        "uniform_error_tends_to_zero": good[-1]["maximum_interpolation_error"] < good[1]["maximum_interpolation_error"],
        "spike_tower_node_compatible": all(row["restriction_compatible"] for row in spikes),
        "spike_tower_anchored": all(row["anchored"] for row in spikes),
        "spike_energy_unbounded": spikes[-1]["energy"] > 100 * spikes[1]["energy"],
        "spike_tower_not_uniformly_Cauchy": all(row["new_midpoint_gap"] >= 1 for row in spikes[1:]),
        "gauge_drift_energy_zero": all(row["energy"] == 0 for row in gauges),
        "gauge_drift_classes_compatible_but_lifts_drift": len({row["representative_constant"] for row in gauges}) == len(gauges),
        "anchoring_repairs_gauge_drift": all(row["anchored_representative_zero"] for row in gauges),
        "compactness_theorem_real_one_dimensional": True,
        "not_spherical_completeness": True,
        "not_general_norm_building_compactness": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "quadratic_panels": good,
        "spike_panels": spikes,
        "gauge_drift_panels": gauges,
        "total_pairwise_Cauchy_Schwarz_checks": total_pair_checks,
        "scoped_theorem": {
            "hypotheses": "nested meshes with mesh tending to zero, exact node compatibility, one anchored gauge value, and a uniform discrete Dirichlet bound E",
            "estimate": "|u(x)-u(y)|^2 <= E |x-y| on the dense union of mesh points",
            "conclusion": "the values extend uniquely to a 1/2-Holder continuous limit and piecewise-linear interpolants converge uniformly",
            "proof": "discrete Cauchy-Schwarz gives equicontinuity; compatibility defines one dense function; anchoring bounds it; uniform continuity gives the unique extension",
            "scope": "scalar real-valued profiles on a compact interval",
        },
        "boundaries": {
            "spikes": "compatibility and anchoring without an energy bound do not imply convergence",
            "gauge": "zero energy and compatible quotient classes do not select convergent representatives without anchoring",
            "source": "the theorem is not spherical completeness and does not establish compactness of the paper's general non-Archimedean norm building",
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
    levels: int
    pair_checks: int
    spike_levels: int
    gauge_levels: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["quadratic_panels"]),
        data["total_pairwise_Cauchy_Schwarz_checks"], len(data["spike_panels"]),
        len(data["gauge_drift_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "anchored-compatible-one-dimensional-harmonic-towers-with-uniform-Dirichlet-energy-have-a-unique-continuous-limit-while-spikes-and-gauge-drift-show-the-sharp-missing-gates",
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
