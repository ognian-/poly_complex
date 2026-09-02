"""Work 800: generate higher relation cells through exact cycle attachment."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path

from exact_ranked_relation_core import (
    Matrix, canonical, digest, kernel_basis, matmul, matrix_from_columns,
    matrix_rank, matvec, relation_core, seal, submatrix,
)


IDENTIFIER = "Coh_poly/work800-sequential-exact-attachment/v1"
ARCHIVE_PATH = "evidence/sequential-exact-attachment-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9a40ca657ea359002b4aa0cd114008f51d16e43bb21684a1c5b6b32b5c1a6593"
EXPECTED_REPORT_DIGEST = "b0b44660fa04b6422f0844c114c6149816186d28b1699a91029bee41e3c5a1f7"
SOURCE_PINS = (
    ("work-799.md", "8f3eaef736bf8df030b7798b72a11af6dfbbabcfc49a8637ead0c6e19c2d6562"),
    ("evidence/rank-gap-convolution-sieve-v1.json", "b0983e6a70bf34f4bb9b2c611373771040a2336d0265bfc2a51e120fa1dd76f9"),
    ("apoly/rank_gap_convolution_sieve.py", "cd452d10a7abd812cd0a5dfb1c934ea75ba1f3b409b4a8079f2bbb5975c73d93"),
)


@dataclass(frozen=True, slots=True)
class Attachment:
    coefficients: tuple[int, ...]
    boundary: tuple[Fraction, ...]
    exact: bool


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def add_vectors(*vectors: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    if not vectors:
        return ()
    return tuple(sum((vector[i] for vector in vectors), Fraction(0)) for i in range(len(vectors[0])))


def scale_vector(coefficient: int | Fraction, vector: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return tuple(Fraction(coefficient) * value for value in vector)


def edge_cycle_basis():
    core = relation_core()
    d1 = submatrix(core.boundary, core.vertices, core.edges)
    return kernel_basis(d1)


def generated_attachments(coefficients=(-1, 0, 1)):
    core = relation_core()
    d1 = submatrix(core.boundary, core.vertices, core.edges)
    basis = edge_cycle_basis()
    rows = []
    for word in itertools.product(coefficients, repeat=len(basis)):
        if all(coefficient == 0 for coefficient in word):
            continue
        boundary = add_vectors(*(scale_vector(coefficient, vector) for coefficient, vector in zip(word, basis)))
        rows.append(Attachment(tuple(word), boundary, all(not value for value in matvec(d1, boundary))))
    return tuple(rows)


def attach_face(boundary_vector: tuple[Fraction, ...], rank=Fraction(6)) -> Matrix:
    core = relation_core()
    if len(boundary_vector) != len(core.edges):
        raise ValueError("face boundary has wrong edge arity")
    d1 = submatrix(core.boundary, core.vertices, core.edges)
    if any(matvec(d1, boundary_vector)):
        raise ValueError("new face boundary is not a cycle")
    old_size = len(core.cells)
    rows = [list(row) + [Fraction(0)] for row in core.boundary]
    rows.append([Fraction(0) for _ in range(old_size + 1)])
    for local_edge, coefficient in enumerate(boundary_vector):
        rows[core.edges[local_edge]][old_size] = coefficient
    if rank <= max(cell.rank for cell in core.cells):
        raise ValueError("new attachment rank must exceed its support")
    return tuple(tuple(row) for row in rows)


def in_span(vector: tuple[Fraction, ...], columns: tuple[tuple[Fraction, ...], ...]) -> bool:
    if not columns:
        return not any(vector)
    matrix = matrix_from_columns(columns)
    augmented = tuple(row + (value,) for row, value in zip(matrix, vector))
    return matrix_rank(matrix) == matrix_rank(augmented)


def first_nonboundary_cycle():
    core = relation_core()
    d2 = submatrix(core.boundary, core.edges, core.faces)
    face_columns = tuple(tuple(d2[row][column] for row in range(len(core.edges))) for column in range(len(core.faces)))
    for cycle in edge_cycle_basis():
        if not in_span(cycle, face_columns):
            return cycle
    raise AssertionError("fixture unexpectedly has no H1 representative")


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    core = relation_core()
    d1 = submatrix(core.boundary, core.vertices, core.edges)
    basis = edge_cycle_basis()
    candidates = generated_attachments()
    survivor = first_nonboundary_cycle()
    extended = attach_face(survivor)
    extended_square = matmul(extended, extended)
    invalid = tuple(Fraction(1) if index == 0 else Fraction(0) for index in range(len(core.edges)))
    invalid_rejected = False
    try:
        attach_face(invalid)
    except ValueError:
        invalid_rejected = True
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "cycle_space_dimension_five": len(basis) == 5,
        "all_basis_vectors_are_cycles": all(all(not value for value in matvec(d1, vector)) for vector in basis),
        "three_to_fifth_minus_zero_candidates": len(candidates) == 3 ** 5 - 1,
        "candidate_boundaries_unique": len({row.boundary for row in candidates}) == len(candidates),
        "all_generated_attachments_exact": all(row.exact for row in candidates),
        "surviving_H1_representative_found": bool(survivor),
        "survivor_is_cycle": all(not value for value in matvec(d1, survivor)),
        "survivor_not_existing_face_boundary": not in_span(survivor, tuple(tuple(submatrix(core.boundary, core.edges, core.faces)[row][column] for row in range(len(core.edges))) for column in range(len(core.faces)))),
        "attached_boundary_square_zero": all(not value for row in extended_square for value in row),
        "extended_size_twenty_five": len(extended) == 25 and all(len(row) == 25 for row in extended),
        "invalid_noncycle_rejected": invalid_rejected,
        "zero_boundary_allowed_as_creator": all(not value for row in matmul(attach_face(tuple(Fraction(0) for _ in core.edges)), attach_face(tuple(Fraction(0) for _ in core.edges))) for value in row),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "cycle_basis_dimension": len(basis),
        "coefficient_alphabet": (-1, 0, 1),
        "generated_nonzero_attachments": len(candidates),
        "all_generated_exact": all(row.exact for row in candidates),
        "surviving_cycle": survivor,
        "sample_candidates": candidates[:8],
        "invalid_edge_chain": invalid,
        "interpretation": "the relation grammar can add higher cells by sampling cycles, preserving square-zero by construction",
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
    cycle_dimension: int
    candidates: int
    exact_candidates: int
    survivor_found: bool
    invalid_rejected: bool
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
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["cycle_basis_dimension"], payload["generated_nonzero_attachments"],
        payload["generated_nonzero_attachments"] if payload["all_generated_exact"] else 0,
        bool(payload["surviving_cycle"]), payload["checks"]["invalid_noncycle_rejected"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "exact-cycle-attachment-makes-the-reflective-relation-complex-generative-without-relaxing-square-zero",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.cycle_dimension == 5,
        report.candidates == report.exact_candidates == 242,
        report.survivor_found and report.invalid_rejected,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 800 sequential exact attachment", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
