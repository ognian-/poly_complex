"""Exact finite utilities for the residual-enriched harmonic campaign.

The module deliberately separates nonlinear solution objects, additive
tangent complexes, metric observers, and residual coordinates.  It provides
finite rational models; it does not model condensed or perfectoid categories.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, is_dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from typing import Iterable


Q = Fraction
Matrix = tuple[tuple[Fraction, ...], ...]
Vector = tuple[Fraction, ...]


def project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if is_dataclass(value):
        return canonical(asdict(value))
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    return value


def digest(value) -> str:
    raw = json.dumps(canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
    return hashlib.sha256(raw).hexdigest()


def seal_payload(value: dict) -> dict:
    result = dict(value)
    result["archive_digest"] = ""
    result["archive_digest"] = digest(result)
    return result


def seal_report(value):
    return replace(value, digest=digest(replace(value, digest="")))


def payload_bytes(value) -> bytes:
    return (json.dumps(canonical(value), indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode("ascii")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_path(path: str) -> str:
    return hashlib.sha256((project_root() / path).read_bytes()).hexdigest()


def source_rows(pins):
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in pins)


def matrix(rows: Iterable[Iterable[int | Fraction]]) -> Matrix:
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def zero(rows: int, cols: int) -> Matrix:
    return tuple(tuple(Fraction(0) for _ in range(cols)) for _ in range(rows))


def identity(size: int) -> Matrix:
    return tuple(tuple(Fraction(int(i == j)) for j in range(size)) for i in range(size))


def transpose(a: Matrix) -> Matrix:
    if not a:
        return ()
    return tuple(tuple(a[i][j] for i in range(len(a))) for j in range(len(a[0])))


def matmul(a: Matrix, b: Matrix) -> Matrix:
    if not a:
        return ()
    if not b:
        return tuple(() for _ in a)
    if len(a[0]) != len(b):
        raise ValueError("matrix shape mismatch")
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def matadd(a: Matrix, b: Matrix, sign: int = 1) -> Matrix:
    if len(a) != len(b) or (a and len(a[0]) != len(b[0])):
        raise ValueError("matrix shape mismatch")
    return tuple(tuple(x + sign * y for x, y in zip(arow, brow)) for arow, brow in zip(a, b))


def matvec(a: Matrix, x: Vector) -> Vector:
    if a and len(a[0]) != len(x):
        raise ValueError("matrix/vector shape mismatch")
    return tuple(sum(value * coordinate for value, coordinate in zip(row, x)) for row in a)


def diagonal(values: Iterable[int | Fraction]) -> Matrix:
    values = tuple(Fraction(value) for value in values)
    return tuple(tuple(values[i] if i == j else Fraction(0) for j in range(len(values))) for i in range(len(values)))


def rref(a: Matrix):
    if not a:
        return (), ()
    work = [list(row) for row in a]
    pivot_row = 0
    pivots = []
    for column in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [value / scale for value in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [x - scale * y for x, y in zip(work[row], work[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == len(work):
            break
    return tuple(tuple(row) for row in work), tuple(pivots)


def rank(a: Matrix) -> int:
    return len(rref(a)[1])


def nullspace(a: Matrix, columns: int | None = None) -> tuple[Vector, ...]:
    if not a:
        count = 0 if columns is None else columns
        return tuple(tuple(Fraction(int(i == j)) for i in range(count)) for j in range(count))
    reduced, pivots = rref(a)
    count = len(a[0])
    free = tuple(column for column in range(count) if column not in pivots)
    basis = []
    for free_column in free:
        vector = [Fraction(0) for _ in range(count)]
        vector[free_column] = 1
        for row, pivot_column in enumerate(pivots):
            vector[pivot_column] = -reduced[row][free_column]
        basis.append(tuple(vector))
    return tuple(basis)


def solve(a: Matrix, b: Vector) -> Vector | None:
    if len(a) != len(b):
        raise ValueError("linear solve shape mismatch")
    columns = len(a[0]) if a else 0
    augmented = tuple(tuple(row) + (b[i],) for i, row in enumerate(a))
    reduced, pivots_all = rref(augmented)
    for row in reduced:
        if not any(row[:columns]) and row[columns]:
            return None
    result = [Fraction(0) for _ in range(columns)]
    for row, pivot in enumerate(pivots_all):
        if pivot < columns:
            result[pivot] = reduced[row][columns]
    return tuple(result)


@dataclass(frozen=True, slots=True)
class IncidencePresentation:
    name: str
    vertices: tuple[str, ...]
    edges: tuple[tuple[str, str, str], ...]

    def validate(self) -> bool:
        names = tuple(name for name, _, _ in self.edges)
        return (
            len(self.vertices) == len(set(self.vertices))
            and len(names) == len(set(names))
            and all(tail in self.vertices and head in self.vertices and tail != head for _, tail, head in self.edges)
        )

    def incidence(self) -> Matrix:
        positions = {vertex: index for index, vertex in enumerate(self.vertices)}
        rows = []
        for _, tail, head in self.edges:
            row = [Fraction(0) for _ in self.vertices]
            row[positions[tail]] = -1
            row[positions[head]] = 1
            rows.append(tuple(row))
        return tuple(rows)

    def components(self) -> tuple[tuple[str, ...], ...]:
        neighbors = {vertex: set() for vertex in self.vertices}
        for _, tail, head in self.edges:
            neighbors[tail].add(head)
            neighbors[head].add(tail)
        unseen = set(self.vertices)
        result = []
        while unseen:
            start = min(unseen)
            stack = [start]
            component = set()
            while stack:
                vertex = stack.pop()
                if vertex in component:
                    continue
                component.add(vertex)
                stack.extend(neighbors[vertex] - component)
            unseen -= component
            result.append(tuple(sorted(component)))
        return tuple(sorted(result))

    def signature(self) -> dict:
        b = self.incidence()
        incidence_rank = rank(b)
        cycle_basis = nullspace(transpose(b), columns=len(self.edges))
        gauge_basis = nullspace(b, columns=len(self.vertices))
        return {
            "name": self.name,
            "vertices": len(self.vertices),
            "edges": len(self.edges),
            "components": len(self.components()),
            "incidence_rank": incidence_rank,
            "gauge_dimension": len(gauge_basis),
            "cycle_dimension": len(cycle_basis),
            "cofiber_dimension": len(self.edges) - incidence_rank,
            "Euler_cycle_formula": len(cycle_basis) == len(self.edges) - len(self.vertices) + len(self.components()),
            "cycle_cofiber_dimensions_match": len(cycle_basis) == len(self.edges) - incidence_rank,
        }


RESIDUAL_TYPES = (
    "cycle-cofiber", "Tate-kernel-cokernel", "denominator-cofiber", "derived-limit"
)


@dataclass(frozen=True, slots=True)
class HarmonicPacket:
    name: str
    presentation: IncidencePresentation
    solution_category: str
    tangent_category: str
    metric_category: str
    coefficient_category: str
    residual_types: tuple[str, ...]
    regularity: str
    positivity: str
    branch: str
    authority: str

    def validate(self) -> tuple[bool, tuple[str, ...]]:
        failures = []
        if not self.presentation.validate():
            failures.append("invalid-incidence-presentation")
        if self.solution_category in {"additive-module", "solid-module"}:
            failures.append("nonlinear-solution-category-collapsed")
        if self.solution_category == self.tangent_category:
            failures.append("solution-and-tangent-categories-collapsed")
        if self.metric_category == self.coefficient_category:
            failures.append("metric-and-coefficient-categories-collapsed")
        if self.residual_types != RESIDUAL_TYPES:
            failures.append("residual-coordinates-collapsed-or-reordered")
        if self.regularity not in {"C1", "C2-point", "smooth"}:
            failures.append("unknown-regularity")
        if self.authority not in {"candidate", "finite-witness", "scoped-theorem", "adapter-theorem", "source-theorem"}:
            failures.append("unknown-authority")
        return not failures, tuple(failures)


def standard_packet(presentation: IncidencePresentation, name: str | None = None) -> HarmonicPacket:
    return HarmonicPacket(
        name or presentation.name,
        presentation,
        "guarded-solution-set",
        "finite-rational-chain-complex",
        "ordered-real-observer",
        "integral-incidence-with-rational-panel",
        RESIDUAL_TYPES,
        "C2-point",
        "positive-edge-current",
        "real-single-valued-panel",
        "finite-witness",
    )


def sample_presentations() -> tuple[IncidencePresentation, ...]:
    return (
        IncidencePresentation("point", ("a",), ()),
        IncidencePresentation("edge", ("a", "b"), (("e", "a", "b"),)),
        IncidencePresentation("path3", ("a", "b", "c"), (("e0", "a", "b"), ("e1", "b", "c"))),
        IncidencePresentation("triangle", ("a", "b", "c"), (("e0", "a", "b"), ("e1", "b", "c"), ("e2", "c", "a"))),
        IncidencePresentation("square-diagonal", ("a", "b", "c", "d"), (("e0", "a", "b"), ("e1", "b", "c"), ("e2", "c", "d"), ("e3", "d", "a"), ("e4", "a", "c"))),
        IncidencePresentation("two-components", ("a", "b", "c", "d"), (("e0", "a", "b"), ("e1", "c", "d"))),
    )
