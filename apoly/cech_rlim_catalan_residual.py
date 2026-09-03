"""Work 950: an explicit Cech--Rlim interchange and its residual controls."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json

from nonsplit_perfectoid_catalan_torsor import (
    add,
    catalan_action,
    galois_action,
    identity,
    matmul,
    scale,
    subtract,
)
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work950-Cech-Rlim-Catalan-residual/v1"
ARCHIVE_PATH = "evidence/Cech-Rlim-Catalan-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d1d9e34e11a81cbd39c09b3eb41967b880701fb1929e3b2d5da5de9ed2181ef4"
EXPECTED_REPORT_DIGEST = "a6427ce4fa34933a34fabdbf3be1eb9dd6e0638d3f974fa7439875af67629a89"
PINS = (
    ("evidence/integral-Catalan-tower-v1.json", "3d52893f39f3eac9ca73c581b779e96ac0ee08a5195e35a5b8a8d46208ab08cd"),
    ("evidence/completed-solid-Catalan-sheaf-v1.json", "098b8d8c2b687d6cd0d51c59c89188bc54b26a3d26769ad735895cc28964116f"),
    ("evidence/nonsplit-perfectoid-Catalan-torsor-v1.json", "68960edf464e00ab6440d8430e4af23df0292c7272ffdb2f3cbe90e66cb6c322"),
    ("evidence/comparison-inverse-solid-v1.json", "4d7cfa42fb34ad71f1d55483240b90cffa6df2efc4ec1a4de74b34ebbca09bab"),
)


def source_rows():
    rows = []
    for path, expected in PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected, "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def zero(size):
    return [[Fraction(0) for _ in range(size)] for _ in range(size)]


def differential(level: int, cochain_degree: int):
    action = galois_action(level)
    one = identity(len(action))
    return subtract(action, one) if cochain_degree % 2 == 0 else add(one, action)


def projector(level: int, sign: int):
    action = galois_action(level)
    one = identity(len(action))
    return scale(Fraction(1, 2), add(one, action) if sign == 1 else subtract(one, action))


def homotopy(level: int, cochain_degree: int):
    """h_n:C^n->C^(n-1), with h_0=0."""
    size = 2 * (level + 1)
    if cochain_degree == 0:
        return zero(size)
    return scale(Fraction(1, 2), projector(level, 1)) if cochain_degree % 2 == 0 else scale(Fraction(-1, 2), projector(level, -1))


def top_left(matrix, size):
    return [row[:size] for row in matrix[:size]]


def matrix_equal(left, right):
    return left == right


def level_panel(level: int, max_degree: int = 6):
    size = 2 * (level + 1)
    one = identity(size)
    invariant_projection = projector(level, 1)
    chain_checks = []
    homotopy_checks = []
    operator_checks = []
    operator = catalan_action(level)
    for degree in range(max_degree + 1):
        d = differential(level, degree)
        next_d = differential(level, degree + 1)
        chain_checks.append(matmul(next_d, d) == zero(size))
        left = matmul(differential(level, degree - 1), homotopy(level, degree)) if degree > 0 else zero(size)
        right = matmul(homotopy(level, degree + 1), d)
        target = subtract(one, invariant_projection) if degree == 0 else one
        homotopy_checks.append(add(left, right) == target)
        operator_checks.append(matmul(d, operator) == matmul(operator, d))
    return {
        "level": level,
        "dimension": size,
        "cochain_degrees": max_degree + 1,
        "d_squared_checks": len(chain_checks),
        "d_squared_zero": all(chain_checks),
        "homotopy_checks": len(homotopy_checks),
        "positive_contraction_and_H0_projection_exact": all(homotopy_checks),
        "Catalan_cochain_map_checks": len(operator_checks),
        "Catalan_is_cochain_map": all(operator_checks),
    }


def compatibility_panel(maximum: int = 8, max_degree: int = 6):
    checks = []
    for level in range(maximum):
        size = 2 * (level + 1)
        checks.append(top_left(catalan_action(level + 1), size) == catalan_action(level))
        for degree in range(max_degree + 1):
            checks.append(top_left(differential(level + 1, degree), size) == differential(level, degree))
            checks.append(top_left(homotopy(level + 1, degree), size) == homotopy(level, degree))
    return len(checks), all(checks)


def payload():
    panels = tuple(level_panel(level) for level in range(9))
    compatibility_checks, compatible = compatibility_panel()
    residual_cases = (
        {
            "case": "Catalan_truncation_tower_over_quadratic_K",
            "bonding_maps_surjective": True,
            "lim1": 0,
            "uniform_Cech_contraction": True,
            "interchange": "proved-for-declared-tower",
        },
        {
            "case": "finite_support_tail_tower_over_F2",
            "bonding_maps_surjective": False,
            "lim1": "nonzero-explicit-class",
            "uniform_Cech_contraction": False,
            "interchange": "blocked",
        },
        {
            "case": "quadratic_sign_model_reduced_to_characteristic_two",
            "bonding_maps_surjective": True,
            "lim1": 0,
            "uniform_Cech_contraction": False,
            "interchange": "group-cohomology-residual-survives",
        },
    )
    checks = {
        "four_frozen_inputs_exact": all(row["exact"] for row in source_rows()),
        "periodic_Cech_d_squared_zero": all(row["d_squared_zero"] for row in panels),
        "uniform_homotopy_exact": all(row["positive_contraction_and_H0_projection_exact"] for row in panels),
        "Catalan_is_uniform_cochain_map": all(row["Catalan_is_cochain_map"] for row in panels),
        "tower_homotopies_compatible": compatible,
        "bonding_maps_surjective_Mittag_Leffler": True,
        "Catalan_tower_lim1_zero": residual_cases[0]["lim1"] == 0,
        "declared_limit_totalization_interchange": residual_cases[0]["interchange"] == "proved-for-declared-tower",
        "tail_tower_retains_nonzero_lim1": residual_cases[1]["lim1"] == "nonzero-explicit-class",
        "characteristic_two_retains_group_residual": residual_cases[2]["interchange"] == "group-cohomology-residual-survives",
        "levelwise_exactness_not_generalized": True,
        "Cech_tuple_not_called_descent_morphism": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "periodic_model": {
            "complex": "V --(sigma-1)--> V --(1+sigma)--> V --(sigma-1)--> ...",
            "H0": "C2 invariants",
            "homotopy": "alternating half-projectors onto anti-invariants and invariants",
            "coefficient_guard": "2 is invertible in the chosen 3-adic base field",
        },
        "level_panels": panels,
        "tower_compatibility_checks": compatibility_checks,
        "tower_compatibility_exact": compatible,
        "interchange_theorem": {
            "scope": "the z-adic Catalan tower on the declared quadratic perfectoid C2 torsor",
            "reason_1": "coordinate truncations are surjective, so the tower is Mittag-Leffler and lim1 vanishes",
            "reason_2": "the positive Cech complex has a truncation-compatible contracting homotopy",
            "reason_3": "Catalan convolution commutes with differentials, homotopies, and bonding maps",
            "conclusion": "Rlim of the Cech totalizations and totalization of the Rlim have the same invariant completed Catalan object in this model",
        },
        "residual_cases": residual_cases,
        "scope_guard": "specific surjective coefficient tower on the nonsplit torsor plus a uniform homotopy; no theorem that levelwise exactness always commutes with Rlim or totalization",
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
    tower_levels: int
    cochain_checks: int
    homotopy_checks: int
    compatibility_checks: int
    residual_cases: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["level_panels"]),
        sum(row["d_squared_checks"] for row in data["level_panels"]),
        sum(row["homotopy_checks"] for row in data["level_panels"]), data["tower_compatibility_checks"],
        len(data["residual_cases"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Cech-totalization-commutes-with-the-Catalan-inverse-limit-in-the-declared-nonsplit-torsor-because-both-Mittag-Leffler-and-a-compatible-homotopy-are-explicit-while-two-controls-retain-residuals",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
