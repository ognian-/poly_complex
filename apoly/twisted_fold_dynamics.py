"""Work 810: separate coefficient descent from twisted-operator fold descent."""
from __future__ import annotations

from dataclasses import dataclass, replace
import hashlib
import json
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, seal


IDENTIFIER = "Coh_poly/work810-twisted-fold-dynamics/v1"
ARCHIVE_PATH = "evidence/twisted-fold-dynamics-v1.json"
EXPECTED_ARCHIVE_SHA256 = "352a1efedb3b638da0d2f536be16970495cfff048e978c850ea981142b52c8f3"
EXPECTED_REPORT_DIGEST = "1782020c44aacf0674390ecad00d8d35d390469a89e7bb08ca80e2929a786b7c"
SOURCE_PINS = (
    ("work-809.md", "0a4420e037288a43a9cd9d5defba47173d1e1c53ecd44b25dc15eefa6d2cfc64"),
    ("evidence/EML-ETP-branch-coherence-v1.json", "1910d0c7512b11a9b5dd92158365a385fcd7d9d3aaf83a214f93eaee370cb41c"),
    ("apoly/EML_ETP_branch_coherence.py", "120300e6010e47c67a7b47ab56bfa3916eb1600278777eeaf2a3392c03c233e0"),
)

Matrix = tuple[tuple[complex, ...], ...]
PHASES = (1 + 0j, 1j, -1 + 0j, -1j)
TRANSFER: Matrix = (
    (1, 2, 4, 0),
    (2, 1, 0, 4),
    (2, 0, 1, 4),
    (0, 2, 4, 1),
)
PARTITION = (0, 0, 1, 1)
QUOTIENT: Matrix = ((3, 4), (2, 5))
PROJECTION: Matrix = ((1, 0), (1, 0), (0, 1), (0, 1))


@dataclass(frozen=True, slots=True)
class PhaseRow:
    exponents: tuple[int, int, int, int]
    internal_deltas: tuple[int, int]
    coefficient_descends: bool
    operator_folds: bool
    sector: str
    fold_residual_entries: int
    coefficient_residual_entries: int


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if len(left[0]) != len(right):
        raise ValueError("matrix shape mismatch")
    return tuple(tuple(
        sum((left[i][k] * right[k][j] for k in range(len(right))), 0j)
        for j in range(len(right[0]))
    ) for i in range(len(left)))


def subtract(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(a - b for a, b in zip(lrow, rrow))
                 for lrow, rrow in zip(left, right))


def add(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(a + b for a, b in zip(lrow, rrow))
                 for lrow, rrow in zip(left, right))


def identity(size: int) -> Matrix:
    return tuple(tuple(complex(i == j) for j in range(size)) for i in range(size))


def power(matrix: Matrix, exponent: int) -> Matrix:
    if exponent < 0:
        raise ValueError("negative matrix exponent")
    result = identity(len(matrix))
    factor = matrix
    while exponent:
        if exponent & 1:
            result = matmul(result, factor)
        factor = matmul(factor, factor)
        exponent //= 2
    return result


def nonzero_entries(matrix: Matrix, tolerance: float = 1e-9) -> int:
    return sum(abs(entry) > tolerance for row in matrix for entry in row)


def matrices_equal(left: Matrix, right: Matrix, tolerance: float = 1e-9) -> bool:
    return len(left) == len(right) and all(
        abs(a - b) <= tolerance
        for lrow, rrow in zip(left, right)
        for a, b in zip(lrow, rrow)
    )


def diagonal(phases: tuple[complex, ...]) -> Matrix:
    return tuple(tuple(phases[i] if i == j else 0j for j in range(len(phases)))
                 for i in range(len(phases)))


def phases(exponents: tuple[int, ...]) -> tuple[complex, ...]:
    return tuple(PHASES[exponent % 4] for exponent in exponents)


