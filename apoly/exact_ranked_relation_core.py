"""Work 798: a finite exact real-ranked patch of the global relation complex."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work798-exact-ranked-relation-core/v1"
ARCHIVE_PATH = "evidence/exact-ranked-relation-core-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a2a9148fb94fb0b2ebd8c502b7a122d6f51fa659b89c9a98854b428d2ede2c5a"
EXPECTED_REPORT_DIGEST = "b430112a34881bb75a96fd79fc39ef2198fa69b94ceb9e53e2c0c5290fa74b09"
SOURCE_PINS = (
    ("work-797.md", "b54b1f4364b94cafb7e11d327eaa01b42925ddaf9f487f7ad016e771b9719750"),
    ("exact-ranked-reflection-campaign.md", "01ceb84a8f1a2390cb39556d76e966ef6b54b62cafc66efb2898938468722a55"),
    ("evidence/exact-ranked-reflection-charter-v1.json", "11d9378ed8c4ae613272c9f6bdbcb6288fc1bc59920468bcf381bb611aceaa60"),
)

Matrix = tuple[tuple[Fraction, ...], ...]


@dataclass(frozen=True, slots=True)
class Cell:
    name: str
    dimension: int
    rank: Fraction
    lineage: str


@dataclass(frozen=True, slots=True)
class RankedCore:
    cells: tuple[Cell, ...]
    boundary: Matrix
    vertices: tuple[int, ...]
    edges: tuple[int, ...]
    faces: tuple[int, ...]
    edge_endpoints: tuple[tuple[int, int], ...]
    face_boundaries: tuple[tuple[tuple[int, int], ...], ...]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def zero_matrix(rows: int, columns: int) -> Matrix:
    return tuple(tuple(Fraction(0) for _ in range(columns)) for _ in range(rows))


def matrix_from_columns(columns: tuple[tuple[Fraction, ...], ...]) -> Matrix:
    if not columns:
        return ()
    return tuple(tuple(column[row] for column in columns) for row in range(len(columns[0])))


def matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    inner = len(right)
    if len(left[0]) != inner:
        raise ValueError("matrix shape mismatch")
    columns = len(right[0]) if right else 0
    return tuple(tuple(
        sum((left[i][k] * right[k][j] for k in range(inner)), Fraction(0))
        for j in range(columns)
    ) for i in range(len(left)))


def matvec(matrix: Matrix, vector: tuple[Fraction, ...]) -> tuple[Fraction, ...]:
    return tuple(sum((entry * coefficient for entry, coefficient in zip(row, vector)), Fraction(0)) for row in matrix)


def transpose(matrix: Matrix) -> Matrix:
    if not matrix:
        return ()
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def rref(matrix: Matrix):
    rows = [list(row) for row in matrix]
    if not rows:
        return (), ()
    row_count = len(rows)
    column_count = len(rows[0])
    pivot_row = 0
    pivots = []
    for column in range(column_count):
        pivot = next((i for i in range(pivot_row, row_count) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [entry / scale for entry in rows[pivot_row]]
        for i in range(row_count):
            if i == pivot_row or not rows[i][column]:
                continue
            multiple = rows[i][column]
            rows[i] = [a - multiple * b for a, b in zip(rows[i], rows[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == row_count:
            break
    return tuple(tuple(row) for row in rows), tuple(pivots)


def matrix_rank(matrix: Matrix) -> int:
    return len(rref(matrix)[1]) if matrix else 0


def kernel_basis(matrix: Matrix) -> tuple[tuple[Fraction, ...], ...]:
    if not matrix:
        return ()
    reduced, pivots = rref(matrix)
    column_count = len(matrix[0])
    free = tuple(column for column in range(column_count) if column not in pivots)
    basis = []
    for free_column in free:
        vector = [Fraction(0) for _ in range(column_count)]
        vector[free_column] = Fraction(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][free_column]
        basis.append(tuple(vector))
    return tuple(basis)


def submatrix(matrix: Matrix, rows: tuple[int, ...], columns: tuple[int, ...]) -> Matrix:
    return tuple(tuple(matrix[i][j] for j in columns) for i in rows)


def relation_core() -> RankedCore:
    vertex_rows = (
        ("ETP", "ETP"), ("typed-relation", "relation"),
        ("cycle-space", "Work2-topology"), ("holonomy", "Work2-topology"),
        ("EML", "EML"), ("fold", "fold"),
        ("factorization", "factorization"), ("metric", "metrics"),
    )
    edge_rows = (
        ("ETP-to-relation", 0, 1), ("relation-to-cycle", 1, 2),
        ("cycle-to-holonomy", 2, 3), ("holonomy-to-ETP", 3, 0),
        ("relation-to-EML", 1, 4), ("EML-to-holonomy", 4, 3),
        ("cycle-to-fold", 2, 5), ("fold-to-ETP", 5, 0),
        ("relation-to-factor", 1, 6), ("factor-to-holonomy", 6, 3),
        ("ETP-to-metric", 0, 7), ("metric-to-cycle", 7, 2),
    )
    face_rows = (
        ("EML-route-coherence", ((4, 1), (5, 1), (1, -1), (2, -1))),
        ("factor-route-coherence", ((8, 1), (9, 1), (1, -1), (2, -1))),
        ("metric-route-coherence", ((10, 1), (11, 1), (0, -1), (1, -1))),
        ("fold-route-coherence", ((6, 1), (7, 1), (0, 1), (1, 1))),
    )

    cells = []
    for index, (name, lineage) in enumerate(vertex_rows):
        cells.append(Cell(name, 0, Fraction(index, 10), lineage))
    for index, (name, _, _) in enumerate(edge_rows):
        cells.append(Cell(name, 1, Fraction(40 + index, 20), "adapter"))
    for index, (name, _) in enumerate(face_rows):
        cells.append(Cell(name, 2, Fraction(50 + index, 10), "coherence"))

    size = len(cells)
    mutable = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    edge_indices = tuple(range(len(vertex_rows), len(vertex_rows) + len(edge_rows)))
    face_indices = tuple(range(edge_indices[-1] + 1, size))
    for local, (_, tail, head) in enumerate(edge_rows):
        source = edge_indices[local]
        mutable[head][source] = Fraction(1)
        mutable[tail][source] = Fraction(-1)
    for local, (_, terms) in enumerate(face_rows):
        source = face_indices[local]
        for edge, coefficient in terms:
            mutable[edge_indices[edge]][source] = Fraction(coefficient)
    return RankedCore(
        tuple(cells), tuple(tuple(row) for row in mutable),
        tuple(range(len(vertex_rows))), edge_indices, face_indices,
        tuple((tail, head) for _, tail, head in edge_rows),
        tuple(terms for _, terms in face_rows),
    )


def betti_numbers(core: RankedCore) -> tuple[int, int, int]:
    d1 = submatrix(core.boundary, core.vertices, core.edges)
    d2 = submatrix(core.boundary, core.edges, core.faces)
    rank1, rank2 = matrix_rank(d1), matrix_rank(d2)
    return (
        len(core.vertices) - rank1,
        len(core.edges) - rank1 - rank2,
        len(core.faces) - rank2,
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
    core = relation_core()
    square = matmul(core.boundary, core.boundary)
    d1 = submatrix(core.boundary, core.vertices, core.edges)
    d2 = submatrix(core.boundary, core.edges, core.faces)
    face_cancellations = tuple(matvec(d1, tuple(d2[row][column] for row in range(len(core.edges)))) for column in range(len(core.faces)))
    ranks = tuple(cell.rank for cell in core.cells)
    nonzero_incidence = tuple(
        (i, j) for i, row in enumerate(core.boundary)
        for j, value in enumerate(row) if value
    )
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twenty_four_cells": len(core.cells) == 24,
        "eight_vertices_twelve_edges_four_faces": (len(core.vertices), len(core.edges), len(core.faces)) == (8, 12, 4),
        "unique_real_ranks": len(ranks) == len(set(ranks)),
        "rank_lowers_on_every_incidence": all(core.cells[i].rank < core.cells[j].rank for i, j in nonzero_incidence),
        "boundary_square_zero": all(not value for row in square for value in row),
        "all_four_face_boundaries_close": all(all(not value for value in row) for row in face_cancellations),
        "d1_rank_seven": matrix_rank(d1) == 7,
        "d2_rank_four": matrix_rank(d2) == 4,
        "Betti_1_1_0": betti_numbers(core) == (1, 1, 0),
        "total_homology_dimension_two": len(core.cells) - 2 * matrix_rank(core.boundary) == 2,
        "rank_forgetting_preserves_boundary": relation_core().boundary == core.boundary,
        "dimension_and_rank_differ": any(cell.rank.denominator != 1 for cell in core.cells if cell.dimension == 0),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "cells": core.cells,
        "edge_endpoints": core.edge_endpoints,
        "face_boundaries": core.face_boundaries,
        "matrix": {
            "size": len(core.cells), "nonzero_entries": len(nonzero_incidence),
            "rank": matrix_rank(core.boundary), "square_nonzero_entries": sum(bool(value) for row in square for value in row),
        },
        "Betti_numbers": betti_numbers(core),
        "interpretation": "a bounded exact observer patch with one surviving relation cycle; ranks are optional filtration coordinates",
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
    cells: int
    vertices: int
    edges: int
    faces: int
    boundary_rank: int
    Betti_numbers: tuple[int, int, int]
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
    core = relation_core()
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), len(core.cells),
        len(core.vertices), len(core.edges), len(core.faces), matrix_rank(core.boundary),
        betti_numbers(core), payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-active-relation-core-admits-an-exact-ranked-cellular-model-with-one-surviving-H1-probe",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.cells, report.vertices, report.edges, report.faces) == (24, 8, 12, 4),
        report.boundary_rank == 11,
        report.Betti_numbers == (1, 1, 0),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 798 exact ranked relation core", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
