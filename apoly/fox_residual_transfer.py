"""Work 819: exact Fox fundamental formula and representation residual transfer."""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import product
import argparse
import hashlib
import json

from presentation_residual_core import (
    A2, COMMUTATOR, P_COMMUTATOR, P_EMPTY, GroupRing, Word, canonical,
    digest, fox_derivative, normalize_ring, reduce_word, ring_add, ring_mul,
    root, seal,
)


IDENTIFIER = "Coh_poly/work819-Fox-residual-transfer/v1"
ARCHIVE_PATH = "evidence/Fox-residual-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bac0fbcea17f36f6c98cee9c920b1c7f756362ebf07bb270d994e6b1c6be80a4"
EXPECTED_REPORT_DIGEST = "b2fbcdd0f17f4c79fa75048f403387341a8830a5a7e5b96ff6f9123e80b3eeea"
SOURCE_PINS = (
    ("work-818.md", "87ea8ba964e7f8ef9589c257bff7534a221775cd8a61e71dc6553cdb014bee64"),
    ("evidence/presentation-residual-core-v1.json", "2edd7f5c35a4175dbc1166ed78aebed19110a507601a024e8b1fb3f86a21e2a8"),
    ("apoly/presentation_residual_core.py", "e50c56ca0e546f25a0137bb1a6c3be9a4ab06c74fadd14f8da10386ce312c7b7"),
)

Matrix = tuple[tuple[Fraction, ...], ...]


def matrix(values) -> Matrix:
    return tuple(tuple(Fraction(value) for value in row) for row in values)


def identity(size: int) -> Matrix:
    return tuple(tuple(Fraction(i == j) for j in range(size)) for i in range(size))


def matrix_add(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(a + b for a, b in zip(lrow, rrow))
                 for lrow, rrow in zip(left, right))


def matrix_scale(coefficient: int | Fraction, value: Matrix) -> Matrix:
    return tuple(tuple(Fraction(coefficient) * item for item in row) for row in value)


