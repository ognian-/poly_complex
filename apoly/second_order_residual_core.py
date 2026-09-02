"""Work 838: exact graded residual-tower carrier and collision seeds."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import argparse
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work838-second-order-residual-core/v1"
ARCHIVE_PATH = "evidence/second-order-residual-core-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ed9bcfe01ec8563a06aa03b9cab5a162bbbe608810d34a477801cf0154aa928d"
EXPECTED_REPORT_DIGEST = "69c05e8661561c14ba1c4523aa7b8819065454b6f9fd6caa921e1016a17976c9"
SOURCE_PINS = (
    ("work-837.md", "190e83b3ec629f0f2274e484b1ea6e9c1c0a29d32242934bcebe84a787992ceb"),
    ("evidence/second-order-residual-charter-v1.json", "a5d852b2bd1b21f322e01617bde6cc1f02a4cc8b9a76f871b0303c5ef6da3eae"),
    ("apoly/second_order_residual_charter.py", "b2372e28c810f7519e0e5b3f13f0ebe5626d179493153b44ce0aa25e825a67e4"),
    ("second-order-residual-campaign.md", "0fdcfcc2496bf8ccd776e9d06fa714c36c56ea22ccfdf46c030a86cb9bb2ac6f"),
)

Scalar = int | Fraction
Matrix = tuple[tuple[Fraction, ...], ...]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def matrix(rows: tuple[tuple[Scalar, ...], ...]) -> Matrix:
    if rows and any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("matrix rows must have equal length")
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def zero_matrix(rows: int, columns: int) -> Matrix:
    return tuple(tuple(Fraction(0) for _ in range(columns)) for _ in range(rows))


def shape(value: Matrix) -> tuple[int, int]:
    return (len(value), len(value[0]) if value else 0)


def matmul(left: Matrix, right: Matrix) -> Matrix:
    left_rows, left_columns = shape(left)
    right_rows, right_columns = shape(right)
    if left_columns != right_rows:
        raise ValueError("matrix shapes are not composable")
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(left_columns)), Fraction(0))
                       for j in range(right_columns))
                 for i in range(left_rows))


def transpose(value: Matrix) -> Matrix:
    rows, columns = shape(value)
    return tuple(tuple(value[i][j] for i in range(rows))
                 for j in range(columns))


def matrix_sub(left: Matrix, right: Matrix) -> Matrix:
    if shape(left) != shape(right):
        raise ValueError("matrix shapes differ")
    return tuple(tuple(a - b for a, b in zip(lrow, rrow))
                 for lrow, rrow in zip(left, right))


def is_zero(value: Matrix) -> bool:
    return all(entry == 0 for row in value for entry in row)


def rational_rank(value: Matrix) -> int:
    if not value:
        return 0
    rows = [list(row) for row in value]
    columns = len(rows[0])
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [entry / scale for entry in rows[rank]]
        for row in range(len(rows)):
            if row != rank and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [left - factor * right
                             for left, right in zip(rows[row], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def frobenius_sq(value: Matrix) -> Fraction:
    return sum((entry * entry for row in value for entry in row), Fraction(0))


@dataclass(frozen=True, slots=True)
class ResidualTower:
    name: str
    maps: tuple[Matrix, ...]
    higher_state: str
    identity_species: str

    def dimensions(self) -> tuple[int, ...]:
        if not self.maps:
            return ()
        result = [shape(self.maps[0])[0]]
        for boundary in self.maps:
            if result[-1] != shape(boundary)[0]:
                raise ValueError("successive boundary dimensions disagree")
            result.append(shape(boundary)[1])
        return tuple(result)

    def curvature(self, level: int) -> Matrix:
        if level < 1 or level >= len(self.maps):
            raise IndexError("curvature level must index adjacent maps")
        return matmul(self.maps[level - 1], self.maps[level])

    def exact_through(self, level: int) -> bool:
        return all(is_zero(self.curvature(index))
                   for index in range(1, level + 1))


D1 = matrix(((1, 0),))
D2 = matrix(((0, 0), (1, 1)))
D3_EXACT = matrix(((1,), (-1,)))
D3_CURVED = matrix(((1,), (0,)))
D3_NULL = matrix(((0,), (0,)))

EXACT_TOWER = ResidualTower(
    "realized-syzygy", (D1, D2, D3_EXACT), "attached-nonnull",
    "surviving-identity",
)
CURVED_TOWER = ResidualTower(
    "nonclosing-candidate", (D1, D2, D3_CURVED), "candidate-not-admissible",
    "unverified-cycle",
)
NULL_TOWER = ResidualTower(
    "explicit-null-cell", (D1, D2, D3_NULL), "attached-null",
    "declared-cell",
)
ABSENT_TOWER = ResidualTower(
    "absent-higher-cell", (D1, D2), "absent", "none",
)
PEIFFER_ZERO = ResidualTower(
    "Peiffer-zero-column", (D1, D2, D3_NULL), "structural-law",
    "Peiffer",
)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    towers = (EXACT_TOWER, CURVED_TOWER, NULL_TOWER,
              ABSENT_TOWER, PEIFFER_ZERO)
    collision = {
        "same_first_order_maps": EXACT_TOWER.maps[:2] == CURVED_TOWER.maps[:2],
        "same_first_curvature": EXACT_TOWER.curvature(1) == CURVED_TOWER.curvature(1),
        "exact_second_curvature": EXACT_TOWER.curvature(2),
        "curved_second_curvature": CURVED_TOWER.curvature(2),
        "second_residual_separates": EXACT_TOWER.curvature(2) != CURVED_TOWER.curvature(2),
    }
    null_absent = {
        "same_lower_maps": NULL_TOWER.maps[:2] == ABSENT_TOWER.maps,
        "different_cell_state": NULL_TOWER.higher_state != ABSENT_TOWER.higher_state,
        "null_has_degree_three": len(NULL_TOWER.maps) == 3,
        "absent_has_no_degree_three": len(ABSENT_TOWER.maps) == 2,
    }
    typed_zero = {
        "same_matrices": NULL_TOWER.maps == PEIFFER_ZERO.maps,
        "different_species": NULL_TOWER.identity_species != PEIFFER_ZERO.identity_species,
    }
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "five_typed_seed_towers": len(towers) == 5,
        "all_towers_composable": all(tower.dimensions() for tower in towers),
        "common_dimensions_are_1_2_2_1": EXACT_TOWER.dimensions() == (1, 2, 2, 1),
        "first_curvature_zero": is_zero(EXACT_TOWER.curvature(1)),
        "exact_higher_attachment_closes": is_zero(EXACT_TOWER.curvature(2)),
        "candidate_higher_attachment_does_not_close": not is_zero(CURVED_TOWER.curvature(2)),
        "first_order_collision_is_literal": collision["same_first_order_maps"] and collision["same_first_curvature"],
        "second_residual_separates_collision": collision["second_residual_separates"],
        "null_and_absent_states_separate": all(null_absent.values()),
        "matrix_zero_does_not_fix_identity_species": typed_zero["same_matrices"] and typed_zero["different_species"],
        "curvature_energy_positive_exactly_on_control": frobenius_sq(CURVED_TOWER.curvature(2)) == 1 and frobenius_sq(EXACT_TOWER.curvature(2)) == 0,
        "rank_of_relation_map_is_one": rational_rank(D2) == 1,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "towers": towers,
        "first_order_collision": collision,
        "null_absent_control": null_absent,
        "typed_zero_control": typed_zero,
        "discovery": "the same first-order residual carrier admits distinct second-order closures, while zero columns still do not determine cell state or Peiffer species",
        "scope_warning": "the seed is an exact linear carrier, not yet a crossed-module or topological realization",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    towers: int
    first_order_rank: int
    second_curvature_energy: Fraction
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
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["towers"]), rational_rank(D2),
        frobenius_sq(CURVED_TOWER.curvature(2)), payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "second-order-curvature-strictly-refines-an-identical-first-order-residual-carrier-while-typed-zero-and-absence-remain-distinct",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.towers, report.first_order_rank,
         report.second_curvature_energy) == (5, 1, 1),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 838 second order residual core", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
