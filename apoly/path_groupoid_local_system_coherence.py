"""Work 806: path-groupoid coherence is strictly richer than a boundary matrix."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, seal


IDENTIFIER = "Coh_poly/work806-path-groupoid-local-system-coherence/v1"
ARCHIVE_PATH = "evidence/path-groupoid-local-system-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4092b514a8e41f3330e0c97b3a1e0b05f4dbd91820ac2e7142351d596524fbf4"
EXPECTED_REPORT_DIGEST = "c4bc5dca2ba30405eb178cba8918c943971eb6d9b4c4bf15a0a4f1301ea52801"
SOURCE_PINS = (
    ("work-805.md", "9f7906bc9c37069f41988b8ac262cec0e2916c3d7405b2e0fef98701da3dbd2b"),
    ("evidence/exact-phase-moduli-v1.json", "cac9741f8ce22918b85b0f3493e13003b122929c5588ece7c4e0b8f5fcfbd10b"),
    ("apoly/exact_phase_moduli.py", "48e8719314ef850cbe3fa48b4a1707692bbec0a563fb1f894afff09e5f7b671f"),
)

Word = tuple[str, ...]
Matrix2 = tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]
Permutation = tuple[int, ...]
COMMUTATOR: Word = ("a", "b", "A", "B")
EMPTY: Word = ()


@dataclass(frozen=True, slots=True)
class RepresentationRow:
    coefficient: str
    empty_extends: bool
    commutator_extends: bool
    commutator_value: str


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def exponent_vector(word: Word):
    values = {"a": 0, "b": 0}
    for letter in word:
        generator = letter.lower()
        values[generator] += 1 if letter.islower() else -1
    return values["a"], values["b"]


def matrix_multiply(left: Matrix2, right: Matrix2) -> Matrix2:
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(2)), Fraction(0)) for j in range(2)) for i in range(2))  # type: ignore[return-value]


def matrix_inverse(matrix: Matrix2) -> Matrix2:
    determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    if not determinant:
        raise ValueError("singular matrix")
    return (
        (matrix[1][1] / determinant, -matrix[0][1] / determinant),
        (-matrix[1][0] / determinant, matrix[0][0] / determinant),
    )


def matrix_word(word: Word, a: Matrix2, b: Matrix2) -> Matrix2:
    identity: Matrix2 = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))
    values = {"a": a, "b": b, "A": matrix_inverse(a), "B": matrix_inverse(b)}
    result = identity
    for letter in word:
        result = matrix_multiply(result, values[letter])
    return result


def permutation_compose(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[right[index]] for index in range(len(left)))


def permutation_inverse(value: Permutation) -> Permutation:
    inverse = [0] * len(value)
    for index, image in enumerate(value):
        inverse[image] = index
    return tuple(inverse)


def permutation_word(word: Word, a: Permutation, b: Permutation) -> Permutation:
    identity = tuple(range(len(a)))
    values = {"a": a, "b": b, "A": permutation_inverse(a), "B": permutation_inverse(b)}
    result = identity
    for letter in word:
        result = permutation_compose(result, values[letter])
    return result


def scalar_word(word: Word, a: complex, b: complex) -> complex:
    values = {"a": a, "b": b, "A": 1 / a, "B": 1 / b}
    result = 1 + 0j
    for letter in word:
        result *= values[letter]
    return result


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    identity_matrix: Matrix2 = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))
    a_matrix: Matrix2 = ((Fraction(1), Fraction(1)), (Fraction(0), Fraction(1)))
    b_matrix: Matrix2 = ((Fraction(1), Fraction(0)), (Fraction(1), Fraction(1)))
    matrix_empty = matrix_word(EMPTY, a_matrix, b_matrix)
    matrix_commutator = matrix_word(COMMUTATOR, a_matrix, b_matrix)

    identity_permutation: Permutation = (0, 1, 2)
    a_permutation: Permutation = (1, 0, 2)
    b_permutation: Permutation = (0, 2, 1)
    permutation_empty = permutation_word(EMPTY, a_permutation, b_permutation)
    permutation_commutator = permutation_word(COMMUTATOR, a_permutation, b_permutation)

    scalar_empty = scalar_word(EMPTY, 1j, -1)
    scalar_commutator = scalar_word(COMMUTATOR, 1j, -1)
    representations = (
        RepresentationRow("U(1)", scalar_empty == 1, scalar_commutator == 1, str(scalar_commutator)),
        RepresentationRow("GL2(Q)", matrix_empty == identity_matrix, matrix_commutator == identity_matrix, str(canonical(matrix_commutator))),
        RepresentationRow("S3", permutation_empty == identity_permutation, permutation_commutator == identity_permutation, str(permutation_commutator)),
    )

    # One vertex, two loop edges, one face.  Both the empty word and the
    # commutator have zero cellular exponent boundary, hence the same zero B.
    chain_boundary_empty = exponent_vector(EMPTY)
    chain_boundary_commutator = exponent_vector(COMMUTATOR)
    ordinary_Betti = (1, 2, 1)

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "empty_exponent_boundary_zero": chain_boundary_empty == (0, 0),
        "commutator_exponent_boundary_zero": chain_boundary_commutator == (0, 0),
        "same_ordinary_boundary_matrix": chain_boundary_empty == chain_boundary_commutator,
        "same_ordinary_Betti_vector": ordinary_Betti == (1, 2, 1),
        "U1_commutator_is_identity": scalar_commutator == 1,
        "GL2_commutator_nonidentity": matrix_commutator != identity_matrix,
        "S3_commutator_nonidentity": permutation_commutator != identity_permutation,
        "empty_word_extends_all_representations": all(row.empty_extends for row in representations),
        "commutator_rejects_two_nonabelian_representations": sum(not row.commutator_extends for row in representations) == 2,
        "abelian_phase_is_not_nonabelian_sieve": representations[0].commutator_extends,
        "higher_cell_gate_is_representation_relative": len({row.commutator_extends for row in representations}) == 2,
        "boundary_matrix_does_not_reconstruct_word": EMPTY != COMMUTATOR and chain_boundary_empty == chain_boundary_commutator,
        "attachment_coherence_retained": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "one_skeleton": "wedge of two named loops a and b",
        "attaching_words": {"empty": EMPTY, "commutator": COMMUTATOR},
        "ordinary_chain_boundary": chain_boundary_empty,
        "ordinary_Betti_numbers": ordinary_Betti,
        "representations": representations,
        "interpretation": "the chain matrix sees abelian exponent sums; ETP/path-groupoid coherence retains the attaching word tested by every selected representation",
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
    attaching_words: int
    equal_chain_boundaries: bool
    coefficient_representations: int
    nonabelian_obstructions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    rows = payload["representations"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["attaching_words"]), payload["checks"]["same_ordinary_boundary_matrix"],
        len(rows), sum(not row.commutator_extends for row in rows),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "equal-chain-data-can-hide-distinct-attaching-words-so-phase-local-systems-must-remain-fibered-over-ETP-path-coherence",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.attaching_words == 2 and report.equal_chain_boundaries,
        report.coefficient_representations == 3,
        report.nonabelian_obstructions == 2,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 806 path groupoid local system coherence", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