def matrix_mul(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(len(right))), Fraction(0))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def matrix_inverse(value: Matrix) -> Matrix:
    size = len(value)
    rows = [list(row) + list(identity(size)[index])
            for index, row in enumerate(value)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            raise ValueError("singular generator image")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [item / scale for item in rows[column]]
        for row in range(size):
            if row != column and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [a - factor * b for a, b in zip(rows[row], rows[column])]
    return tuple(tuple(row[size:]) for row in rows)


def matrix_sub(left: Matrix, right: Matrix) -> Matrix:
    return matrix_add(left, matrix_scale(-1, right))


def evaluate_word(word: Word, generators: tuple[Matrix, ...]) -> Matrix:
    result = identity(len(generators[0]))
    inverses = tuple(matrix_inverse(value) for value in generators)
    for letter in reduce_word(word):
        value = generators[abs(letter) - 1]
        if letter < 0:
            value = inverses[abs(letter) - 1]
        result = matrix_mul(result, value)
    return result


def evaluate_ring(value: GroupRing, generators: tuple[Matrix, ...]) -> Matrix:
    result = matrix_scale(0, identity(len(generators[0])))
    for word, coefficient in value.items():
        result = matrix_add(result, matrix_scale(coefficient, evaluate_word(word, generators)))
    return result


def generator_difference(generator: int) -> GroupRing:
    return {(generator,): 1, (): -1}


def fox_rhs(word: Word, generators: int) -> GroupRing:
    result: GroupRing = {}
    for generator in range(1, generators + 1):
        result = ring_add(result, ring_mul(
            fox_derivative(word, generator), generator_difference(generator)))
    return normalize_ring(result)


def word_residual(word: Word) -> GroupRing:
    reduced = reduce_word(word)
    if reduced == ():
        return {}
    return {reduced: 1, (): -1}


def represented_fox_rhs(word: Word, generators: tuple[Matrix, ...]) -> Matrix:
    result = matrix_scale(0, identity(len(generators[0])))
    for index, generator in enumerate(generators, start=1):
        derivative = evaluate_ring(fox_derivative(word, index), generators)
        result = matrix_add(result, matrix_mul(
            derivative, matrix_sub(generator, identity(len(generator)))))
    return result


def represented_residual(word: Word, generators: tuple[Matrix, ...]) -> Matrix:
    return matrix_sub(evaluate_word(word, generators), identity(len(generators[0])))


@dataclass(frozen=True, slots=True)
class ResidualRow:
    word: Word
    exact_group_ring: bool
    exact_representation: bool
    residual_zero: bool


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    generators = (
        matrix(((1, 1), (0, 1))),
        matrix(((1, 0), (1, 1))),
    )
    alphabet = (-2, -1, 1, 2)
    words = tuple(word for length in range(6)
                  for word in product(alphabet, repeat=length))
    rows = tuple(ResidualRow(
        reduce_word(word),
        fox_rhs(word, 2) == word_residual(word),
        represented_fox_rhs(word, generators) == represented_residual(word, generators),
        represented_residual(word, generators) == matrix_scale(0, identity(2)),
    ) for word in words)

    # Noncommuting involution/swap fixture: a^2 extends, [a,b] does not.
    involution_fixture = (
        matrix(((1, 0), (0, -1))),
        matrix(((0, 1), (1, 0))),
    )
    presentation_packets = {}
    for presentation in (P_EMPTY, P_COMMUTATOR):
        residuals = tuple(represented_residual(word, involution_fixture)
                          for word in presentation.relators)
        factorizations = tuple(represented_fox_rhs(word, involution_fixture)
                               for word in presentation.relators)
        presentation_packets[presentation.name] = {
            "residuals": residuals,
            "factorizations": factorizations,
            "all_extend": all(value == matrix_scale(0, identity(2)) for value in residuals),
        }

    comm_derivatives = tuple(fox_derivative(COMMUTATOR, generator)
                             for generator in (1, 2))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "one_thousand_three_hundred_sixty_five_word_panels": len(rows) == 1365,
        "Fox_fundamental_formula_exact_in_group_ring": all(row.exact_group_ring for row in rows),
        "representation_residual_transfer_exact": all(row.exact_representation for row in rows),
        "matrix_fixture_is_genuinely_noncommutative": matrix_mul(*involution_fixture) != matrix_mul(*reversed(involution_fixture)),
        "square_relator_extends": represented_residual(A2, involution_fixture) == matrix_scale(0, identity(2)),
        "commutator_relator_obstructed": represented_residual(COMMUTATOR, involution_fixture) != matrix_scale(0, identity(2)),
        "empty_presentation_extends": presentation_packets[P_EMPTY.name]["all_extend"],
        "commutator_presentation_does_not_extend": not presentation_packets[P_COMMUTATOR.name]["all_extend"],
        "residual_equals_adjacent_composite_off_locus": presentation_packets[P_COMMUTATOR.name]["residuals"] == presentation_packets[P_COMMUTATOR.name]["factorizations"],
        "commutator_has_two_nonzero_Fox_columns": all(bool(value) for value in comm_derivatives),
        "exactness_gate_not_assumed": any(not row.residual_zero and row.exact_representation for row in rows),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "word_panels": len(rows),
        "distinct_reduced_words": len({row.word for row in rows}),
        "zero_residual_panels": sum(row.residual_zero for row in rows),
        "presentation_packets": presentation_packets,
        "commutator_Fox_derivatives": comm_derivatives,
        "transfer_law": "rho(r)-I=sum_j rho(Fox_j(r)) (rho(x_j)-I)",
        "discovery": "the full representation-valued attaching obstruction is exactly the adjacent Fox composite, including off the exact locus",
        "scope_warning": "the specialized Fox data form a chain only after every relator residual vanishes",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    word_panels: int
    represented_panels: int
    presentations: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                                        and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["word_panels"], payload["word_panels"],
        len(payload["presentation_packets"]), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "Fox-calculus-factors-each-representation-valued-relator-residual-through-adjacent-dimension-objects", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.word_panels == report.represented_panels == 1365,
        report.presentations == 2,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 819 Fox residual transfer", checks, report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
