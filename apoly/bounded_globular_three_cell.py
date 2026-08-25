"""Work 123: one bounded globular three-cell.

The executable certificate in this module mirrors the fixed construction in
``EnvLean/BoundedGlobularThreeCell.lean``.  It replays the current Work-122
fixed Work-115 atlas seam, records the two explicit face composites, and
checks the integral cellular shadow exactly.  The construction is bounded to
this one atlas and this one parallel pair: it does not assert equality of
proof-relevant derivations, arbitrary-context interchange, or global
coherence.

The committed Work-122 Python and Lean sources are live-pinned, and the
Work-122 fixed-atlas seam replays before every public certificate cache path.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from math import gcd, lcm
from pathlib import Path
from typing import Callable

from . import z22_interaction_atlas as z22


__all__ = [
    "BOUNDED_GLOBULAR_THREE_CELL_IDENTIFIER",
    "WORK122_PYTHON_SOURCE_PATH",
    "WORK122_PYTHON_SOURCE_SHA256",
    "WORK122_LEAN_SOURCE_PATH",
    "WORK122_LEAN_SOURCE_SHA256",
    "WORK123_PHASE2_INTEGRATION_ENABLED",
    "WORK123_PHASE2_INTEGRATION_PATH",
    "WORK123_PHASE2_INTEGRATION_SHA256",
    "FROZEN_SOURCE_PINS",
    "COMMON_EQUATOR",
    "IDENTITY_PATH",
    "UPPER_FACE_ORDER",
    "LOWER_FACE_ORDER",
    "UPPER_INTERMEDIATE_PATHS",
    "LOWER_INTERMEDIATE_PATHS",
    "D2_MATRIX",
    "D3_GENERATOR",
    "PINNED_KERNEL_ROWS",
    "UNIT_MINOR_COLUMNS",
    "FaceTransitionLaw",
    "CompositeSide",
    "BoundedFaceTransition",
    "FixedGlobularComposite",
    "FixedLocalInterchangeBoundary",
    "DeclaredBoundedGlobularThreeCell",
    "BoundedCellularShadow",
    "Work123BoundedGlobularThreeCellReport",
    "build_bounded_face_transitions",
    "build_upper_composite",
    "build_lower_composite",
    "build_fixed_local_interchange",
    "build_declared_bounded_three_cell",
    "build_bounded_cellular_shadow",
    "build_bounded_globular_three_cell_report",
    "d3_boundary",
    "d3_retraction",
    "recover_two_cycle_coefficient",
]


BOUNDED_GLOBULAR_THREE_CELL_IDENTIFIER = (
    "Coh_poly/work123-bounded-globular-three-cell/v1"
)

# The separately committed Work-122 predecessor is an exact live dependency.
WORK122_PYTHON_SOURCE_PATH = "apoly/z22_interaction_atlas.py"
WORK122_PYTHON_SOURCE_SHA256 = (
    "1056b5966628ce827518aeee333404284ddc1a709c86419b6413e00dd72f1bff"
)
WORK122_LEAN_SOURCE_PATH = "env-lean/EnvLean/Z22InteractionAtlas.lean"
WORK122_LEAN_SOURCE_SHA256 = (
    "90669e55f1c646bc7367bf5fc66530428964a8318e4d5186b88af3ff4cb79425"
)

# Phase 2 integrates the committed Work-122 occurrence and atlas seam.
WORK123_PHASE2_INTEGRATION_ENABLED = True
WORK123_PHASE2_INTEGRATION_PATH = WORK122_PYTHON_SOURCE_PATH
WORK123_PHASE2_INTEGRATION_SHA256 = WORK122_PYTHON_SOURCE_SHA256

# Exact direct sources needed by the final bounded certificate.
FROZEN_SOURCE_PINS = (
    (WORK122_PYTHON_SOURCE_PATH, WORK122_PYTHON_SOURCE_SHA256),
    (WORK122_LEAN_SOURCE_PATH, WORK122_LEAN_SOURCE_SHA256),
    (
        "env-lean/EnvLean/BoundedGlobularThreeCell.lean",
        "2ff7b565c87518ac3b20f7a3b69cb17d432093c1d1ce33eba5f81303f7085dcf",
    ),
)


VertexPath = tuple[int, ...]
IntegerMatrix = tuple[tuple[int, ...], ...]

COMMON_EQUATOR: VertexPath = (0, 1, 4, 13, 12, 11, 9, 7, 5, 0)
IDENTITY_PATH: VertexPath = (0,)
UPPER_FACE_ORDER = (0, 7, 6, 4, 2)
LOWER_FACE_ORDER = (8, 5, 3, 1)
UPPER_INTERMEDIATE_PATHS: tuple[VertexPath, ...] = (
    (0, 2, 3, 4, 13, 12, 11, 9, 7, 5, 0),
    (0, 2, 3, 12, 11, 9, 7, 5, 0),
    (0, 2, 8, 11, 9, 7, 5, 0),
    (0, 2, 8, 7, 5, 0),
    IDENTITY_PATH,
)
LOWER_INTERMEDIATE_PATHS: tuple[VertexPath, ...] = (
    (0, 1, 6, 10, 13, 12, 11, 9, 7, 5, 0),
    (0, 1, 6, 10, 9, 7, 5, 0),
    (0, 1, 6, 5, 0),
    IDENTITY_PATH,
)

# Literal Work-123/Lean matrix: Work-115 undirected edges index the rows and
# faces 0,...,8 index the columns.
D2_MATRIX: IntegerMatrix = (
    (1, 1, 0, 0, 0, 0, 0, 0, 0),
    (-1, 0, 1, 0, 0, 0, 0, 0, 0),
    (0, -1, -1, 0, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, 0, 0, 0, 0, 1),
    (0, 1, 0, 0, 0, 0, 0, 0, -1),
    (-1, 0, 0, 0, 0, 0, 1, 0, 0),
    (0, 0, 1, 0, 0, 0, -1, 0, 0),
    (-1, 0, 0, 0, 0, 0, 0, 1, 0),
    (0, 0, 0, 0, 0, 0, 1, -1, 0),
    (0, 0, 0, 0, 0, 0, 0, 1, 1),
    (0, -1, 0, 1, 0, 0, 0, 0, 0),
    (0, 0, -1, -1, 0, 0, 0, 0, 0),
    (0, 0, 0, 1, 0, 0, 0, 0, -1),
    (0, 0, -1, 0, 1, 0, 0, 0, 0),
    (0, 0, 0, -1, -1, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 0, -1, 0, 0),
    (0, 0, 0, -1, 0, 1, 0, 0, 0),
    (0, 0, 0, 0, -1, -1, 0, 0, 0),
    (0, 0, 0, 0, 0, 1, 0, 0, -1),
    (0, 0, 0, 0, 0, -1, -1, 0, 0),
    (0, 0, 0, 0, 0, -1, 0, -1, 0),
)
D3_GENERATOR = (1, -1, 1, -1, 1, -1, 1, 1, -1)
PINNED_KERNEL_ROWS = (0, 1, 3, 5, 7, 10, 13, 16)
UNIT_MINOR_COLUMNS = (1, 2, 3, 4, 5, 6, 7, 8)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _typed(value: object) -> object:
    """Inject exact Python runtime types into canonical JSON syntax."""

    if value is None:
        return ["none"]
    if type(value) is bool:
        return ["bool", value]
    if type(value) is int:
        return ["int", str(value)]
    if type(value) is str:
        return ["str", value]
    if isinstance(value, Enum):
        return [
            "enum",
            f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass",
            f"{type(value).__module__}.{type(value).__qualname__}",
            [
                [field.name, _typed(getattr(value, field.name))]
                for field in fields(value)
            ],
        ]
    if type(value) is tuple:
        return ["tuple", [_typed(item) for item in value]]
    if type(value) is list:
        return ["list", [_typed(item) for item in value]]
    if type(value) in (set, frozenset):
        rows = [_typed(item) for item in value]
        rows.sort(key=lambda row: json.dumps(row, sort_keys=True))
        return [type(value).__name__, rows]
    if type(value) is dict:
        rows = [[_typed(key), _typed(item)] for key, item in value.items()]
        rows.sort(key=lambda row: json.dumps(row[0], sort_keys=True))
        return ["dict", rows]
    raise TypeError(f"unsupported canonical payload type: {type(value)!r}")


def _sha256(payload: object) -> str:
    encoded = json.dumps(
        _typed(payload), sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact(left: object, right: object) -> bool:
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact(getattr(left, field.name), getattr(right, field.name))
            for field in fields(left)
        )
    if isinstance(left, Enum):
        return left is right
    if type(left) in (tuple, list):
        return len(left) == len(right) and all(
            _exact(a, b) for a, b in zip(left, right)
        )
    if type(left) is dict:
        if len(left) != len(right):
            return False
        unmatched = list(right.items())
        for left_key, left_value in left.items():
            for index, (right_key, right_value) in enumerate(unmatched):
                if _exact(left_key, right_key):
                    if not _exact(left_value, right_value):
                        return False
                    unmatched.pop(index)
                    break
            else:
                return False
        return not unmatched
    return bool(left == right)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError,
        AssertionError,
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        TypeError,
        ValueError,
        ZeroDivisionError,
    ):
        return False


def _pins_verify(pins: object = None) -> bool:
    actual = FROZEN_SOURCE_PINS if pins is None else pins
    if type(actual) is not tuple or not _exact(actual, FROZEN_SOURCE_PINS):
        return False
    try:
        return all(
            type(row) is tuple
            and len(row) == 2
            and type(row[0]) is str
            and _is_sha256(row[1])
            and (_root() / row[0]).is_file()
            and hashlib.sha256((_root() / row[0]).read_bytes()).hexdigest()
                == row[1]
            for row in actual
        )
    except OSError:
        return False


def _phase2_configuration_verify() -> bool:
    return (
        type(WORK122_PYTHON_SOURCE_PATH) is str
        and bool(WORK122_PYTHON_SOURCE_PATH)
        and _is_sha256(WORK122_PYTHON_SOURCE_SHA256)
        and type(WORK122_LEAN_SOURCE_PATH) is str
        and bool(WORK122_LEAN_SOURCE_PATH)
        and _is_sha256(WORK122_LEAN_SOURCE_SHA256)
        and WORK123_PHASE2_INTEGRATION_ENABLED is True
        and type(WORK123_PHASE2_INTEGRATION_PATH) is str
        and WORK123_PHASE2_INTEGRATION_PATH == WORK122_PYTHON_SOURCE_PATH
        and _is_sha256(WORK123_PHASE2_INTEGRATION_SHA256)
        and WORK123_PHASE2_INTEGRATION_SHA256
            == WORK122_PYTHON_SOURCE_SHA256
        and (
            WORK122_PYTHON_SOURCE_PATH,
            WORK122_PYTHON_SOURCE_SHA256,
        ) in FROZEN_SOURCE_PINS
        and (
            WORK122_LEAN_SOURCE_PATH,
            WORK122_LEAN_SOURCE_SHA256,
        ) in FROZEN_SOURCE_PINS
    )


def _seam_replay(value: object) -> bool:
    return (
        type(value) is z22.FixedWork115AtlasSeam
        and value.verifies()
        and value.object_count == 14
        and len(value.undirected_edges) == 21
        and len(value.facets) == 9
        and value.complete_for_fixed_reverse_collared_hexagon is True
        and value.occurrence_complete_for_arbitrary_sources is False
        and value.arbitrary_carrier_complete is False
        and value.finite_panel_is_universal is False
    )


def _path_guard(path: object) -> bool:
    return (
        type(path) is tuple
        and len(path) >= 1
        and all(type(vertex) is int and 0 <= vertex < 14 for vertex in path)
    )


def _integer_tuple(value: object, length: int | None = None) -> bool:
    return (
        type(value) is tuple
        and (length is None or len(value) == length)
        and all(type(item) is int for item in value)
    )


def _integer_matrix(
    value: object,
    row_count: int | None = None,
    column_count: int | None = None,
) -> bool:
    return (
        type(value) is tuple
        and (row_count is None or len(value) == row_count)
        and all(
            _integer_tuple(row, column_count)
            for row in value
        )
    )


def _concat_paths(*paths: VertexPath) -> VertexPath:
    if not paths or any(not _path_guard(path) for path in paths):
        raise TypeError("path concatenation needs nonempty exact vertex tuples")
    answer = list(paths[0])
    for path in paths[1:]:
        if answer[-1] != path[0]:
            raise ValueError("path concatenation endpoints do not match")
        answer.extend(path[1:])
    return tuple(answer)


def _reverse_path(path: VertexPath) -> VertexPath:
    if not _path_guard(path):
        raise TypeError("path reversal needs one exact vertex tuple")
    return tuple(reversed(path))


def _path_in_graph(
    path: VertexPath, edges: tuple[tuple[int, int], ...]
) -> bool:
    if not _path_guard(path) or type(edges) is not tuple:
        return False
    edge_set = set(edges)
    return all(
        source == target
        or (source, target) in edge_set
        or (target, source) in edge_set
        for source, target in zip(path, path[1:])
    )


def _closed_facet(facet: tuple[int, ...]) -> VertexPath:
    if type(facet) is not tuple or not facet:
        raise TypeError("a facet must be a nonempty exact tuple")
    return facet + (facet[0],)


def _boundary_matrix(
    edges: tuple[tuple[int, int], ...],
    facets: tuple[tuple[int, ...], ...],
) -> IntegerMatrix:
    if type(edges) is not tuple or type(facets) is not tuple:
        raise TypeError("the boundary matrix needs exact edge and facet tuples")
    index = {edge: row for row, edge in enumerate(edges)}
    if len(index) != len(edges):
        raise ValueError("the undirected edge table contains duplicates")
    matrix = [[0 for _ in facets] for _ in edges]
    for column, facet in enumerate(facets):
        path = _closed_facet(facet)
        for source, target in zip(path, path[1:]):
            if (source, target) in index:
                matrix[index[(source, target)]][column] += 1
            elif (target, source) in index:
                matrix[index[(target, source)]][column] -= 1
            else:
                raise ValueError("a facet boundary contains a nonedge")
    return tuple(tuple(row) for row in matrix)


def _matrix_vector(matrix: IntegerMatrix, vector: tuple[int, ...]) -> tuple[int, ...]:
    if (
        type(matrix) is not tuple
        or type(vector) is not tuple
        or any(type(row) is not tuple or len(row) != len(vector) for row in matrix)
        or any(type(value) is not int for row in matrix for value in row)
        or any(type(value) is not int for value in vector)
    ):
        raise TypeError("matrix multiplication needs exact integer tuples")
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def d3_boundary(coefficient: int) -> tuple[int, ...]:
    """Return the boundary of an exact integer multiple of the bounded cell."""

    if type(coefficient) is not int:
        raise TypeError("a Work123 three-chain coefficient must be an integer")
    return tuple(coefficient * value for value in D3_GENERATOR)


def d3_retraction(chain: tuple[int, ...]) -> int:
    """Split ``d3_boundary`` by the primitive face-0 coordinate."""

    if (
        type(chain) is not tuple
        or len(chain) != 9
        or any(type(value) is not int for value in chain)
    ):
        raise TypeError("a Work123 two-chain must be an exact length-nine tuple")
    return chain[0]


def recover_two_cycle_coefficient(chain: tuple[int, ...]) -> int:
    """Recover the unique d3 coefficient of a verified integral two-cycle."""

    coefficient = d3_retraction(chain)
    if _matrix_vector(D2_MATRIX, chain) != (0,) * 21:
        raise ValueError("the supplied two-chain is not a Work123 two-cycle")
    if chain != d3_boundary(coefficient):
        raise AssertionError("the eight pinned rows failed kernel recovery")
    return coefficient


def _rational_rref(
    matrix: IntegerMatrix,
) -> tuple[tuple[tuple[Fraction, ...], ...], tuple[int, ...]]:
    if type(matrix) is not tuple or not matrix:
        raise TypeError("RREF needs a nonempty exact matrix tuple")
    width = len(matrix[0])
    if width == 0 or any(type(row) is not tuple or len(row) != width for row in matrix):
        raise TypeError("RREF needs a rectangular exact matrix")
    rows = [[Fraction(value) for value in row] for row in matrix]
    pivots: list[int] = []
    pivot_row = 0
    for column in range(width):
        selected = next(
            (row for row in range(pivot_row, len(rows)) if rows[row][column]),
            None,
        )
        if selected is None:
            continue
        rows[pivot_row], rows[selected] = rows[selected], rows[pivot_row]
        pivot = rows[pivot_row][column]
        rows[pivot_row] = [value / pivot for value in rows[pivot_row]]
        for row in range(len(rows)):
            if row == pivot_row or not rows[row][column]:
                continue
            multiplier = rows[row][column]
            rows[row] = [
                left - multiplier * right
                for left, right in zip(rows[row], rows[pivot_row])
            ]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return tuple(tuple(row) for row in rows), tuple(pivots)


def _primitive_integer_vector(
    vector: tuple[Fraction, ...],
) -> tuple[int, ...]:
    denominator = 1
    for value in vector:
        denominator = lcm(denominator, value.denominator)
    integers = tuple(int(value * denominator) for value in vector)
    common = 0
    for value in integers:
        common = gcd(common, abs(value))
    if common == 0:
        raise ValueError("the zero vector has no primitive normalization")
    integers = tuple(value // common for value in integers)
    first = next(value for value in integers if value)
    return integers if first > 0 else tuple(-value for value in integers)


def _integer_nullspace_basis(matrix: IntegerMatrix) -> tuple[tuple[int, ...], ...]:
    rref, pivots = _rational_rref(matrix)
    width = len(matrix[0])
    free_columns = tuple(column for column in range(width) if column not in pivots)
    answer = []
    for free in free_columns:
        vector = [Fraction(0) for _ in range(width)]
        vector[free] = Fraction(1)
        for row, pivot in reversed(tuple(enumerate(pivots))):
            vector[pivot] = -sum(
                rref[row][column] * vector[column]
                for column in range(pivot + 1, width)
            )
        answer.append(_primitive_integer_vector(tuple(vector)))
    return tuple(answer)


def _determinant_bareiss(matrix: IntegerMatrix) -> int:
    if type(matrix) is not tuple:
        raise TypeError("determinant needs an exact matrix tuple")
    size = len(matrix)
    if any(type(row) is not tuple or len(row) != size for row in matrix):
        raise TypeError("determinant needs a square exact matrix")
    if size == 0:
        return 1
    rows = [list(row) for row in matrix]
    sign = 1
    previous = 1
    for column in range(size - 1):
        selected = next(
            (row for row in range(column, size) if rows[row][column]),
            None,
        )
        if selected is None:
            return 0
        if selected != column:
            rows[column], rows[selected] = rows[selected], rows[column]
            sign = -sign
        pivot = rows[column][column]
        for row in range(column + 1, size):
            for target in range(column + 1, size):
                numerator = (
                    rows[row][target] * pivot
                    - rows[row][column] * rows[column][target]
                )
                if numerator % previous:
                    raise ArithmeticError("Bareiss division was not exact")
                rows[row][target] = numerator // previous
            rows[row][column] = 0
        previous = pivot
    return sign * rows[-1][-1]


class FaceTransitionLaw(Enum):
    COMPLEMENTARY_ARCS = "complementary-arcs"
    TAIL_TO_REGISTERED_REVERSE = "tail-to-registered-reverse"
    FULL_FACE_COLLAPSE = "full-face-collapse"


class CompositeSide(Enum):
    UPPER = "upper"
    LOWER = "lower"


# face, law, old local arc, new local arc, left context, right context,
# source global path, target global path
_TRANSITION_ROWS: tuple[
    tuple[
        int,
        FaceTransitionLaw,
        VertexPath,
        VertexPath,
        VertexPath,
        VertexPath,
        VertexPath,
        VertexPath,
    ],
    ...,
] = (
    (0, FaceTransitionLaw.COMPLEMENTARY_ARCS,
     (0, 1, 4), (0, 2, 3, 4), (0,),
     (4, 13, 12, 11, 9, 7, 5, 0),
     COMMON_EQUATOR, UPPER_INTERMEDIATE_PATHS[0]),
    (7, FaceTransitionLaw.COMPLEMENTARY_ARCS,
     (3, 4, 13, 12), (3, 12), (0, 2, 3),
     (12, 11, 9, 7, 5, 0),
     UPPER_INTERMEDIATE_PATHS[0], UPPER_INTERMEDIATE_PATHS[1]),
    (6, FaceTransitionLaw.COMPLEMENTARY_ARCS,
     (2, 3, 12, 11), (2, 8, 11), (0, 2),
     (11, 9, 7, 5, 0),
     UPPER_INTERMEDIATE_PATHS[1], UPPER_INTERMEDIATE_PATHS[2]),
    (4, FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
     (8, 11, 9, 7), (8, 7), (0, 2, 8), (7, 5, 0),
     UPPER_INTERMEDIATE_PATHS[2], UPPER_INTERMEDIATE_PATHS[3]),
    (2, FaceTransitionLaw.FULL_FACE_COLLAPSE,
     (0, 2, 8, 7, 5, 0), IDENTITY_PATH, (0,), (0,),
     UPPER_INTERMEDIATE_PATHS[3], UPPER_INTERMEDIATE_PATHS[4]),
    (8, FaceTransitionLaw.COMPLEMENTARY_ARCS,
     (1, 4, 13), (1, 6, 10, 13), (0, 1),
     (13, 12, 11, 9, 7, 5, 0),
     COMMON_EQUATOR, LOWER_INTERMEDIATE_PATHS[0]),
    (5, FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
     (10, 13, 12, 11, 9), (10, 9), (0, 1, 6, 10),
     (9, 7, 5, 0),
     LOWER_INTERMEDIATE_PATHS[0], LOWER_INTERMEDIATE_PATHS[1]),
    (3, FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
     (6, 10, 9, 7, 5), (6, 5), (0, 1, 6), (5, 0),
     LOWER_INTERMEDIATE_PATHS[1], LOWER_INTERMEDIATE_PATHS[2]),
    (1, FaceTransitionLaw.FULL_FACE_COLLAPSE,
     (0, 1, 6, 5, 0), IDENTITY_PATH, (0,), (0,),
     LOWER_INTERMEDIATE_PATHS[2], LOWER_INTERMEDIATE_PATHS[3]),
)
_TRANSITION_BY_FACE = {row[0]: row for row in _TRANSITION_ROWS}


_TRANSITION_VALID_CACHE: dict[str, "BoundedFaceTransition"] = {}


@dataclass(frozen=True, slots=True)
class BoundedFaceTransition:
    face_index: int
    law: FaceTransitionLaw
    local_source: VertexPath
    local_target: VertexPath
    left_context: VertexPath
    right_context: VertexPath
    source_path: VertexPath
    target_path: VertexPath
    primitive_face_cell_used: bool
    associators_and_unitors_used: bool
    inverse_bigons_used: bool
    horizontal_whiskering_used: bool
    vertical_composition_used: bool
    quotient_sound: bool
    transition_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work123-bounded-face-transition-v1",
            self.face_index,
            self.law.value,
            self.local_source,
            self.local_target,
            self.left_context,
            self.right_context,
            self.source_path,
            self.target_path,
            self.primitive_face_cell_used,
            self.associators_and_unitors_used,
            self.inverse_bigons_used,
            self.horizontal_whiskering_used,
            self.vertical_composition_used,
            self.quotient_sound,
        )

    def verifies(self, seam: z22.FixedWork115AtlasSeam) -> bool:
        # Exact self/type and dependency replay precede every cache lookup.
        if (
            type(self) is not BoundedFaceTransition
            or not _is_sha256(self.transition_digest)
            or not _pins_verify()
            or not _phase2_configuration_verify()
            or not _seam_replay(seam)
            or any(
                type(flag) is not bool
                for flag in (
                    self.primitive_face_cell_used,
                    self.associators_and_unitors_used,
                    self.inverse_bigons_used,
                    self.horizontal_whiskering_used,
                    self.vertical_composition_used,
                    self.quotient_sound,
                )
            )
        ):
            return False
        cached = _TRANSITION_VALID_CACHE.get(self.transition_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(lambda: self._uncached_verifies(seam))

    def _uncached_verifies(self, seam: z22.FixedWork115AtlasSeam) -> bool:
        expected = _TRANSITION_BY_FACE[self.face_index]
        expected_tuple = (
            self.face_index,
            self.law,
            self.local_source,
            self.local_target,
            self.left_context,
            self.right_context,
            self.source_path,
            self.target_path,
        )
        closed_face = _closed_facet(seam.facets[self.face_index])
        if self.law is FaceTransitionLaw.COMPLEMENTARY_ARCS:
            face_replay = _concat_paths(
                self.local_source, _reverse_path(self.local_target)
            ) == closed_face
            derived_flags = (True, True, True, True)
        elif self.law is FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE:
            face_replay = _concat_paths(
                _reverse_path(self.local_target), self.local_source
            ) == closed_face
            derived_flags = (True, True, True, True)
        elif self.law is FaceTransitionLaw.FULL_FACE_COLLAPSE:
            face_replay = (
                self.local_source == closed_face
                and self.local_target == (closed_face[0],)
            )
            derived_flags = (False, False, False, False)
        else:
            return False
        return (
            type(self.face_index) is int
            and type(self.law) is FaceTransitionLaw
            and _exact(expected_tuple, expected)
            and all(_path_guard(path) for path in (
                self.local_source,
                self.local_target,
                self.left_context,
                self.right_context,
                self.source_path,
                self.target_path,
            ))
            and all(_path_in_graph(path, seam.undirected_edges) for path in (
                self.local_source,
                self.local_target,
                self.left_context,
                self.right_context,
                self.source_path,
                self.target_path,
            ))
            and _concat_paths(
                self.left_context, self.local_source, self.right_context
            ) == self.source_path
            and _concat_paths(
                self.left_context, self.local_target, self.right_context
            ) == self.target_path
            and face_replay
            and self.primitive_face_cell_used is True
            and _exact(
                (
                    self.associators_and_unitors_used,
                    self.inverse_bigons_used,
                    self.horizontal_whiskering_used,
                    self.vertical_composition_used,
                ),
                derived_flags,
            )
            and self.quotient_sound is True
            and self.transition_digest == _sha256(self.canonical_payload)
        )


def _make_transition(
    row: tuple[
        int,
        FaceTransitionLaw,
        VertexPath,
        VertexPath,
        VertexPath,
        VertexPath,
        VertexPath,
        VertexPath,
    ],
    seam: z22.FixedWork115AtlasSeam,
) -> BoundedFaceTransition:
    derived = row[1] is not FaceTransitionLaw.FULL_FACE_COLLAPSE
    provisional = BoundedFaceTransition(
        *row, True, derived, derived, derived, derived, True, ""
    )
    result = replace(
        provisional,
        transition_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies(seam):
        raise AssertionError(f"Work123 face {row[0]} failed exact replay")
    _TRANSITION_VALID_CACHE[result.transition_digest] = result
    return result


@lru_cache(maxsize=1)
def build_bounded_face_transitions() -> tuple[BoundedFaceTransition, ...]:
    seam = z22.build_fixed_work115_atlas_seam()
    if not _seam_replay(seam):
        raise AssertionError("the Work122 fixed-atlas seam failed replay")
    result = tuple(_make_transition(row, seam) for row in _TRANSITION_ROWS)
    if tuple(row.face_index for row in result) != UPPER_FACE_ORDER + LOWER_FACE_ORDER:
        raise AssertionError("the nine Work123 face transitions changed order")
    return result


_COMPOSITE_VALID_CACHE: dict[str, "FixedGlobularComposite"] = {}


@dataclass(frozen=True, slots=True)
class FixedGlobularComposite:
    side: CompositeSide
    common_equator: VertexPath
    identity_path: VertexPath
    face_order: tuple[int, ...]
    intermediate_paths: tuple[VertexPath, ...]
    transitions: tuple[BoundedFaceTransition, ...]
    every_transition_quotient_sound: bool
    arbitrary_contexts_covered: bool
    global_composite_schema_constructed: bool
    composite_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work123-fixed-globular-composite-v1",
            self.side.value,
            self.common_equator,
            self.identity_path,
            self.face_order,
            self.intermediate_paths,
            tuple(row.transition_digest for row in self.transitions),
            self.every_transition_quotient_sound,
            self.arbitrary_contexts_covered,
            self.global_composite_schema_constructed,
        )

    def verifies(self, seam: z22.FixedWork115AtlasSeam) -> bool:
        if (
            type(self) is not FixedGlobularComposite
            or not _is_sha256(self.composite_digest)
            or not _pins_verify()
            or not _phase2_configuration_verify()
            or not _seam_replay(seam)
            or type(self.side) is not CompositeSide
            or not _path_guard(self.common_equator)
            or not _path_guard(self.identity_path)
            or not _integer_tuple(self.face_order)
            or type(self.intermediate_paths) is not tuple
            or any(
                not _path_guard(path) for path in self.intermediate_paths
            )
        ):
            return False
        cached = _COMPOSITE_VALID_CACHE.get(self.composite_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(lambda: self._uncached_verifies(seam))

    def _uncached_verifies(self, seam: z22.FixedWork115AtlasSeam) -> bool:
        if self.side is CompositeSide.UPPER:
            expected_order = UPPER_FACE_ORDER
            expected_paths = UPPER_INTERMEDIATE_PATHS
        elif self.side is CompositeSide.LOWER:
            expected_order = LOWER_FACE_ORDER
            expected_paths = LOWER_INTERMEDIATE_PATHS
        else:
            return False
        expected_sources = (COMMON_EQUATOR,) + expected_paths[:-1]
        return (
            type(self.side) is CompositeSide
            and _exact(self.common_equator, COMMON_EQUATOR)
            and _exact(self.identity_path, IDENTITY_PATH)
            and _exact(self.face_order, expected_order)
            and _exact(self.intermediate_paths, expected_paths)
            and type(self.transitions) is tuple
            and len(self.transitions) == len(expected_order)
            and _exact(
                tuple(row.face_index for row in self.transitions),
                expected_order,
            )
            and _exact(
                tuple(row.source_path for row in self.transitions),
                expected_sources,
            )
            and _exact(
                tuple(row.target_path for row in self.transitions),
                expected_paths,
            )
            and all(
                type(row) is BoundedFaceTransition and row.verifies(seam)
                for row in self.transitions
            )
            and self.every_transition_quotient_sound is True
            and all(row.quotient_sound is True for row in self.transitions)
            and self.arbitrary_contexts_covered is False
            and self.global_composite_schema_constructed is False
            and self.composite_digest == _sha256(self.canonical_payload)
        )


def _make_composite(side: CompositeSide) -> FixedGlobularComposite:
    if type(side) is not CompositeSide:
        raise TypeError("a fixed composite needs one exact side")
    seam = z22.build_fixed_work115_atlas_seam()
    transitions = build_bounded_face_transitions()
    order, paths = (
        (UPPER_FACE_ORDER, UPPER_INTERMEDIATE_PATHS)
        if side is CompositeSide.UPPER
        else (LOWER_FACE_ORDER, LOWER_INTERMEDIATE_PATHS)
    )
    selected = tuple(
        next(row for row in transitions if row.face_index == face)
        for face in order
    )
    provisional = FixedGlobularComposite(
        side,
        COMMON_EQUATOR,
        IDENTITY_PATH,
        order,
        paths,
        selected,
        True,
        False,
        False,
        "",
    )
    result = replace(
        provisional, composite_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(seam):
        raise AssertionError(f"the fixed {side.value} composite failed replay")
    _COMPOSITE_VALID_CACHE[result.composite_digest] = result
    return result


@lru_cache(maxsize=1)
def build_upper_composite() -> FixedGlobularComposite:
    return _make_composite(CompositeSide.UPPER)


@lru_cache(maxsize=1)
def build_lower_composite() -> FixedGlobularComposite:
    return _make_composite(CompositeSide.LOWER)


_INTERCHANGE_VALID_CACHE: dict[str, "FixedLocalInterchangeBoundary"] = {}


@dataclass(frozen=True, slots=True)
class FixedLocalInterchangeBoundary:
    face_pair: tuple[int, int]
    face0_loop: VertexPath
    face1_loop: VertexPath
    source_path: VertexPath
    target_components: tuple[VertexPath, VertexPath]
    target_path: VertexPath
    first_collapse_order: tuple[int, int]
    second_collapse_order: tuple[int, int]
    first_route_quotient_sound: bool
    second_route_quotient_sound: bool
    proof_relevant_routes_separately_typed: bool
    derivation_terms_equal_claimed: bool
    arbitrary_interchange_claimed: bool
    global_interchange_coherence_claimed: bool
    interchange_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work123-fixed-local-face0-face1-interchange-v1",
            self.face_pair,
            self.face0_loop,
            self.face1_loop,
            self.source_path,
            self.target_components,
            self.target_path,
            self.first_collapse_order,
            self.second_collapse_order,
            self.first_route_quotient_sound,
            self.second_route_quotient_sound,
            self.proof_relevant_routes_separately_typed,
            self.derivation_terms_equal_claimed,
            self.arbitrary_interchange_claimed,
            self.global_interchange_coherence_claimed,
        )

    def verifies(self, seam: z22.FixedWork115AtlasSeam) -> bool:
        if (
            type(self) is not FixedLocalInterchangeBoundary
            or not _is_sha256(self.interchange_digest)
            or not _pins_verify()
            or not _phase2_configuration_verify()
            or not _seam_replay(seam)
            or not _integer_tuple(self.face_pair, 2)
            or not _path_guard(self.face0_loop)
            or not _path_guard(self.face1_loop)
            or not _path_guard(self.source_path)
            or type(self.target_components) is not tuple
            or len(self.target_components) != 2
            or any(
                not _path_guard(path) for path in self.target_components
            )
            or not _path_guard(self.target_path)
            or not _integer_tuple(self.first_collapse_order, 2)
            or not _integer_tuple(self.second_collapse_order, 2)
        ):
            return False
        cached = _INTERCHANGE_VALID_CACHE.get(self.interchange_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(lambda: (
            _exact(self.face_pair, (0, 1))
            and _exact(self.face0_loop, _closed_facet(seam.facets[0]))
            and _exact(self.face1_loop, _closed_facet(seam.facets[1]))
            and _exact(
                self.source_path,
                _concat_paths(self.face0_loop, self.face1_loop),
            )
            and _exact(
                self.target_components,
                (IDENTITY_PATH, IDENTITY_PATH),
            )
            and _exact(
                self.target_path,
                _concat_paths(*self.target_components),
            )
            and _exact(self.first_collapse_order, (0, 1))
            and _exact(self.second_collapse_order, (1, 0))
            and self.first_route_quotient_sound is True
            and self.second_route_quotient_sound is True
            and self.proof_relevant_routes_separately_typed is True
            and self.derivation_terms_equal_claimed is False
            and self.arbitrary_interchange_claimed is False
            and self.global_interchange_coherence_claimed is False
            and self.interchange_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_fixed_local_interchange() -> FixedLocalInterchangeBoundary:
    seam = z22.build_fixed_work115_atlas_seam()
    face0 = _closed_facet(seam.facets[0])
    face1 = _closed_facet(seam.facets[1])
    provisional = FixedLocalInterchangeBoundary(
        (0, 1),
        face0,
        face1,
        _concat_paths(face0, face1),
        (IDENTITY_PATH, IDENTITY_PATH),
        IDENTITY_PATH,
        (0, 1),
        (1, 0),
        True,
        True,
        True,
        False,
        False,
        False,
        "",
    )
    result = replace(
        provisional, interchange_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(seam):
        raise AssertionError("the fixed face-0/face-1 interchange failed replay")
    _INTERCHANGE_VALID_CACHE[result.interchange_digest] = result
    return result


_CELL_VALID_CACHE: dict[str, "DeclaredBoundedGlobularThreeCell"] = {}


@dataclass(frozen=True, slots=True)
class DeclaredBoundedGlobularThreeCell:
    constructor_name: str
    upper: FixedGlobularComposite
    lower: FixedGlobularComposite
    declared_cell_count: int
    upper_face_order: tuple[int, ...]
    lower_face_order: tuple[int, ...]
    face_multiplicities: tuple[int, ...]
    each_face_used_once: bool
    face_orders_nodup_and_disjoint: bool
    bounded_parallel_pair_only: bool
    arbitrary_parallel_family_constructed: bool
    global_three_cell_schema_constructed: bool
    cell_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work123-one-declared-bounded-globular-three-cell-v1",
            self.constructor_name,
            self.upper.composite_digest,
            self.lower.composite_digest,
            self.declared_cell_count,
            self.upper_face_order,
            self.lower_face_order,
            self.face_multiplicities,
            self.each_face_used_once,
            self.face_orders_nodup_and_disjoint,
            self.bounded_parallel_pair_only,
            self.arbitrary_parallel_family_constructed,
            self.global_three_cell_schema_constructed,
        )

    def verifies(self, seam: z22.FixedWork115AtlasSeam) -> bool:
        if (
            type(self) is not DeclaredBoundedGlobularThreeCell
            or not _is_sha256(self.cell_digest)
            or not _pins_verify()
            or not _phase2_configuration_verify()
            or not _seam_replay(seam)
            or type(self.constructor_name) is not str
            or type(self.declared_cell_count) is not int
            or not _integer_tuple(self.upper_face_order)
            or not _integer_tuple(self.lower_face_order)
            or not _integer_tuple(self.face_multiplicities, 9)
        ):
            return False
        cached = _CELL_VALID_CACHE.get(self.cell_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        combined = self.upper_face_order + self.lower_face_order
        return _fails_closed(lambda: (
            _exact(self.constructor_name, "boundedAssociahedron")
            and type(self.upper) is FixedGlobularComposite
            and type(self.lower) is FixedGlobularComposite
            and self.upper.verifies(seam)
            and self.lower.verifies(seam)
            and self.upper.side is CompositeSide.UPPER
            and self.lower.side is CompositeSide.LOWER
            and self.upper.common_equator == self.lower.common_equator
                == COMMON_EQUATOR
            and self.upper.identity_path == self.lower.identity_path
                == IDENTITY_PATH
            and self.declared_cell_count == 1
            and type(self.declared_cell_count) is int
            and _exact(self.upper_face_order, UPPER_FACE_ORDER)
            and _exact(self.lower_face_order, LOWER_FACE_ORDER)
            and _exact(
                self.face_multiplicities,
                tuple(combined.count(face) for face in range(9)),
            )
            and _exact(self.face_multiplicities, (1,) * 9)
            and len(combined) == 9
            and len(set(self.upper_face_order)) == len(self.upper_face_order)
            and len(set(self.lower_face_order)) == len(self.lower_face_order)
            and set(self.upper_face_order).isdisjoint(self.lower_face_order)
            and self.each_face_used_once is True
            and self.face_orders_nodup_and_disjoint is True
            and self.bounded_parallel_pair_only is True
            and self.arbitrary_parallel_family_constructed is False
            and self.global_three_cell_schema_constructed is False
            and self.cell_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_declared_bounded_three_cell() -> DeclaredBoundedGlobularThreeCell:
    seam = z22.build_fixed_work115_atlas_seam()
    upper = build_upper_composite()
    lower = build_lower_composite()
    combined = UPPER_FACE_ORDER + LOWER_FACE_ORDER
    provisional = DeclaredBoundedGlobularThreeCell(
        "boundedAssociahedron",
        upper,
        lower,
        1,
        UPPER_FACE_ORDER,
        LOWER_FACE_ORDER,
        tuple(combined.count(face) for face in range(9)),
        True,
        True,
        True,
        False,
        False,
        "",
    )
    result = replace(provisional, cell_digest=_sha256(provisional.canonical_payload))
    if not result.verifies(seam):
        raise AssertionError("the declared bounded three-cell failed replay")
    _CELL_VALID_CACHE[result.cell_digest] = result
    return result


_SHADOW_VALID_CACHE: dict[str, "BoundedCellularShadow"] = {}


@dataclass(frozen=True, slots=True)
class BoundedCellularShadow:
    d2_matrix: IntegerMatrix
    d3_generator: tuple[int, ...]
    pinned_kernel_rows: tuple[int, ...]
    unit_minor_columns: tuple[int, ...]
    unit_minor_determinant: int
    rank_d2: int
    kernel_basis: tuple[tuple[int, ...], ...]
    column_support_sizes: tuple[int, ...]
    d2_d3_zero: bool
    kernel_determined_by_pinned_rows: bool
    unit_minor_is_unimodular: bool
    d3_retraction_coordinate: int
    d3_primitive_value: int
    d3_split_injective: bool
    d3_image_equivalent_to_integers: bool
    two_cycles_exactly_d3_image: bool
    bounded_h2_killed: bool
    bounded_h3_zero: bool
    shadow_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work123-fixed-integral-cellular-shadow-v1",
            self.d2_matrix,
            self.d3_generator,
            self.pinned_kernel_rows,
            self.unit_minor_columns,
            self.unit_minor_determinant,
            self.rank_d2,
            self.kernel_basis,
            self.column_support_sizes,
            self.d2_d3_zero,
            self.kernel_determined_by_pinned_rows,
            self.unit_minor_is_unimodular,
            self.d3_retraction_coordinate,
            self.d3_primitive_value,
            self.d3_split_injective,
            self.d3_image_equivalent_to_integers,
            self.two_cycles_exactly_d3_image,
            self.bounded_h2_killed,
            self.bounded_h3_zero,
        )

    def verifies(self, seam: z22.FixedWork115AtlasSeam) -> bool:
        if (
            type(self) is not BoundedCellularShadow
            or not _is_sha256(self.shadow_digest)
            or not _pins_verify()
            or not _phase2_configuration_verify()
            or not _seam_replay(seam)
            or not _integer_matrix(self.d2_matrix, 21, 9)
            or not _integer_tuple(self.d3_generator, 9)
            or not _integer_tuple(self.pinned_kernel_rows, 8)
            or not _integer_tuple(self.unit_minor_columns, 8)
            or type(self.unit_minor_determinant) is not int
            or type(self.rank_d2) is not int
            or not _integer_matrix(self.kernel_basis, 1, 9)
            or not _integer_tuple(self.column_support_sizes, 9)
            or type(self.d3_retraction_coordinate) is not int
            or type(self.d3_primitive_value) is not int
        ):
            return False
        cached = _SHADOW_VALID_CACHE.get(self.shadow_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(lambda: self._uncached_verifies(seam))

    def _uncached_verifies(self, seam: z22.FixedWork115AtlasSeam) -> bool:
        pinned = tuple(self.d2_matrix[row] for row in self.pinned_kernel_rows)
        minor = tuple(
            tuple(self.d2_matrix[row][column] for column in self.unit_minor_columns)
            for row in self.pinned_kernel_rows
        )
        full_kernel = _integer_nullspace_basis(self.d2_matrix)
        pinned_kernel = _integer_nullspace_basis(pinned)
        determinant = _determinant_bareiss(minor)
        support = tuple(
            sum(self.d2_matrix[row][column] != 0 for row in range(21))
            for column in range(9)
        )
        _, pivots = _rational_rref(self.d2_matrix)
        return (
            _exact(self.d2_matrix, D2_MATRIX)
            and _exact(
                self.d2_matrix,
                _boundary_matrix(seam.undirected_edges, seam.facets),
            )
            and len(self.d2_matrix) == 21
            and all(
                type(value) is int and value in (-1, 0, 1)
                for row in self.d2_matrix
                for value in row
            )
            and _exact(self.d3_generator, D3_GENERATOR)
            and _exact(
                self.d3_generator,
                tuple(
                    1 if face in UPPER_FACE_ORDER else -1
                    for face in range(9)
                ),
            )
            and tuple(abs(value) for value in self.d3_generator) == (1,) * 9
            and _exact(self.pinned_kernel_rows, PINNED_KERNEL_ROWS)
            and _exact(self.unit_minor_columns, UNIT_MINOR_COLUMNS)
            and self.unit_minor_determinant == determinant == -1
            and self.rank_d2 == len(pivots) == 8
            and _exact(self.kernel_basis, full_kernel)
            and _exact(self.kernel_basis, (D3_GENERATOR,))
            and _exact(pinned_kernel, (D3_GENERATOR,))
            and _exact(self.column_support_sizes, support)
            and _exact(self.column_support_sizes, seam.facet_lengths)
            and _matrix_vector(self.d2_matrix, self.d3_generator) == (0,) * 21
            and self.d2_d3_zero is True
            and self.kernel_determined_by_pinned_rows is True
            and self.unit_minor_is_unimodular is True
            and abs(self.unit_minor_determinant) == 1
            and self.d3_retraction_coordinate == 0
            and self.d3_primitive_value
                == self.d3_generator[self.d3_retraction_coordinate] == 1
            and all(
                d3_retraction(d3_boundary(coefficient)) == coefficient
                for coefficient in (-2, -1, 0, 1, 2)
            )
            and all(
                recover_two_cycle_coefficient(d3_boundary(coefficient))
                    == coefficient
                for coefficient in (-2, -1, 0, 1, 2)
            )
            and self.d3_split_injective is True
            and self.d3_image_equivalent_to_integers is True
            and self.two_cycles_exactly_d3_image is True
            and self.bounded_h2_killed is True
            and self.bounded_h3_zero is True
            and self.shadow_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_bounded_cellular_shadow() -> BoundedCellularShadow:
    seam = z22.build_fixed_work115_atlas_seam()
    pinned = tuple(D2_MATRIX[row] for row in PINNED_KERNEL_ROWS)
    minor = tuple(
        tuple(D2_MATRIX[row][column] for column in UNIT_MINOR_COLUMNS)
        for row in PINNED_KERNEL_ROWS
    )
    _, pivots = _rational_rref(D2_MATRIX)
    support = tuple(
        sum(D2_MATRIX[row][column] != 0 for row in range(21))
        for column in range(9)
    )
    provisional = BoundedCellularShadow(
        D2_MATRIX,
        D3_GENERATOR,
        PINNED_KERNEL_ROWS,
        UNIT_MINOR_COLUMNS,
        _determinant_bareiss(minor),
        len(pivots),
        _integer_nullspace_basis(D2_MATRIX),
        support,
        True,
        _integer_nullspace_basis(pinned) == (D3_GENERATOR,),
        abs(_determinant_bareiss(minor)) == 1,
        0,
        D3_GENERATOR[0],
        True,
        True,
        True,
        True,
        True,
        "",
    )
    result = replace(
        provisional, shadow_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(seam):
        raise AssertionError("the fixed Work123 cellular shadow failed replay")
    _SHADOW_VALID_CACHE[result.shadow_digest] = result
    return result


_REPORT_VALID_CACHE: dict[str, "Work123BoundedGlobularThreeCellReport"] = {}


@dataclass(frozen=True, slots=True)
class Work123BoundedGlobularThreeCellReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    work122_python_source_path: str
    work122_python_source_sha256: str
    work122_lean_source_path: str
    work122_lean_source_sha256: str
    phase2_integration_enabled: bool
    phase2_integration_path: str
    phase2_integration_sha256: str
    fixed_atlas: z22.FixedWork115AtlasSeam
    transitions: tuple[BoundedFaceTransition, ...]
    upper_composite: FixedGlobularComposite
    lower_composite: FixedGlobularComposite
    local_interchange: FixedLocalInterchangeBoundary
    bounded_three_cell: DeclaredBoundedGlobularThreeCell
    cellular_shadow: BoundedCellularShadow
    exact_common_equator_constructed: bool
    all_nine_face_transitions_constructed: bool
    both_composites_quotient_sound: bool
    one_bounded_three_cell_declared: bool
    fixed_local_interchange_tested: bool
    cellular_chain_complex_verified: bool
    bounded_h2_killed: bool
    bounded_h3_zero: bool
    fixed_work115_atlas_only: bool
    arbitrary_parallel_derivations_covered: bool
    derivation_term_equality_claimed: bool
    arbitrary_context_interchange_claimed: bool
    global_coherence_claimed: bool
    finite_panel_is_universal: bool
    work122_sources_pinned: bool
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work123-bounded-globular-three-cell-report-v1",
            self.identifier,
            self.source_pins,
            self.work122_python_source_path,
            self.work122_python_source_sha256,
            self.work122_lean_source_path,
            self.work122_lean_source_sha256,
            self.phase2_integration_enabled,
            self.phase2_integration_path,
            self.phase2_integration_sha256,
            self.fixed_atlas.seam_digest,
            tuple(row.transition_digest for row in self.transitions),
            self.upper_composite.composite_digest,
            self.lower_composite.composite_digest,
            self.local_interchange.interchange_digest,
            self.bounded_three_cell.cell_digest,
            self.cellular_shadow.shadow_digest,
            self.exact_common_equator_constructed,
            self.all_nine_face_transitions_constructed,
            self.both_composites_quotient_sound,
            self.one_bounded_three_cell_declared,
            self.fixed_local_interchange_tested,
            self.cellular_chain_complex_verified,
            self.bounded_h2_killed,
            self.bounded_h3_zero,
            self.fixed_work115_atlas_only,
            self.arbitrary_parallel_derivations_covered,
            self.derivation_term_equality_claimed,
            self.arbitrary_context_interchange_claimed,
            self.global_coherence_claimed,
            self.finite_panel_is_universal,
            self.work122_sources_pinned,
        )

    def verifies(self) -> bool:
        # Pins/configuration and exact self-type guard precede the cache path.
        if (
            type(self) is not Work123BoundedGlobularThreeCellReport
            or not _is_sha256(self.report_digest)
            or not _pins_verify(self.source_pins)
            or not _phase2_configuration_verify()
            or not _seam_replay(self.fixed_atlas)
        ):
            return False
        cached = _REPORT_VALID_CACHE.get(self.report_digest)
        if cached is not None:
            return self is cached or _exact(self, cached)
        return _fails_closed(lambda: (
            _exact(self.identifier, BOUNDED_GLOBULAR_THREE_CELL_IDENTIFIER)
            and _exact(self.source_pins, FROZEN_SOURCE_PINS)
            and _exact(
                self.work122_python_source_path,
                WORK122_PYTHON_SOURCE_PATH,
            )
            and self.work122_python_source_sha256
                == WORK122_PYTHON_SOURCE_SHA256
            and _is_sha256(self.work122_python_source_sha256)
            and _exact(
                self.work122_lean_source_path,
                WORK122_LEAN_SOURCE_PATH,
            )
            and self.work122_lean_source_sha256
                == WORK122_LEAN_SOURCE_SHA256
            and _is_sha256(self.work122_lean_source_sha256)
            and self.phase2_integration_enabled
                is WORK123_PHASE2_INTEGRATION_ENABLED is True
            and _exact(
                self.phase2_integration_path,
                WORK123_PHASE2_INTEGRATION_PATH,
            )
            and self.phase2_integration_sha256
                == WORK123_PHASE2_INTEGRATION_SHA256
            and _is_sha256(self.phase2_integration_sha256)
            and type(self.transitions) is tuple
            and len(self.transitions) == 9
            and _exact(
                tuple(row.face_index for row in self.transitions),
                UPPER_FACE_ORDER + LOWER_FACE_ORDER,
            )
            and all(
                type(row) is BoundedFaceTransition
                and row.verifies(self.fixed_atlas)
                for row in self.transitions
            )
            and type(self.upper_composite) is FixedGlobularComposite
            and type(self.lower_composite) is FixedGlobularComposite
            and type(self.local_interchange) is FixedLocalInterchangeBoundary
            and type(self.bounded_three_cell)
                is DeclaredBoundedGlobularThreeCell
            and type(self.cellular_shadow) is BoundedCellularShadow
            and self.upper_composite.verifies(self.fixed_atlas)
            and self.lower_composite.verifies(self.fixed_atlas)
            and self.local_interchange.verifies(self.fixed_atlas)
            and self.bounded_three_cell.verifies(self.fixed_atlas)
            and self.cellular_shadow.verifies(self.fixed_atlas)
            and self.exact_common_equator_constructed is True
            and self.all_nine_face_transitions_constructed is True
            and self.both_composites_quotient_sound is True
            and self.one_bounded_three_cell_declared is True
            and self.fixed_local_interchange_tested is True
            and self.cellular_chain_complex_verified is True
            and self.bounded_h2_killed is True
            and self.bounded_h3_zero is True
            and self.fixed_work115_atlas_only is True
            and self.arbitrary_parallel_derivations_covered is False
            and self.derivation_term_equality_claimed is False
            and self.arbitrary_context_interchange_claimed is False
            and self.global_coherence_claimed is False
            and self.finite_panel_is_universal is False
            and self.work122_sources_pinned is True
            and self.report_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_bounded_globular_three_cell_report(
) -> Work123BoundedGlobularThreeCellReport:
    seam = z22.build_fixed_work115_atlas_seam()
    transitions = build_bounded_face_transitions()
    upper = build_upper_composite()
    lower = build_lower_composite()
    interchange = build_fixed_local_interchange()
    cell = build_declared_bounded_three_cell()
    shadow = build_bounded_cellular_shadow()
    provisional = Work123BoundedGlobularThreeCellReport(
        BOUNDED_GLOBULAR_THREE_CELL_IDENTIFIER,
        FROZEN_SOURCE_PINS,
        WORK122_PYTHON_SOURCE_PATH,
        WORK122_PYTHON_SOURCE_SHA256,
        WORK122_LEAN_SOURCE_PATH,
        WORK122_LEAN_SOURCE_SHA256,
        WORK123_PHASE2_INTEGRATION_ENABLED,
        WORK123_PHASE2_INTEGRATION_PATH,
        WORK123_PHASE2_INTEGRATION_SHA256,
        seam,
        transitions,
        upper,
        lower,
        interchange,
        cell,
        shadow,
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        True,
        False,
        False,
        False,
        False,
        False,
        True,
        "",
    )
    result = replace(
        provisional, report_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work123 report failed exact replay")
    _REPORT_VALID_CACHE[result.report_digest] = result
    return result