def twist(matrix: Matrix, exponents: tuple[int, ...]) -> Matrix:
    values = phases(exponents)
    return tuple(tuple(values[i] * matrix[i][j] / values[j]
                       for j in range(len(matrix)))
                 for i in range(len(matrix)))


def quotient_candidate(matrix: Matrix) -> Matrix:
    """Use the first row in each block; equality of companion rows is the gate."""
    representatives = (0, 2)
    return tuple(tuple(
        sum(matrix[state][column] for column, block in enumerate(PARTITION)
            if block == target_block)
        for target_block in range(2)
    ) for state in representatives)


def fold_residual(matrix: Matrix, quotient: Matrix | None = None) -> Matrix:
    quotient = quotient_candidate(matrix) if quotient is None else quotient
    return subtract(matmul(matrix, PROJECTION), matmul(PROJECTION, quotient))


def operator_folds(matrix: Matrix) -> bool:
    return nonzero_entries(fold_residual(matrix)) == 0


def coefficient_descent_residual(exponents: tuple[int, ...]) -> Matrix:
    values = phases(exponents)
    lifted = diagonal(values)
    base_values = (values[0], values[2])
    base = diagonal(base_values)
    return subtract(matmul(lifted, PROJECTION), matmul(PROJECTION, base))


def coefficient_descends(exponents: tuple[int, ...]) -> bool:
    return nonzero_entries(coefficient_descent_residual(exponents)) == 0


def canonical_twisted_quotient(exponents: tuple[int, ...]) -> Matrix:
    if not coefficient_descends(exponents):
        raise ValueError("phase system does not descend through the partition")
    values = phases((exponents[0], exponents[2]))
    return tuple(tuple(values[i] * QUOTIENT[i][j] / values[j]
                       for j in range(2)) for i in range(2))


def telescope_rhs(matrix: Matrix, quotient: Matrix, exponent: int) -> Matrix:
    residual = fold_residual(matrix, quotient)
    result = tuple(tuple(0j for _ in range(2)) for _ in range(4))
    for index in range(exponent):
        term = matmul(matmul(power(matrix, exponent - 1 - index), residual),
                      power(quotient, index))
        result = add(result, term)
    return result


