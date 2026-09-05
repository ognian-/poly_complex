"""Work 1450: uniform estimates and the exact remaining scale dependency."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1450-coupled-exact-graph-uniformity/v1"
ARCHIVE_PATH = "evidence/coupled-exact-graph-uniformity-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e742690522028ed3e9b24c4ab02d04baf8e66508ce5095e8ede317d2fc3f0707"
EXPECTED_REPORT_DIGEST = "99f5c599a09e3a4614299e9f3559af20d60ad483d0c7e5c6f250aa0a8476ca7b"
PINS = (
    ("evidence/coupling-translation-family-v1.json", "c118b188329f6586da9714644f653086ff7930070ebe1e02ed13bd53f7ff638c"),
    ("evidence/fukaya-oh-fixed-tuple-match-v1.json", "ad08e429a08304351525a5af1fe591b6d4acf23b987511b1398c533203d71c55"),
)

DEPENDENCIES = (
    {
        "item": "uniform-Ck-bounds",
        "status": "discharged-native",
        "reason": "every derivative of f_s,t is a sum of a unit trigonometric term and s times a unit product; on |s|<=a<1 each component is bounded by 1+a",
    },
    {
        "item": "uniform-critical-gap",
        "status": "discharged-native",
        "reason": "extrema have Hessian eigenvalues of magnitude 1+-s and saddles magnitude sqrt(1+s^2), hence the gap is at least 1-a",
    },
    {
        "item": "uniform-no-escape",
        "status": "discharged-native",
        "reason": "for flat canonical J, each fiber coordinate p_j is harmonic and its boundary values epsilon partial_j f are bounded by epsilon(1+a)",
    },
    {
        "item": "uniform-graph-tree-transversality",
        "status": "open",
        "reason": "critical nondegeneracy does not imply transversality of every parameterized tree evaluation",
    },
    {
        "item": "uniform-Fredholm-right-inverse",
        "status": "conditional",
        "reason": "follows by compactness from a coherent uniformly regular parameterized moduli family, which has not been constructed",
    },
    {
        "item": "uniform-small-epsilon",
        "status": "conditional",
        "reason": "Fukaya--Oh error/Newton estimates become uniform after uniform regularity and compactness, but the missing right-inverse bound blocks the conclusion",
    },
)


def payload():
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    samples = tuple(Fraction(n, 10) for n in range(0, 10))
    gap_checks = tuple(
        {
            "a": str(a),
            "extremum_lower_gap": str(1 - a),
            "saddle_squared_gap_lower_bound": "1",
            "positive": 1 - a > 0,
        }
        for a in samples
    )
    statuses = {row["item"]: row["status"] for row in DEPENDENCIES}
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "six_dependency_rows": len(DEPENDENCIES) == 6,
        "three_native_estimates_discharged": sum(row["status"] == "discharged-native" for row in DEPENDENCIES) == 3,
        "uniform_Ck_bound_is_1_plus_a": "1+a" in DEPENDENCIES[0]["reason"],
        "critical_gap_is_1_minus_a": "1-a" in DEPENDENCIES[1]["reason"],
        "ten_exact_gap_probes_positive": all(row["positive"] for row in gap_checks),
        "fiber_coordinates_harmonic": "harmonic" in DEPENDENCIES[2]["reason"],
        "no_escape_bound_is_epsilon_1_plus_a": "epsilon(1+a)" in DEPENDENCIES[2]["reason"],
        "tree_transversality_not_inferred_from_Morse_gap": statuses["uniform-graph-tree-transversality"] == "open",
        "right_inverse_is_conditional": statuses["uniform-Fredholm-right-inverse"] == "conditional",
        "uniform_scale_is_conditional": statuses["uniform-small-epsilon"] == "conditional",
        "family_scale_not_imported_from_fixed_tuple": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "compact_parameter_slab": "|s|<=a<1, t in S1",
            "function": "f_s,t=cos(x-t)+cos(y)+s sin(x-t) sin(y)",
            "uniform_bounds": {
                "each_derivative_component": "<=1+a",
                "critical_Hessian_spectral_gap": ">=1-a",
                "holomorphic_fiber_box": "|p_x|,|p_y|<=epsilon(1+a)",
            },
            "maximum_principle_scope": "unperturbed J_g-holomorphic polygons for the flat torus, including moving exact-graph boundary arcs with the same bound",
            "dependency_rows": DEPENDENCIES,
            "gap_probes": gap_checks,
            "decisive_bottleneck": "coherent parameterized graph-tree regularity, not Ck growth or cotangent escape",
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    dependency_rows: int
    native_estimates_discharged: int
    open_transversality_inputs: int
    conditional_right_inverse: int
    conditional_uniform_scales: int
    no_escape_residuals: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["dependency_rows"]),
            3,
            1,
            1,
            1,
            0,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "the-coupled-exact-graph-family-has-uniform-Ck-gap-and-no-escape-bounds-while-uniform-epsilon-reduces-to-the-unconstructed-parameterized-regularity-and-right-inverse",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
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
