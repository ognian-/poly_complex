"""Work 316: cellular branch attachments for arbitrary permutation cycles."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

from .multibranch_continuation import from_cycles, identity

IDENTIFIER = "Coh_poly/work316-cycle-branch-attachments/v1"
EXPECTED_REPORT_DIGEST = "67ddfc524a677a853138cd314bcf64fb46c884749a1d48ecc74ae1a6d9f24708"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _zero(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def _matrix(rows):
    return tuple(tuple(row) for row in rows)


def matmul(left, right):
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0])))
        for i in range(len(left))
    )


def rank_q(rows):
    matrix = [[Fraction(entry) for entry in row] for row in rows]
    if not matrix:
        return 0
    row_count, column_count = len(matrix), len(matrix[0])
    rank = column = 0
    while rank < row_count and column < column_count:
        pivot = next((row for row in range(rank, row_count) if matrix[row][column]), None)
        if pivot is None:
            column += 1
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [entry / scale for entry in matrix[rank]]
        for row in range(row_count):
            if row != rank and matrix[row][column]:
                scale = matrix[row][column]
                matrix[row] = [left - scale * right for left, right in zip(matrix[row], matrix[rank])]
        rank += 1
        column += 1
    return rank


def cycle_decomposition(permutation):
    unseen = set(range(len(permutation)))
    cycles = []
    while unseen:
        start = min(unseen)
        cycle = []
        current = start
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = permutation[current]
        cycles.append(tuple(cycle))
    return tuple(cycles)


def permutation_boundary(permutation):
    n = len(permutation)
    matrix = _zero(n, n)
    for source, target in enumerate(permutation):
        matrix[source][source] -= 1
        matrix[target][source] += 1
    return _matrix(matrix)


def source_boundaries(permutation):
    """Coned cycle polygons: d1:C1->C0 and d2:C2->C1."""
    cycles = cycle_decomposition(permutation)
    n, component_count = len(permutation), len(cycles)
    component = {sheet: index for index, cycle in enumerate(cycles) for sheet in cycle}
    d1 = _zero(component_count + n, 2 * n)
    d2 = _zero(2 * n, n)
    for sheet, target in enumerate(permutation):
        d1[component[sheet]][sheet] -= 1
        d1[component_count + sheet][sheet] += 1
        d1[component_count + sheet][n + sheet] -= 1
        d1[component_count + target][n + sheet] += 1
        d2[sheet][sheet] += 1
        d2[n + sheet][sheet] += 1
        d2[target][sheet] -= 1
    return _matrix(d1), _matrix(d2)


def target_boundaries():
    return ((-1, 0), (1, 0)), ((0,), (1,))


def covering_maps(permutation):
    cycles = cycle_decomposition(permutation)
    n, component_count = len(permutation), len(cycles)
    f0 = _zero(2, component_count + n)
    for center in range(component_count):
        f0[0][center] = 1
    for sheet in range(n):
        f0[1][component_count + sheet] = 1
    f1 = _zero(2, 2 * n)
    for sheet in range(n):
        f1[0][sheet] = 1
        f1[1][n + sheet] = 1
    return _matrix(f0), _matrix(f1), (tuple(1 for _ in range(n)),)


@dataclass(frozen=True, slots=True)
class Attachment:
    name: str
    permutation: tuple[int, ...]
    cycles: tuple[tuple[int, ...], ...]
    cycle_lengths: tuple[int, ...]
    chain_ranks: tuple[int, int, int]
    d1: tuple[tuple[int, ...], ...]
    d2: tuple[tuple[int, ...], ...]
    f0: tuple[tuple[int, ...], ...]
    f1: tuple[tuple[int, ...], ...]
    f2: tuple[tuple[int, ...], ...]
    boundary_block: tuple[tuple[int, ...], ...]
    d1d2_zero: bool
    chain_squares: tuple[bool, bool]
    boundary_homology: tuple[int, int]
    filled_homology: tuple[int, int, int]
    cellular_degree: int
    ramification_defect: int


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_schema: str
    face_boundary_law: str
    attachments: tuple[Attachment, ...]
    arbitrary_permutation_law: str
    checks: int
    failures: int
    fixed_point_control: bool
    disconnected_control: bool
    nonclaims: tuple[str, ...]
    digest: str


def build_attachment(name, permutation):
    permutation = tuple(permutation)
    if sorted(permutation) != list(range(len(permutation))):
        raise ValueError("expected a permutation of 0,...,n-1")
    cycles = cycle_decomposition(permutation)
    n, component_count = len(permutation), len(cycles)
    d1, d2 = source_boundaries(permutation)
    td1, td2 = target_boundaries()
    f0, f1, f2 = covering_maps(permutation)
    r1, r2 = rank_q(d1), rank_q(d2)
    return Attachment(
        name,
        permutation,
        cycles,
        tuple(len(cycle) for cycle in cycles),
        (component_count + n, 2 * n, n),
        d1,
        d2,
        f0,
        f1,
        f2,
        tuple(tuple(d1[component_count + row][n + column] for column in range(n)) for row in range(n)),
        all(entry == 0 for row in matmul(d1, d2) for entry in row),
        (matmul(td1, f1) == matmul(f0, d1), matmul(td2, f2) == matmul(f1, d2)),
        (n - rank_q(permutation_boundary(permutation)), n - rank_q(permutation_boundary(permutation))),
        (component_count + n - r1, 2 * n - r1 - r2, n - r2),
        n,
        n - component_count,
    )


def build_report():
    fixtures = (
        ("identity-four", identity(4)),
        ("four-cycle", from_cycles(4, (0, 1, 2, 3))),
        ("cubic-transposition", from_cycles(3, (0, 1))),
        ("quartic-double-transposition", from_cycles(4, (0, 1), (2, 3))),
        ("quartic-transposition", from_cycles(4, (1, 2))),
        ("quartic-three-cycle", from_cycles(4, (0, 1, 2))),
        ("mixed-five-sheet", from_cycles(5, (0, 1), (2, 3, 4))),
    )
    attachments = tuple(build_attachment(name, permutation) for name, permutation in fixtures)
    failures = 0
    for attachment in attachments:
        component_count = len(attachment.cycles)
        failures += not attachment.d1d2_zero
        failures += sum(not item for item in attachment.chain_squares)
        failures += attachment.boundary_block != permutation_boundary(attachment.permutation)
        failures += attachment.boundary_homology != (component_count, component_count)
        failures += attachment.filled_homology != (component_count, 0, 0)
        failures += attachment.ramification_defect != len(attachment.permutation) - component_count
    identity_attachment = attachments[0]
    return _seal(
        Report(
            IDENTIFIER,
            "one center per permutation cycle; radial r_i, boundary e_i:i->p(i), and triangle f_i",
            "partial f_i=r_i+e_i-r_(p(i)); the boundary block is literally P-I",
            attachments,
            "for p in S_n the punctured boundary has (H0,H1)=(c(p),c(p)); coning each cycle gives c(p) disks, total degree n, and defect n-c(p)",
            len(attachments) * 7,
            failures,
            identity_attachment.ramification_defect == 0 and identity_attachment.filled_homology == (4, 0, 0),
            attachments[-1].filled_homology == (2, 0, 0),
            (
                "the coned-cycle attachment is a chosen cellular realization, not a unique geometry",
                "several cycle components over one branch value are retained rather than forced connected",
                "P-I and a discriminant exponent are connected by rank/defect, not identified as carriers",
                "local attachments alone do not impose the global product-one relation",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    mixed = report.attachments[-1]
    return (
        report.identifier == IDENTIFIER
        and len(report.attachments) == 7
        and report.checks == 49
        and report.failures == 0
        and report.fixed_point_control
        and report.disconnected_control
        and mixed.cycle_lengths == (2, 3)
        and mixed.ramification_defect == 3
        and all(attachment.d1d2_zero and all(attachment.chain_squares) for attachment in report.attachments)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 316 cycle branch attachments")
    return report