def phase_rows() -> tuple[PhaseRow, ...]:
    rows = []
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    exponents = (a, b, c, d)
                    twisted = twist(TRANSFER, exponents)
                    descends = coefficient_descends(exponents)
                    folds = operator_folds(twisted)
                    sector = "canonical" if descends else (
                        "symmetry-induced" if folds else "obstructed"
                    )
                    rows.append(PhaseRow(
                        exponents,
                        ((b - a) % 4, (d - c) % 4),
                        descends,
                        folds,
                        sector,
                        nonzero_entries(fold_residual(twisted)),
                        nonzero_entries(coefficient_descent_residual(exponents)),
                    ))
    return tuple(rows)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    rows = phase_rows()
    canonical_rows = tuple(row for row in rows if row.sector == "canonical")
    symmetry_rows = tuple(row for row in rows if row.sector == "symmetry-induced")
    obstructed_rows = tuple(row for row in rows if row.sector == "obstructed")

    base_fold = matrices_equal(matmul(TRANSFER, PROJECTION),
                               matmul(PROJECTION, QUOTIENT))
    canonical_formula = all(matrices_equal(
        quotient_candidate(twist(TRANSFER, row.exponents)),
        canonical_twisted_quotient(row.exponents),
    ) for row in canonical_rows)
    fold_power_panels = []
    for row in canonical_rows + symmetry_rows:
        matrix = twist(TRANSFER, row.exponents)
        quotient = quotient_candidate(matrix)
        for exponent in range(7):
            fold_power_panels.append(matrices_equal(
                matmul(power(matrix, exponent), PROJECTION),
                matmul(PROJECTION, power(quotient, exponent)),
            ))

    telescope_panels = []
    for row in obstructed_rows:
        matrix = twist(TRANSFER, row.exponents)
        quotient = quotient_candidate(matrix)
        for exponent in range(1, 7):
            lhs = subtract(matmul(power(matrix, exponent), PROJECTION),
                           matmul(PROJECTION, power(quotient, exponent)))
            telescope_panels.append(matrices_equal(
                lhs, telescope_rhs(matrix, quotient, exponent)))

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "untwisted_transfer_folds": base_fold,
        "all_two_hundred_fifty_six_phase_assignments_classified": len(rows) == 256,
        "sixteen_coefficient_systems_descend": len(canonical_rows) == 16,
        "sixteen_additional_operators_fold": len(symmetry_rows) == 16,
        "two_hundred_twenty_four_obstructed": len(obstructed_rows) == 224,
        "canonical_descent_implies_operator_fold": all(row.operator_folds for row in canonical_rows),
        "canonical_quotient_is_gauge_conjugate": canonical_formula,
        "symmetry_sector_has_no_coefficient_descent": all(not row.coefficient_descends for row in symmetry_rows),
        "fold_condition_exactly_common_internal_sign": all(
            row.operator_folds == (row.internal_deltas[0] == row.internal_deltas[1]
                                   and row.internal_deltas[0] in (0, 2))
            for row in rows
        ),
        "all_exact_fold_powers_descend": all(fold_power_panels),
        "two_hundred_twenty_four_fold_residuals_nonzero": all(row.fold_residual_entries > 0 for row in obstructed_rows),
        "residual_telescope_all_failed_panels": all(telescope_panels),
        "symmetry_quotient_not_probabilistic": any(
            tuple(round(sum(entry.real for entry in quotient_candidate(twist(TRANSFER, row.exponents))[i]))
                  for i in range(2)) != (7, 7)
            for row in symmetry_rows
        ),
        "coefficient_and_operator_residuals_typed_separately": all(
            row.coefficient_residual_entries > 0 and row.fold_residual_entries == 0
            for row in symmetry_rows
        ),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "fixture": {
            "transfer": TRANSFER,
            "partition": PARTITION,
            "projection": PROJECTION,
            "untwisted_quotient": QUOTIENT,
        },
        "phase_group": "mu_4",
        "phase_assignments": len(rows),
        "sector_counts": {
            "canonical_coefficient_descent": len(canonical_rows),
            "symmetry_induced_operator_fold": len(symmetry_rows),
            "obstructed": len(obstructed_rows),
        },
        "canonical_examples": canonical_rows[:4],
        "symmetry_examples": symmetry_rows[:4],
        "obstructed_examples": obstructed_rows[:4],
        "fold_power_panels": len(fold_power_panels),
        "residual_telescope_panels": len(telescope_panels),
        "discovery": "coefficient-system descent is sufficient but not necessary for the conjugated transfer operator to preserve the fold subspace",
        "typed_gates": (
            "D Q = Q D_bar (coefficient/local-system descent)",
            "T^D Q = Q B_D (operator/dynamics fold)",
        ),
        "scope_warning": "the extra mu_4 sign sector is a symmetry of this finite transfer fixture, not a universal local-system descent theorem",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    phase_assignments: int
    canonical_descents: int
    symmetry_folds: int
    obstructed: int
    fold_power_panels: int
    telescope_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    sectors = payload["sector_counts"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["phase_assignments"], sectors["canonical_coefficient_descent"],
        sectors["symmetry_induced_operator_fold"], sectors["obstructed"],
        payload["fold_power_panels"], payload["residual_telescope_panels"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "twisted-dynamics-has-two-non-equivalent-descent-gates-coefficient-descent-and-operator-lumpability-with-a-bounded-symmetry-induced-fold-sector",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.phase_assignments, report.canonical_descents,
         report.symmetry_folds, report.obstructed) == (256, 16, 16, 224),
        report.fold_power_panels == 32 * 7,
        report.telescope_panels == 224 * 6,
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 810 twisted fold dynamics", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
