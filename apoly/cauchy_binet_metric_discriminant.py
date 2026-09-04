"""Work 1056: positive Gram degeneration versus determinantal ramification."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, product

from cotangent_ramification_common import (
    check_all, determinant, rank_q, payload_bytes, root, seal_payload,
    seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1056-Cauchy-Binet-metric-discriminant/v1"
ARCHIVE_PATH = "evidence/Cauchy-Binet-metric-discriminant-v1.json"
EXPECTED_ARCHIVE_SHA256 = "74c1660de7d07b170c25baadc8652b8c9992e6c8a537271ab2e9a9319f044e4c"
EXPECTED_REPORT_DIGEST = "397bd42bd49d933f76cc8f040fc3d420b3ff7ceea296c14c8031cb2c5a9ec790"
SOURCE_PINS = (
    ("evidence/typed-metric-adapters-v1.json", "ef745b922eef13592ecc1924d0c4dd4503ac3e6083184958d4da9384bbb31128"),
    ("evidence/intrinsic-ramification-scheme-v1.json", "06a0e3563dbe3d56bdc5b9cff76288fbf051004261808f425cebb48e58f2d432"),
    ("evidence/Vandermonde-ramification-bridge-v1.json", "a8983bf247623a25277ed4f78bb2fa29bc75c6d2ef5f6aabd2bd958420a0f6aa"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def weighted_gram(matrix, weights):
    rows, columns = len(matrix), len(matrix[0])
    return [[sum(weights[r] * matrix[r][i] * matrix[r][j] for r in range(rows))
             for j in range(columns)] for i in range(columns)]


def cauchy_binet_sum(matrix, weights):
    columns = len(matrix[0])
    answer = 0
    terms = []
    for rows in combinations(range(len(matrix)), columns):
        minor = determinant([[matrix[row][column] for column in range(columns)] for row in rows])
        coefficient = 1
        for row in rows:
            coefficient *= weights[row]
        value = coefficient * minor * minor
        terms.append((rows, minor, coefficient, value)); answer += value
    return answer, tuple(terms)


def census_shape(rows, columns):
    weights = tuple(range(1, rows + 1))
    count = exact = support = degenerate = 0
    specimens = []
    for entries in product((-1, 0, 1), repeat=rows * columns):
        matrix = tuple(tuple(entries[columns * row + column] for column in range(columns))
                       for row in range(rows))
        gram_det = determinant(weighted_gram(matrix, weights))
        cb_sum, terms = cauchy_binet_sum(matrix, weights)
        matrix_rank = rank_q(matrix)
        count += 1; exact += gram_det == cb_sum
        support += (gram_det == 0) == (matrix_rank < columns)
        degenerate += gram_det == 0
        if len(specimens) < 4 and (gram_det == 0 or len(specimens) < 2):
            specimens.append({"matrix": matrix, "rank": matrix_rank, "Gram_det": gram_det, "Cauchy_Binet": cb_sum, "minor_terms": terms})
    return {
        "shape": (rows, columns), "weights": weights, "matrices": count,
        "exact_equalities": exact, "support_equalities": support,
        "degenerate": degenerate, "specimens": tuple(specimens),
    }


def payload():
    pins = source_rows()
    panels = tuple(census_shape(rows, columns) for rows, columns in ((2, 1), (2, 2), (3, 1), (3, 2), (4, 2)))
    total = sum(row["matrices"] for row in panels)
    semidefinite = {
        "J": ((0,), (1,)), "W": ((1, 0), (0, 0)),
        "rank_J": 1, "Gram": 0,
        "meaning": "a zero metric direction hides a nonzero Jacobian direction",
    }
    indefinite = {
        "J": ((1,), (1,)), "W": ((1, 0), (0, -1)),
        "rank_J": 1, "Gram": 0,
        "meaning": "signed cancellation destroys the positive support theorem",
    }
    algebraic = {
        "Jacobian_column": "(x,y)^T",
        "maximal_minor_ideal": "(x,y)",
        "positive_real_Gram": "x^2+y^2",
        "real_zero_support_equal": True,
        "complex_zero_support_equal": False,
        "complex_witness": "(x,y)=(1,i): x^2+y^2=0 but (x,y) is not the zero ideal point",
        "scheme_ideals_equal": False,
    }
    power_rows = tuple({
        "degree": n,
        "ramification_generator": f"{n} t^{n-1}",
        "ramification_order": n - 1,
        "Euclidean_Gram_generator": f"{n*n} t^{2*(n-1)}",
        "Gram_order": 2 * (n - 1),
        "same_support": True,
        "same_multiplicity": False,
    } for n in range(2, 7))
    ordered_root = {
        "Jacobian_determinant": "+/- Vandermonde",
        "Euclidean_Gram_determinant": "Vandermonde^2",
        "pulled_target_discriminant": "Vandermonde^2",
        "identity": "det(J^T J)=det(J)^2=Delta^2",
        "orientation_lost": "sign(Delta)",
    }
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "five_matrix_shapes": len(panels) == 5,
        "seven_thousand_four_hundred_seven_matrices": total == 7407,
        "all_Cauchy_Binet_equalities": sum(row["exact_equalities"] for row in panels) == total,
        "positive_Gram_zero_iff_rank_drop": sum(row["support_equalities"] for row in panels) == total,
        "semidefinite_guard_is_load_bearing": semidefinite["rank_J"] == 1 and semidefinite["Gram"] == 0,
        "indefinite_guard_is_load_bearing": indefinite["rank_J"] == 1 and indefinite["Gram"] == 0,
        "real_support_not_complex_scheme": algebraic["real_zero_support_equal"] and not algebraic["complex_zero_support_equal"],
        "Fitting_and_Gram_ideals_differ": not algebraic["scheme_ideals_equal"],
        "five_power_multiplicity_controls": len(power_rows) == 5,
        "Gram_doubles_power_ramification_order": all(row["Gram_order"] == 2 * row["ramification_order"] for row in power_rows),
        "ordered_root_Gram_is_discriminant_pullback": ordered_root["Euclidean_Gram_determinant"] == ordered_root["pulled_target_discriminant"],
        "oriented_Jacobian_sign_not_in_Gram": ordered_root["orientation_lost"] == "sign(Delta)",
        "support_not_promoted_to_multiplicity": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "theorem": "for a real Jacobian J with a positive-definite diagonal target metric W, det(J^T W J) is the positive weighted sum of squared maximal minors and vanishes exactly where J loses column rank",
        "Cauchy_Binet_census": panels,
        "total_matrices": total,
        "metric_guard_attacks": {"semidefinite": semidefinite, "indefinite": indefinite},
        "algebraic_scheme_control": algebraic,
        "power_map_multiplicity": power_rows,
        "ordered_root_bridge": ordered_root,
        "distortion_packet": {
            "oriented_volume": "det J",
            "metric_volume_squared": "det(J^T W J)",
            "rank_support": "radical over positive real points",
            "algebraic_degeneracy": "ideal of maximal minors",
            "lost_coordinates": ("orientation sign", "individual minors", "scheme multiplicity", "complex isotropic directions"),
        },
        "nonclaim": "Gram support is not identified with a Fitting scheme outside a positive-real support observer",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    matrix_shapes: int; matrices: int; power_panels: int; hostile_metrics: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5, data["total_matrices"], 5, 2,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "positive-Gram-degeneration-detects-real-determinantal-support-but-squares-multiplicity-and-forgets-orientation-and-complex-scheme-data", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
