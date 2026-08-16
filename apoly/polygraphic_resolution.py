"""Work 95 -- typed occurrence linearizations of the frozen higher atlases.

This module deliberately separates three pieces of data which are easy to
conflate:

* raw vertices, generator occurrences, and *attached* higher cells;
* checked parallel-path boundaries, most of which have no attached filler;
* the formal defect-occurrence presentation obtained by sending every raw
  generator to its own signed occurrence coordinate.

The generator map is constructed before any quotient map.  It is nonzero even
though every scalar evaluator defect in the selected ``P_AC`` and ``G_total``
cuts is zero.  The only degree-two source generator is the bounded Work-72
filler.  The geometric atlas supplies no filler.  Consequently no zero map
between unrelated complexes is advertised as a comparison.

All matrices below are constant integer matrices.  Polynomial values are
retained as exact SymPy serializations and are used only for the evaluator
augmentation.  The historical ``QQ[a,b]`` Koszul comparison stays in its own
typed control record.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from typing import Iterable, Sequence

import sympy as sp


__all__ = [
    "FROZEN_WORK92_SOURCE_SHA256", "FROZEN_WORK93_AC_SOURCE_SHA256",
    "FROZEN_WORK72_SOURCE_SHA256", "FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256",
    "FROZEN_WORK82_SOURCE_SHA256", "FROZEN_WORK84_SOURCE_SHA256",
    "FROZEN_WORK83_KERNEL_SOURCE_SHA256", "FROZEN_WORK69_SOURCE_SHA256",
    "FROZEN_WORK94_PAC_SOURCE_SHA256",
    "FROZEN_WORK94_GEOMETRIC_SOURCE_SHA256",
    "CoefficientDomain", "RelationStatus", "ComparisonDisposition",
    "IntegerMatrix", "SourcePin", "GradingConvention",
    "VertexOccurrence", "GeneratorOccurrence", "RelationOccurrence",
    "OccurrenceDefectPresentation", "RawCellularCut", "DegreewiseMap",
    "SplitKernelCokernelPresentation",
    "CandidateDependencyReport", "OccurrenceLinearization",
    "HistoricalKoszulControl", "TypedComparisonObstruction",
    "HigherRewriteComparison", "build_pac_occurrence_linearization",
    "build_geometric_occurrence_linearization",
    "build_historical_koszul_control", "build_higher_rewrite_comparison",
]


FROZEN_WORK92_SOURCE_SHA256 = (
    "adf76738cad9fb7411165e820c7d19a344d0e6cf9b919b67d6edec7ee9a46da1"
)
FROZEN_WORK93_AC_SOURCE_SHA256 = (
    "f3c36100336e2c496767f5df13ec2067a80732027bb95418561e7f6d73b1f5ac"
)
FROZEN_WORK72_SOURCE_SHA256 = (
    "e2a52a0af86a18f346b555e3a0ad4b3ddbcbf2164abe7effa2dce6eed6c606e5"
)
FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256 = (
    "e75abbcde4e53a2086a05b19410960e46602aad9ab18711f217acfc2e67cd35c"
)
FROZEN_WORK82_SOURCE_SHA256 = (
    "d87399f546b97ddcbf5763616ad3fadb23104e9cea67fb8298f44a3449451942"
)
FROZEN_WORK84_SOURCE_SHA256 = (
    "b6c0078949cd61b503c662874822cccb10e9de3749922e88910453d98a4c91d2"
)
FROZEN_WORK83_KERNEL_SOURCE_SHA256 = (
    "073700c359cc93e23780b83018fcb59cf7d6e4cf073d7029e7127df4ae233edc"
)
FROZEN_WORK69_SOURCE_SHA256 = (
    "68e63e98dbacbf6e4f1e77232ddfad95fa366fcd269f9c15b5577a7cd5d33a3b"
)
FROZEN_WORK94_PAC_SOURCE_SHA256 = (
    "b9323fb5db03b6f967cd262f70fbadd81463f6bbd8200139dedc2116a3b80599"
)
FROZEN_WORK94_GEOMETRIC_SOURCE_SHA256 = (
    "b4ef4317aa2ebac99cf7778920f0cebd766415aac2678aacf90a74bd865d8b76"
)


def _digest(payload: object) -> str:
    return sha256(repr(payload).encode("utf-8")).hexdigest()


def _is_digest(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


class CoefficientDomain(str, Enum):
    ZZ = "ZZ"
    QQ = "QQ"
    QQ_AB = "QQ[a,b]"


class RelationStatus(str, Enum):
    BOUNDARY_ONLY = "checked-boundary-without-filler"
    ATTACHED_FILLER = "attached-higher-generator"


class ComparisonDisposition(str, Enum):
    PROVED_MAP = "proved-map"
    COMPUTED_MAP = "computed-map"
    EXACT_OBSTRUCTION = "exact-obstruction"
    REJECTED_TYPE_MISMATCH = "rejected-type-mismatch"


@dataclass(frozen=True)
class IntegerMatrix:
    """Small immutable exact integer matrix, including empty shapes."""

    nrows: int
    ncols: int
    entries: tuple[tuple[int, ...], ...]

    def __post_init__(self) -> None:
        if type(self.nrows) is not int or type(self.ncols) is not int \
                or self.nrows < 0 or self.ncols < 0:
            raise TypeError("matrix dimensions must be exact nonnegative integers")
        if type(self.entries) is not tuple or len(self.entries) != self.nrows:
            raise ValueError("matrix row count does not match its shape")
        if any(
            type(row) is not tuple or len(row) != self.ncols
            or any(type(value) is not int for value in row)
            for row in self.entries
        ):
            raise TypeError("matrix entries must be immutable exact integers")

    @classmethod
    def zero(cls, nrows: int, ncols: int) -> "IntegerMatrix":
        return cls(nrows, ncols, tuple((0,) * ncols for _ in range(nrows)))

    @classmethod
    def identity(cls, rank: int) -> "IntegerMatrix":
        return cls(
            rank, rank,
            tuple(tuple(1 if row == column else 0 for column in range(rank))
                  for row in range(rank)),
        )

    @classmethod
    def from_rows(
        cls, rows: Iterable[Sequence[int]], *, ncols: int | None = None,
    ) -> "IntegerMatrix":
        entries = tuple(tuple(row) for row in rows)
        if entries:
            width = len(entries[0])
            if ncols is not None and ncols != width:
                raise ValueError("explicit matrix width disagrees with its rows")
        else:
            if ncols is None:
                raise ValueError("an empty-row matrix needs an explicit width")
            width = ncols
        return cls(len(entries), width, entries)

    @classmethod
    def from_columns(
        cls, nrows: int, columns: Iterable[Sequence[int]],
    ) -> "IntegerMatrix":
        frozen = tuple(tuple(column) for column in columns)
        if any(len(column) != nrows for column in frozen):
            raise ValueError("matrix columns do not have the declared height")
        return cls(
            nrows, len(frozen),
            tuple(tuple(frozen[column][row] for column in range(len(frozen)))
                  for row in range(nrows)),
        )

    def multiply(self, right: "IntegerMatrix") -> "IntegerMatrix":
        if type(right) is not IntegerMatrix or self.ncols != right.nrows:
            raise ValueError("integer matrix shapes do not compose")
        return IntegerMatrix(
            self.nrows, right.ncols,
            tuple(tuple(
                sum(self.entries[row][middle] * right.entries[middle][column]
                    for middle in range(self.ncols))
                for column in range(right.ncols)
            ) for row in range(self.nrows)),
        )

    @property
    def rank_over_qq(self) -> int:
        if self.nrows == 0 or self.ncols == 0:
            return 0
        return int(sp.Matrix(self.entries).rank())

    def column(self, index: int) -> tuple[int, ...]:
        if type(index) is not int or not 0 <= index < self.ncols:
            raise IndexError(index)
        return tuple(row[index] for row in self.entries)


@dataclass(frozen=True)
class SourcePin:
    module: str
    artifact: str
    sha256: str
    role: str

    def verifies(self) -> bool:
        if type(self) is not SourcePin or not all(
            type(value) is str and value for value in (
            self.module, self.artifact, self.role,
        )) or not _is_digest(self.sha256):
            return False
        try:
            artifact = Path(self.artifact)
            if (
                artifact.is_absolute()
                or artifact.suffix != ".py"
                or len(artifact.parts) < 2
                or artifact.parts[0] != "apoly"
                or any(part in ("", ".", "..") for part in artifact.parts)
            ):
                return False
            module_parts = artifact.parts[:-1] + (artifact.stem,)
            if (
                any(not part.isidentifier() for part in module_parts)
                or self.module != ".".join(module_parts)
            ):
                return False
            workspace = Path(__file__).resolve().parents[1]
            expected_path = (workspace / artifact).resolve()
            expected_path.relative_to(workspace)
            return (
                expected_path.is_file()
                and sha256(expected_path.read_bytes()).hexdigest() == self.sha256
            )
        except (OSError, RuntimeError, TypeError, ValueError):
            return False


@dataclass(frozen=True)
class GradingConvention:
    name: str
    chain_degrees: tuple[tuple[str, int], ...]
    polygraphic_dimensions: tuple[tuple[str, int], ...]
    dimension_shift: int
    candidate_boundary_is_cell: bool
    next_actual_relation_degree: int
    next_polygraphic_dimension: int

    def verifies(self) -> bool:
        return (
            self.name == "Work95 raw-path desuspension"
            and self.chain_degrees == (
                ("raw object/potential occurrence", 0),
                ("raw generator/defect occurrence", 1),
                ("attached coherence generator", 2),
                ("relation among attached coherence generators", 3),
            )
            and self.polygraphic_dimensions == (
                ("raw term", 1), ("rewrite/equation generator", 2),
                ("coherence generator", 3), ("next relation", 4),
            )
            and self.dimension_shift == 1
            and self.candidate_boundary_is_cell is False
            and self.next_actual_relation_degree == 3
            and self.next_polygraphic_dimension == 4
        )


def _grading() -> GradingConvention:
    return GradingConvention(
        "Work95 raw-path desuspension",
        (
            ("raw object/potential occurrence", 0),
            ("raw generator/defect occurrence", 1),
            ("attached coherence generator", 2),
            ("relation among attached coherence generators", 3),
        ),
        (
            ("raw term", 1), ("rewrite/equation generator", 2),
            ("coherence generator", 3), ("next relation", 4),
        ),
        1, False, 3, 4,
    )


def _occurrence_nonclaims() -> tuple[str, ...]:
    return (
        "checked parallel paths are relation presentations, not attached fillers",
        "zero scalar defects do not make the nonzero occurrence map zero",
        "candidate-boundary dependencies are not four-dimensional cells",
        "rational ranks are not integral freeness or Smith invariants",
        "the finite cut is not a coherent completion or homotopy basis",
    )


@dataclass(frozen=True, order=True)
class VertexOccurrence:
    key: str
    display: str
    scalar_value: str

    def __post_init__(self) -> None:
        if not all(type(value) is str and value for value in (
            self.key, self.display, self.scalar_value,
        )):
            raise ValueError("a vertex occurrence needs exact serialized data")


@dataclass(frozen=True, order=True)
class GeneratorOccurrence:
    key: str
    kind: str
    source_key: str
    target_key: str
    evidence_digest: str
    scalar_defect: str
    orientation: int = 1

    def __post_init__(self) -> None:
        if not all(type(value) is str and value for value in (
            self.key, self.kind, self.source_key, self.target_key,
            self.evidence_digest, self.scalar_defect,
        )):
            raise ValueError("a generator occurrence has incomplete typed data")
        if not _is_digest(self.evidence_digest):
            raise ValueError("a generator occurrence needs one evidence digest")
        if self.source_key == self.target_key:
            raise ValueError("identity paths are not generator occurrences")
        if type(self.orientation) is not int or self.orientation not in (-1, 1):
            raise ValueError("generator orientation is exactly +/-1")
        if self.scalar_defect != "0":
            raise ValueError("the selected occurrence cuts accept only exact scalar defects")


@dataclass(frozen=True, order=True)
class RelationOccurrence:
    key: str
    family: str
    boundary_digest: str
    source_key: str
    target_key: str
    left_path: tuple[str, ...]
    right_path: tuple[str, ...]
    boundary: tuple[tuple[str, int], ...]
    status: RelationStatus
    filler_digest: str | None
    scope: str
    relation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-relation-occurrence-v1", self.key, self.family,
            self.boundary_digest, self.source_key, self.target_key,
            self.left_path, self.right_path, self.boundary,
            self.status.value, self.filler_digest, self.scope,
        )

    def __post_init__(self) -> None:
        if not all(type(value) is str and value for value in (
            self.key, self.family, self.boundary_digest, self.source_key,
            self.target_key, self.scope,
        )) or not _is_digest(self.boundary_digest) \
                or not _is_digest(self.relation_digest):
            raise ValueError("a relation occurrence has incomplete typed data")
        if (
            type(self.left_path) is not tuple
            or type(self.right_path) is not tuple
            or not (self.left_path or self.right_path)
            or any(type(key) is not str or not key for key in self.left_path + self.right_path)
        ):
            raise ValueError("a relation occurrence needs exact parallel-path words")
        if type(self.boundary) is not tuple:
            raise TypeError("a relation boundary must be one immutable sparse column")
        keys = tuple(key for key, _ in self.boundary)
        if len(set(keys)) != len(keys) or any(
            type(key) is not str or not key or type(value) is not int or value == 0
            for key, value in self.boundary
        ):
            raise ValueError("relation boundaries need unique nonzero integer entries")
        if type(self.status) is not RelationStatus:
            raise TypeError("relation status must be typed")
        if self.status is RelationStatus.ATTACHED_FILLER:
            if not _is_digest(self.filler_digest):
                raise ValueError("an attached relation needs its filler digest")
        elif self.filler_digest is not None:
            raise ValueError("a boundary-only relation cannot carry a filler")

    def verifies_against(
        self, generators: tuple[GeneratorOccurrence, ...],
    ) -> bool:
        edge_by_key = {edge.key: edge for edge in generators}
        if len(edge_by_key) != len(generators):
            return False

        def endpoints(path: tuple[str, ...]) -> tuple[str, str] | None:
            if not path:
                return (self.source_key, self.target_key) \
                    if self.source_key == self.target_key else None
            if any(key not in edge_by_key for key in path):
                return None
            edges = tuple(edge_by_key[key] for key in path)
            if any(left.target_key != right.source_key
                   for left, right in zip(edges, edges[1:])):
                return None
            return edges[0].source_key, edges[-1].target_key

        coefficients: dict[str, int] = {}
        for edge in self.left_path:
            coefficients[edge] = coefficients.get(edge, 0) + 1
        for edge in self.right_path:
            coefficients[edge] = coefficients.get(edge, 0) - 1
        expected_boundary = tuple(sorted(
            (key, value) for key, value in coefficients.items() if value
        ))
        return (
            endpoints(self.left_path) == (self.source_key, self.target_key)
            and endpoints(self.right_path) == (self.source_key, self.target_key)
            and self.boundary == expected_boundary
            and self.relation_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True)
class OccurrenceDefectPresentation:
    name: str
    coefficient_domain: CoefficientDomain
    potential_basis: tuple[str, ...]
    defect_basis: tuple[str, ...]
    syzygy_presentation_keys: tuple[str, ...]
    d_defect: IntegerMatrix
    d_syzygy: IntegerMatrix
    scalar_augmentation_values: tuple[str, ...]
    scalar_defects: tuple[str, ...]
    candidate_relations_are_fillers: bool

    def verifies(self) -> bool:
        return (
            type(self.name) is str and bool(self.name)
            and self.coefficient_domain is CoefficientDomain.ZZ
            and all(type(value) is tuple for value in (
                self.potential_basis, self.defect_basis,
                self.syzygy_presentation_keys,
                self.scalar_augmentation_values, self.scalar_defects,
            ))
            and all(type(value) is str for sequence in (
                self.potential_basis, self.defect_basis,
                self.syzygy_presentation_keys,
                self.scalar_augmentation_values, self.scalar_defects,
            ) for value in sequence)
            and type(self.d_defect) is IntegerMatrix
            and type(self.d_syzygy) is IntegerMatrix
            and len(self.potential_basis) == self.d_defect.nrows
            and len(self.defect_basis) == self.d_defect.ncols == self.d_syzygy.nrows
            and len(self.syzygy_presentation_keys) == self.d_syzygy.ncols
            and len(set(self.potential_basis)) == len(self.potential_basis)
            and len(set(self.defect_basis)) == len(self.defect_basis)
            and len(set(self.syzygy_presentation_keys))
            == len(self.syzygy_presentation_keys)
            and len(self.scalar_augmentation_values) == len(self.potential_basis)
            and self.scalar_defects == ("0",) * len(self.defect_basis)
            and self.d_defect.multiply(self.d_syzygy)
            == IntegerMatrix.zero(self.d_defect.nrows, self.d_syzygy.ncols)
            and self.candidate_relations_are_fillers is False
        )


@dataclass(frozen=True)
class RawCellularCut:
    name: str
    object_basis: tuple[str, ...]
    generator_basis: tuple[str, ...]
    attached_basis: tuple[str, ...]
    d1: IntegerMatrix
    d2: IntegerMatrix
    unattached_boundary_keys: tuple[str, ...]

    def verifies(self) -> bool:
        return (
            type(self.name) is str and bool(self.name)
            and all(type(value) is tuple for value in (
                self.object_basis, self.generator_basis,
                self.attached_basis, self.unattached_boundary_keys,
            ))
            and all(type(value) is str for sequence in (
                self.object_basis, self.generator_basis,
                self.attached_basis, self.unattached_boundary_keys,
            ) for value in sequence)
            and type(self.d1) is IntegerMatrix
            and type(self.d2) is IntegerMatrix
            and len(self.object_basis) == self.d1.nrows
            and len(self.generator_basis) == self.d1.ncols == self.d2.nrows
            and len(self.attached_basis) == self.d2.ncols
            and len(set(self.object_basis)) == len(self.object_basis)
            and len(set(self.generator_basis)) == len(self.generator_basis)
            and len(set(self.attached_basis)) == len(self.attached_basis)
            and not set(self.attached_basis).intersection(self.unattached_boundary_keys)
            and self.d1.multiply(self.d2)
            == IntegerMatrix.zero(self.d1.nrows, self.d2.ncols)
        )


@dataclass(frozen=True)
class DegreewiseMap:
    name: str
    f0: IntegerMatrix
    f1: IntegerMatrix
    f2: IntegerMatrix
    degree_zero_residual: IntegerMatrix
    degree_one_residual: IntegerMatrix
    generator_map_constructed_first: bool
    generator_map_nonzero: bool
    structural_zero_only: bool

    def verifies(
        self, source: RawCellularCut, target: OccurrenceDefectPresentation,
    ) -> bool:
        return (
            type(source) is RawCellularCut
            and type(target) is OccurrenceDefectPresentation
            and type(self.name) is str and bool(self.name)
            and all(type(value) is IntegerMatrix for value in (
                self.f0, self.f1, self.f2, self.degree_zero_residual,
                self.degree_one_residual,
            ))
            and (self.f0.nrows, self.f0.ncols)
            == (len(target.potential_basis), len(source.object_basis))
            and (self.f1.nrows, self.f1.ncols)
            == (len(target.defect_basis), len(source.generator_basis))
            and (self.f2.nrows, self.f2.ncols)
            == (len(target.syzygy_presentation_keys), len(source.attached_basis))
            and self.degree_zero_residual
            == _subtract(target.d_defect.multiply(self.f1), self.f0.multiply(source.d1))
            == IntegerMatrix.zero(len(target.potential_basis), len(source.generator_basis))
            and self.degree_one_residual
            == _subtract(target.d_syzygy.multiply(self.f2), self.f1.multiply(source.d2))
            == IntegerMatrix.zero(len(target.defect_basis), len(source.attached_basis))
            and self.generator_map_constructed_first is True
            and self.generator_map_nonzero is (self.f1.rank_over_qq > 0)
            and self.generator_map_nonzero is True
            and self.structural_zero_only is True
        )


def _subtract(left: IntegerMatrix, right: IntegerMatrix) -> IntegerMatrix:
    if (left.nrows, left.ncols) != (right.nrows, right.ncols):
        raise ValueError("integer matrix subtraction needs equal shapes")
    return IntegerMatrix(
        left.nrows, left.ncols,
        tuple(tuple(left.entries[row][column] - right.entries[row][column]
                    for column in range(left.ncols))
              for row in range(left.nrows)),
    )


@dataclass(frozen=True)
class SplitKernelCokernelPresentation:
    """Exact integral kernel/cokernel data for one coordinate inclusion."""

    degree: int
    coefficient_domain: CoefficientDomain
    source_basis: tuple[str, ...]
    target_basis: tuple[str, ...]
    matrix: IntegerMatrix
    source_coordinate_images: tuple[int, ...]
    kernel_basis: tuple[tuple[int, ...], ...]
    cokernel_basis: tuple[str, ...]
    split_injection_proved: bool
    kernel_free_proved: bool
    cokernel_free_proved: bool
    presentation_not_rank_surrogate: bool

    def verifies(self) -> bool:
        if (
            type(self.degree) is not int
            or self.degree not in (0, 1, 2)
            or self.coefficient_domain is not CoefficientDomain.ZZ
            or type(self.source_basis) is not tuple
            or type(self.target_basis) is not tuple
            or any(type(value) is not str
                   for value in self.source_basis + self.target_basis)
            or type(self.matrix) is not IntegerMatrix
            or type(self.source_coordinate_images) is not tuple
            or any(type(value) is not int
                   for value in self.source_coordinate_images)
            or type(self.kernel_basis) is not tuple
            or type(self.cokernel_basis) is not tuple
            or any(
                type(vector) is not tuple
                or any(type(value) is not int for value in vector)
                for vector in self.kernel_basis
            )
            or any(type(value) is not str for value in self.cokernel_basis)
            or len(set(self.source_basis)) != len(self.source_basis)
            or len(set(self.target_basis)) != len(self.target_basis)
            or (self.matrix.nrows, self.matrix.ncols)
            != (len(self.target_basis), len(self.source_basis))
            or len(self.source_coordinate_images) != len(self.source_basis)
            or len(set(self.source_coordinate_images))
            != len(self.source_coordinate_images)
            or any(not 0 <= value < len(self.target_basis)
                   for value in self.source_coordinate_images)
        ):
            return False
        expected = IntegerMatrix.from_columns(
            len(self.target_basis),
            tuple(tuple(1 if row == image else 0
                        for row in range(len(self.target_basis)))
                  for image in self.source_coordinate_images),
        )
        missing = tuple(
            key for index, key in enumerate(self.target_basis)
            if index not in self.source_coordinate_images
        )
        return (
            self.matrix == expected
            and self.kernel_basis == ()
            and self.cokernel_basis == missing
            and self.split_injection_proved is True
            and self.kernel_free_proved is True
            and self.cokernel_free_proved is True
            and self.presentation_not_rank_surrogate is True
        )


@dataclass(frozen=True)
class CandidateDependencyReport:
    candidate_count: int
    candidate_boundary_rank_over_qq: int
    candidate_relation_nullity_over_qq: int
    attached_count: int
    attached_boundary_rank_over_qq: int
    attached_relation_nullity_over_qq: int
    next_chain_degree: int
    next_polygraphic_dimension: int
    candidate_dependencies_are_higher_cells: bool
    actual_higher_relation_constructed: bool

    def verifies(
        self, source: RawCellularCut, target: OccurrenceDefectPresentation,
    ) -> bool:
        return (
            type(source) is RawCellularCut
            and type(target) is OccurrenceDefectPresentation
            and all(type(value) is int for value in (
                self.candidate_count,
                self.candidate_boundary_rank_over_qq,
                self.candidate_relation_nullity_over_qq,
                self.attached_count,
                self.attached_boundary_rank_over_qq,
                self.attached_relation_nullity_over_qq,
                self.next_chain_degree,
                self.next_polygraphic_dimension,
            ))
            and type(self.candidate_dependencies_are_higher_cells) is bool
            and type(self.actual_higher_relation_constructed) is bool
            and self.candidate_count == target.d_syzygy.ncols
            and self.candidate_boundary_rank_over_qq
            == target.d_syzygy.rank_over_qq
            and self.candidate_relation_nullity_over_qq
            == target.d_syzygy.ncols - target.d_syzygy.rank_over_qq
            and self.attached_count == source.d2.ncols
            and self.attached_boundary_rank_over_qq == source.d2.rank_over_qq
            and self.attached_relation_nullity_over_qq
            == source.d2.ncols - source.d2.rank_over_qq
            and self.next_chain_degree == 3
            and self.next_polygraphic_dimension == 4
            and self.candidate_dependencies_are_higher_cells is False
            and self.actual_higher_relation_constructed
            is (self.attached_relation_nullity_over_qq > 0)
            and self.actual_higher_relation_constructed is False
        )


@dataclass(frozen=True)
class OccurrenceLinearization:
    presentation: str
    presentation_digest: str
    source_pins: tuple[SourcePin, ...]
    grading: GradingConvention
    vertices: tuple[VertexOccurrence, ...]
    generators: tuple[GeneratorOccurrence, ...]
    relations: tuple[RelationOccurrence, ...]
    source_complex: RawCellularCut
    defect_presentation: OccurrenceDefectPresentation
    degreewise_map: DegreewiseMap
    split_kernel_cokernel: tuple[SplitKernelCokernelPresentation, ...]
    dependencies: CandidateDependencyReport
    unavailable_higher_shells: tuple[str, ...]
    exact_nonclaims: tuple[str, ...]
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-occurrence-linearization-v1", self.presentation,
            self.presentation_digest,
            tuple((pin.module, pin.sha256) for pin in self.source_pins),
            self.grading, self.vertices, self.generators, self.relations,
            self.source_complex, self.defect_presentation,
            self.degreewise_map, self.split_kernel_cokernel, self.dependencies,
            self.unavailable_higher_shells, self.exact_nonclaims,
        )

    def verifies(self) -> bool:
        if not (
            type(self.presentation) is str
            and type(self.presentation_digest) is str
            and type(self.source_pins) is tuple
            and all(type(row) is SourcePin for row in self.source_pins)
            and type(self.grading) is GradingConvention
            and type(self.vertices) is tuple
            and all(type(row) is VertexOccurrence for row in self.vertices)
            and type(self.generators) is tuple
            and all(type(row) is GeneratorOccurrence for row in self.generators)
            and type(self.relations) is tuple
            and all(type(row) is RelationOccurrence for row in self.relations)
            and type(self.source_complex) is RawCellularCut
            and type(self.defect_presentation) is OccurrenceDefectPresentation
            and type(self.degreewise_map) is DegreewiseMap
            and type(self.split_kernel_cokernel) is tuple
            and all(type(row) is SplitKernelCokernelPresentation
                    for row in self.split_kernel_cokernel)
            and type(self.dependencies) is CandidateDependencyReport
            and type(self.unavailable_higher_shells) is tuple
            and all(type(value) is str
                    for value in self.unavailable_higher_shells)
            and type(self.exact_nonclaims) is tuple
            and all(type(value) is str for value in self.exact_nonclaims)
            and type(self.certificate_digest) is str
        ):
            return False
        try:
            (
                expected_presentation_digest, expected_source_pins,
                expected_vertices, expected_generators, expected_relations,
                expected_unavailable,
            ) = _exact_occurrence_source_snapshot(self.presentation)
            reconstructed = _reconstruct_occurrence_matrices(
                self.vertices, self.generators, self.relations,
            )
        except (AttributeError, ImportError, ArithmeticError, KeyError,
                TypeError, ValueError, AssertionError):
            return False
        if reconstructed is None:
            return False
        d1, candidate_d2, attached_d2, attached_selector = reconstructed
        if (
            self.presentation not in ("P_AC", "G_total")
            or self.presentation_digest != expected_presentation_digest
            or self.source_pins != expected_source_pins
            or not all(pin.verifies() for pin in self.source_pins)
            or self.vertices != expected_vertices
            or self.generators != expected_generators
            or self.relations != expected_relations
            or self.unavailable_higher_shells != expected_unavailable
            or self.exact_nonclaims != _occurrence_nonclaims()
            or not self.grading.verifies()
            or tuple(sorted(self.vertices)) != self.vertices
            or tuple(sorted(self.generators)) != self.generators
            or tuple(sorted(self.relations)) != self.relations
            or len({row.key for row in self.vertices}) != len(self.vertices)
            or len({row.key for row in self.generators}) != len(self.generators)
            or len({row.key for row in self.relations}) != len(self.relations)
            or not all(row.verifies_against(self.generators)
                       for row in self.relations)
            or not self.source_complex.verifies()
            or not self.defect_presentation.verifies()
            or not self.degreewise_map.verifies(
                self.source_complex, self.defect_presentation
            )
            or len(self.split_kernel_cokernel) != 3
            or tuple(row.degree for row in self.split_kernel_cokernel)
            != (0, 1, 2)
            or not all(row.verifies() for row in self.split_kernel_cokernel)
            or not self.dependencies.verifies(
                self.source_complex, self.defect_presentation
            )
            or self.certificate_digest != _digest(self.canonical_payload)
        ):
            return False
        vertices = tuple(row.key for row in self.vertices)
        generators = tuple(row.key for row in self.generators)
        relations = tuple(row.key for row in self.relations)
        attached = tuple(row.key for row in self.relations
                         if row.status is RelationStatus.ATTACHED_FILLER)
        unattached = tuple(row.key for row in self.relations
                           if row.status is RelationStatus.BOUNDARY_ONLY)
        return (
            self.source_complex.name
            == f"{self.presentation} attached-cell cut"
            and self.defect_presentation.name
            == f"{self.presentation} signed occurrence-defect presentation"
            and self.degreewise_map.name
            == f"{self.presentation} raw generators to signed defect occurrences"
            and self.source_complex.object_basis == vertices
            and self.source_complex.generator_basis == generators
            and self.source_complex.attached_basis == attached
            and self.source_complex.unattached_boundary_keys == unattached
            and self.source_complex.d1 == d1
            and self.source_complex.d2 == attached_d2
            and self.defect_presentation.potential_basis == vertices
            and self.defect_presentation.defect_basis == generators
            and self.defect_presentation.syzygy_presentation_keys == relations
            and self.defect_presentation.d_defect == d1
            and self.defect_presentation.d_syzygy == candidate_d2
            and self.defect_presentation.scalar_augmentation_values
            == tuple(row.scalar_value for row in self.vertices)
            and self.defect_presentation.scalar_defects
            == tuple(row.scalar_defect for row in self.generators)
            and self.degreewise_map.f0 == IntegerMatrix.identity(len(vertices))
            and self.degreewise_map.f1 == IntegerMatrix.identity(len(generators))
            and self.degreewise_map.f2 == attached_selector
            and tuple(row.matrix for row in self.split_kernel_cokernel)
            == (self.degreewise_map.f0, self.degreewise_map.f1,
                self.degreewise_map.f2)
            and tuple((row.source_basis, row.target_basis)
                      for row in self.split_kernel_cokernel) == (
                (self.source_complex.object_basis,
                 self.defect_presentation.potential_basis),
                (self.source_complex.generator_basis,
                 self.defect_presentation.defect_basis),
                (self.source_complex.attached_basis,
                 self.defect_presentation.syzygy_presentation_keys),
            )
        )


def _snapshot_rank(matrix: object) -> int:
    """Compute a QQ-rank without pretending a frozen snapshot stores one."""

    nrows = getattr(matrix, "nrows", None)
    ncols = getattr(matrix, "ncols", None)
    entries = getattr(matrix, "entries", None)
    if type(nrows) is not int or type(ncols) is not int or type(entries) is not tuple:
        raise TypeError("the historical control needs one exact matrix snapshot")
    if nrows == 0 or ncols == 0:
        return 0
    return int(sp.Matrix(entries).rank())


@dataclass(frozen=True)
class HistoricalKoszulControl:
    source: str
    target: str
    coefficient_domain: CoefficientDomain
    source_pins: tuple[SourcePin, ...]
    graph_cycle_rank: int
    raw_syzygy_rank: int
    compressed_syzygy_rank: int
    minimal_syzygy_rank: int
    cycles_to_raw_rank: int
    cycles_to_compressed_rank: int
    cycles_to_minimal_rank: int
    generator_maps_supplied: bool
    minimal_map_structurally_zero: bool
    missed_minimal_generator: tuple[int, ...]
    disposition: ComparisonDisposition
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-historical-koszul-control-v1", self.source, self.target,
            self.coefficient_domain.value, self.source_pins,
            self.graph_cycle_rank,
            self.raw_syzygy_rank, self.compressed_syzygy_rank,
            self.minimal_syzygy_rank, self.cycles_to_raw_rank,
            self.cycles_to_compressed_rank, self.cycles_to_minimal_rank,
            self.generator_maps_supplied, self.minimal_map_structurally_zero,
            self.missed_minimal_generator, self.disposition.value,
        )

    def verifies(self) -> bool:
        try:
            from .kernel_gap import hexagon_koszul_regression
            row = hexagon_koszul_regression()
        except (ImportError, ArithmeticError, TypeError, ValueError):
            return False
        return (
            type(self.source_pins) is tuple
            and all(type(pin) is SourcePin for pin in self.source_pins)
            and row.verifies()
            and self.source == "Work69 labelled hexagon graph-cycle module"
            and self.target == "Work69 minimal QQ[a,b] Koszul coordinate"
            and self.coefficient_domain is CoefficientDomain.QQ_AB
            and self.source_pins == (
                SourcePin(
                    "apoly.kernel_gap", "apoly/kernel_gap.py",
                    FROZEN_WORK83_KERNEL_SOURCE_SHA256,
                    "typed Work-69 regression adapter",
                ),
                SourcePin(
                    "apoly.associahedral_gap", "apoly/associahedral_gap.py",
                    FROZEN_WORK69_SOURCE_SHA256,
                    "polynomial-module comparison matrices",
                ),
            )
            and all(pin.verifies() for pin in self.source_pins)
            and self.graph_cycle_rank == row.graph_cycles.rank == 8
            and self.raw_syzygy_rank == row.raw_occurrence_syzygies.rank == 20
            and self.compressed_syzygy_rank
            == row.compressed_defect_syzygies.rank == 5
            and self.minimal_syzygy_rank == row.minimal_resolution.rank == 1
            and self.cycles_to_raw_rank
            == _snapshot_rank(row.cycles_to_raw.matrix) == 8
            and self.cycles_to_compressed_rank
            == _snapshot_rank(row.cycles_to_compressed.matrix) == 3
            and self.cycles_to_minimal_rank
            == _snapshot_rank(row.cycles_to_minimal.matrix) == 0
            and self.generator_maps_supplied is True
            and self.minimal_map_structurally_zero is True
            and self.missed_minimal_generator == row.missed_koszul_representative == (1,)
            and self.disposition is ComparisonDisposition.COMPUTED_MAP
            and self.certificate_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True)
class TypedComparisonObstruction:
    identifier: str
    source_type: str
    target_type: str
    source_domain: CoefficientDomain
    target_domain: CoefficientDomain
    first_missing_map: str
    additional_missing_data: tuple[str, ...]
    arbitrary_zero_map_is_evidence: bool
    dimensions_used_as_map: bool
    disposition: ComparisonDisposition
    obstruction_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-typed-comparison-obstruction-v1", self.identifier,
            self.source_type, self.target_type, self.source_domain.value,
            self.target_domain.value, self.first_missing_map,
            self.additional_missing_data, self.arbitrary_zero_map_is_evidence,
            self.dimensions_used_as_map, self.disposition.value,
        )

    def verifies(self) -> bool:
        return (
            all(type(value) is str and value for value in (
                self.identifier, self.source_type, self.target_type,
                self.first_missing_map,
            ))
            and type(self.source_domain) is CoefficientDomain
            and type(self.target_domain) is CoefficientDomain
            and type(self.additional_missing_data) is tuple
            and self.additional_missing_data
            and all(type(value) is str and value
                    for value in self.additional_missing_data)
            and len(set(self.additional_missing_data))
            == len(self.additional_missing_data)
            and self.arbitrary_zero_map_is_evidence is False
            and self.dimensions_used_as_map is False
            and self.disposition is ComparisonDisposition.REJECTED_TYPE_MISMATCH
            and self.obstruction_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True)
class HigherRewriteComparison:
    pac: OccurrenceLinearization
    geometric: OccurrenceLinearization
    historical_control: HistoricalKoszulControl
    obstructions: tuple[TypedComparisonObstruction, ...]
    work94_source_pins: tuple[SourcePin, ...]
    pac_work94_digest: str
    geometric_work94_digest: str
    work94_dispositions_open: bool
    finite_candidate_atlas_only: bool
    nonzero_koszul_comparison_claim: bool
    finite_four_dimensional_basis_claim: bool
    aggregate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-higher-rewrite-comparison-v1",
            self.pac.certificate_digest, self.geometric.certificate_digest,
            self.historical_control.certificate_digest,
            tuple(row.obstruction_digest for row in self.obstructions),
            tuple((pin.module, pin.artifact, pin.sha256, pin.role)
                  for pin in self.work94_source_pins),
            self.pac_work94_digest, self.geometric_work94_digest,
            self.work94_dispositions_open, self.finite_candidate_atlas_only,
            self.nonzero_koszul_comparison_claim,
            self.finite_four_dimensional_basis_claim,
        )

    def verifies(self) -> bool:
        try:
            from .squier_modulo import build_pac_work94, GlobalVerdict
            from .geometric_fdt import build_geometric_work94
            pac94 = build_pac_work94()
            geometric94 = build_geometric_work94()
            expected_pac = build_pac_occurrence_linearization()
            expected_geometric = build_geometric_occurrence_linearization()
            expected_control = build_historical_koszul_control()
            expected_obstructions = _comparison_obstructions()
        except (ImportError, ArithmeticError, TypeError, ValueError, AssertionError):
            return False
        return (
            type(self.pac) is OccurrenceLinearization
            and type(self.geometric) is OccurrenceLinearization
            and type(self.historical_control) is HistoricalKoszulControl
            and type(self.obstructions) is tuple
            and all(type(row) is TypedComparisonObstruction
                    for row in self.obstructions)
            and type(self.work94_source_pins) is tuple
            and all(type(pin) is SourcePin for pin in self.work94_source_pins)
            and self.pac == expected_pac and self.geometric == expected_geometric
            and self.historical_control == expected_control
            and self.obstructions == expected_obstructions
            and self.pac.verifies() and self.geometric.verifies()
            and self.historical_control.verifies()
            and len(self.obstructions) == 3
            and all(row.verifies() for row in self.obstructions)
            and self.work94_source_pins == _work94_source_pins()
            and all(pin.verifies() for pin in self.work94_source_pins)
            and self.pac_work94_digest == pac94.aggregate_digest
            and self.geometric_work94_digest == geometric94.aggregate_digest
            and self.work94_dispositions_open is True
            and all(
                row.verdict is GlobalVerdict.OPEN
                for row in pac94.dispositions + geometric94.dispositions
            )
            and self.finite_candidate_atlas_only is True
            and self.nonzero_koszul_comparison_claim is False
            and self.finite_four_dimensional_basis_claim is False
            and self.aggregate_digest == _digest(self.canonical_payload)
        )


def _term_polynomial(term: object) -> sp.Expr:
    from . import ac_rewrite as raw
    if isinstance(term, raw.Var):
        return sp.Symbol(term.name, integer=True)
    if isinstance(term, raw.Zero):
        return sp.Integer(0)
    if isinstance(term, raw.One):
        return sp.Integer(1)
    if isinstance(term, raw.Add):
        return sp.expand(_term_polynomial(term.left) + _term_polynomial(term.right))
    if isinstance(term, raw.Mul):
        return sp.expand(_term_polynomial(term.left) * _term_polynomial(term.right))
    raise TypeError("raw scalar evaluation needs one Work-92 term")


class _OccurrenceBuilder:
    def __init__(self, name: str) -> None:
        self.name = name
        self.vertices: dict[str, VertexOccurrence] = {}
        self.generators: dict[str, GeneratorOccurrence] = {}
        self.relations: dict[str, RelationOccurrence] = {}

    def add_vertex(self, key: str, display: str, scalar_value: str) -> None:
        row = VertexOccurrence(key, display, scalar_value)
        old = self.vertices.setdefault(key, row)
        if old != row:
            raise ValueError("one vertex key acquired two payloads")

    def add_raw_edge(self, kind: str, evidence: str, source: object,
                     target: object) -> str:
        from . import ac_rewrite as raw
        source_key = f"raw:{repr(raw.term_key(source))}"
        target_key = f"raw:{repr(raw.term_key(target))}"
        source_value = sp.srepr(_term_polynomial(source))
        target_value = sp.srepr(_term_polynomial(target))
        if sp.expand(_term_polynomial(target) - _term_polynomial(source)) != 0:
            raise ArithmeticError("a frozen raw generator changed scalar evaluation")
        self.add_vertex(source_key, repr(raw.term_key(source)), source_value)
        self.add_vertex(target_key, repr(raw.term_key(target)), target_value)
        key = f"{kind}:{evidence}"
        row = GeneratorOccurrence(
            key, kind, source_key, target_key, evidence, "0", 1
        )
        old = self.generators.setdefault(key, row)
        if old != row:
            raise ValueError("one raw occurrence digest acquired two endpoints")
        return key

    def add_abstract_edge(
        self, *, key: str, kind: str, source_key: str, target_key: str,
        source_display: str, target_display: str, scalar_tag: str,
        evidence_payload: object,
    ) -> str:
        evidence = _digest(evidence_payload)
        self.add_vertex(source_key, source_display, scalar_tag)
        self.add_vertex(target_key, target_display, scalar_tag)
        row = GeneratorOccurrence(
            key, kind, source_key, target_key, evidence, "0", 1
        )
        old = self.generators.setdefault(key, row)
        if old != row:
            raise ValueError("one abstract occurrence key acquired two endpoints")
        return key

    @staticmethod
    def sparse(terms: Iterable[tuple[str, int]]) -> tuple[tuple[str, int], ...]:
        coefficients: dict[str, int] = {}
        for key, value in terms:
            coefficients[key] = coefficients.get(key, 0) + value
        return tuple(sorted((key, value) for key, value in coefficients.items()
                            if value))

    def add_relation(
        self, key: str, family: str, boundary_digest: str,
        left: Sequence[str], right: Sequence[str], status: RelationStatus,
        filler_digest: str | None, scope: str,
        *, identity_endpoint: str | None = None,
    ) -> None:
        left_path, right_path = tuple(left), tuple(right)

        def endpoints(path: tuple[str, ...]) -> tuple[str, str]:
            if not path:
                if identity_endpoint is None or identity_endpoint not in self.vertices:
                    raise ValueError("an empty identity route needs one explicit vertex")
                return identity_endpoint, identity_endpoint
            if any(edge not in self.generators for edge in path):
                raise ValueError("a relation route uses an unknown generator")
            edges = tuple(self.generators[edge] for edge in path)
            if any(first.target_key != second.source_key
                   for first, second in zip(edges, edges[1:])):
                raise ValueError("a relation route is not compositionally ordered")
            return edges[0].source_key, edges[-1].target_key

        if not (left_path or right_path):
            raise ValueError("a relation cannot compare two empty identity routes")
        left_endpoints, right_endpoints = endpoints(left_path), endpoints(right_path)
        if left_endpoints != right_endpoints:
            raise ValueError("relation routes must have the same source and target")
        if identity_endpoint is not None and left_path and right_path:
            raise ValueError("an identity endpoint is accepted only for an empty route")
        boundary = self.sparse(
            tuple((edge, 1) for edge in left_path)
            + tuple((edge, -1) for edge in right_path)
        )
        provisional = RelationOccurrence(
            key, family, boundary_digest, left_endpoints[0], left_endpoints[1],
            left_path, right_path, boundary, status, filler_digest, scope,
            "0" * 64,
        )
        row = RelationOccurrence(
            provisional.key, provisional.family, provisional.boundary_digest,
            provisional.source_key, provisional.target_key,
            provisional.left_path, provisional.right_path,
            provisional.boundary, provisional.status,
            provisional.filler_digest, provisional.scope,
            _digest(provisional.canonical_payload),
        )
        old = self.relations.setdefault(key, row)
        if old != row:
            raise ValueError("one relation key acquired two boundaries")


def _pac_path_from_s(builder: _OccurrenceBuilder, path: object) -> list[str]:
    return [
        builder.add_raw_edge("S", step.step_digest, step.source, step.target)
        for step in path.steps
    ]


def _pac_path_from_e(builder: _OccurrenceBuilder, path: object) -> list[str]:
    return [
        builder.add_raw_edge(
            f"E:{step.direction.value}", step.step_digest,
            step.source, step.target,
        )
        for step in path.steps
    ]


def _pac_completion(builder: _OccurrenceBuilder, completion: object) -> list[str]:
    return _pac_path_from_s(builder, completion.horizontal) \
        + _pac_path_from_e(builder, completion.vertical)


def _pac_source_pins() -> tuple[SourcePin, ...]:
    return (
        SourcePin("apoly.ac_equation_proofs", "apoly/ac_equation_proofs.py",
                  FROZEN_WORK92_SOURCE_SHA256,
                  "raw P_AC generators and paths"),
        SourcePin("apoly.ac_modulo_squares", "apoly/ac_modulo_squares.py",
                  FROZEN_WORK93_AC_SOURCE_SHA256,
                  "finite candidate boundary atlas"),
        SourcePin("apoly.coherence_modulo", "apoly/coherence_modulo.py",
                  FROZEN_WORK72_SOURCE_SHA256,
                  "sole bounded attached filler"),
    )


def _geometric_source_pins() -> tuple[SourcePin, ...]:
    return (
        SourcePin("apoly.geometric_interchange", "apoly/geometric_interchange.py",
                  FROZEN_WORK93_GEOMETRIC_SOURCE_SHA256,
                  "finite geometric candidate atlas"),
        SourcePin("apoly.boundary_fibration", "apoly/boundary_fibration.py",
                  FROZEN_WORK82_SOURCE_SHA256,
                  "certified vertical occurrences"),
        SourcePin("apoly.geometric_polygraph", "apoly/geometric_polygraph.py",
                  FROZEN_WORK84_SOURCE_SHA256,
                  "ground structural paths"),
    )


def _work94_source_pins() -> tuple[SourcePin, ...]:
    return (
        SourcePin(
            "apoly.squier_modulo", "apoly/squier_modulo.py",
            FROZEN_WORK94_PAC_SOURCE_SHA256,
            "exact P_AC source-obligation and OPEN disposition aggregate",
        ),
        SourcePin(
            "apoly.geometric_fdt", "apoly/geometric_fdt.py",
            FROZEN_WORK94_GEOMETRIC_SOURCE_SHA256,
            "exact G_total finite-computad and OPEN disposition aggregate",
        ),
    )


def _pac_builder() -> tuple[_OccurrenceBuilder, str, tuple[SourcePin, ...], tuple[str, ...]]:
    from . import ac_equation_proofs as pac
    from . import ac_modulo_squares as squares
    from . import coherence_modulo as work72

    atlas = squares.build_ac_square_atlas()
    if not atlas.verifies():
        raise AssertionError("the Work-93 AC atlas failed before linearization")
    builder = _OccurrenceBuilder("P_AC")

    strict_branchings = pac.raw_strict_branchings()
    for row in atlas.strict:
        branching = strict_branchings[row.index]
        left = [builder.add_raw_edge(
            "S", branching.outer_branch.step_digest,
            branching.outer_branch.source, branching.outer_branch.target,
        )] + _pac_completion(builder, row.left_completion)
        right = [builder.add_raw_edge(
            "S", branching.inner_branch.step_digest,
            branching.inner_branch.source, branching.inner_branch.target,
        )] + _pac_completion(builder, row.right_completion)
        builder.add_relation(
            f"strict:{row.identifier}", row.family.value,
            row.boundary_digest, left, right, RelationStatus.BOUNDARY_ONLY,
            None, "literal nonvariable strict-overlap cut only",
        )

    mixed_branchings = pac.raw_mixed_branchings()
    for row in atlas.mixed:
        branching = mixed_branchings[row.index]
        left = [builder.add_raw_edge(
            "S", branching.s_branch.step_digest,
            branching.s_branch.source, branching.s_branch.target,
        )] + _pac_completion(builder, row.left_completion)
        right = [builder.add_raw_edge(
            f"E:{branching.e_branch.direction.value}",
            branching.e_branch.step_digest,
            branching.e_branch.source, branching.e_branch.target,
        )] + _pac_completion(builder, row.right_completion)
        builder.add_relation(
            f"mixed:{row.identifier}", row.family.value,
            row.boundary_digest, left, right, RelationStatus.BOUNDARY_ONLY,
            None, "literal nonvariable mixed-overlap cut only",
        )

    for row in atlas.internal_e:
        left = [builder.add_raw_edge(
            f"E:{row.outer_branch.direction.value}", row.outer_branch.step_digest,
            row.outer_branch.source, row.outer_branch.target,
        )] + _pac_path_from_e(builder, row.outer_completion)
        right = [builder.add_raw_edge(
            f"E:{row.inner_branch.direction.value}", row.inner_branch.step_digest,
            row.inner_branch.source, row.inner_branch.target,
        )] + _pac_path_from_e(builder, row.inner_completion)
        builder.add_relation(
            f"internal-E:{row.index}", "internal-E/E",
            row.boundary_digest, left, right, RelationStatus.BOUNDARY_ONLY,
            None, "literal nonvariable forward-E overlap cut only",
        )

    for row in atlas.peiffer:
        builder.add_relation(
            f"peiffer:{row.index}", f"Peiffer/{row.constructor.value}",
            row.boundary_digest,
            _pac_path_from_s(builder, row.left_then_right),
            _pac_path_from_s(builder, row.right_then_left),
            RelationStatus.BOUNDARY_ONLY, None,
            "the exact symbolic sibling ADD/MUL context cut",
        )

    repaired = work72.candidate_fixture(attach_missing_cell=True)
    vertex_by_id = {row.identifier: row for row in repaired.vertices}
    edge_keys: dict[str, str] = {}
    for edge in repaired.edges:
        source = vertex_by_id[edge.source]
        target = vertex_by_id[edge.target]
        source_key = f"work72-vertex:{source.identifier}"
        target_key = f"work72-vertex:{target.identifier}"
        edge_keys[edge.identifier] = builder.add_abstract_edge(
            key=f"work72-edge:{edge.identifier}",
            kind=f"Work72:{edge.kind.value}",
            source_key=source_key, target_key=target_key,
            source_display=source.display, target_display=target.display,
            scalar_tag="Symbol('x', integer=True)",
            evidence_payload=(edge.identifier, edge.kind.value, edge.witness),
        )
    cell = repaired.cells[0]
    boundary_terms = tuple(
        (edge_keys[edge], coefficient) for edge, coefficient in cell.boundary
    )
    # add_relation accepts two positive paths; retain the signed CW column by
    # splitting its signs.  Negative coefficients move to the right route.
    left = tuple(key for key, value in boundary_terms for _ in range(max(value, 0)))
    right = tuple(key for key, value in boundary_terms for _ in range(max(-value, 0)))
    filler = atlas.bounded_fillers[0]
    builder.add_relation(
        "work72:Gamma_AZ_comm", "Work72-bounded-rewrite/equation",
        filler.boundary_digest, left, right,
        RelationStatus.ATTACHED_FILLER, filler.filler_digest,
        filler.scope,
    )

    unavailable = tuple(
        f"Peiffer-residual:{row.kind.value}:{row.residual_digest}"
        for row in atlas.peiffer_residuals
    ) + tuple(
        f"equation-action-open:{row.shell_digest}"
        for row in atlas.equation_action
    )
    pins = _pac_source_pins()
    return builder, atlas.pac_digest, pins, unavailable


def _geometric_builder() -> tuple[_OccurrenceBuilder, str, tuple[SourcePin, ...], tuple[str, ...]]:
    from . import boundary_fibration as bf
    from . import geometric_interchange as interchange
    from . import geometric_polygraph as gp

    atlas = interchange.build_geometric_square_atlas()
    if not atlas.verifies():
        raise AssertionError("the Work-93 geometric atlas failed before linearization")
    builder = _OccurrenceBuilder("G_total")

    def vertical_edge(row: object) -> str:
        if row.source.base.semantic_phi_srepr != row.target.base.semantic_phi_srepr:
            raise ArithmeticError("a certified vertical occurrence changed scalar Phi")
        key = "Mv:" + _digest((
            row.schema_digest, row.kind.value, row.site, row.inverse_site,
            row.source.digest, row.target.digest, row.guard.digest,
            row.boundary_before, row.boundary_after,
        ))
        return builder.add_abstract_edge(
            key=key, kind=f"M_v:{row.kind.value}",
            source_key=f"fibre:{row.source.digest}",
            target_key=f"fibre:{row.target.digest}",
            source_display=row.source.digest,
            target_display=row.target.digest,
            scalar_tag=row.source.base.semantic_phi_srepr,
            evidence_payload=(row.schema_digest, row.guard.digest,
                              row.boundary_before, row.boundary_after),
        )

    square = atlas.vv_peiffer[0]
    builder.add_relation(
        f"geometric:{square.identifier}", "vertical/vertical",
        square.square_digest,
        tuple(vertical_edge(row) for row in (
            square.left_route.first, square.left_route.second,
        )),
        tuple(vertical_edge(row) for row in (
            square.right_route.first, square.right_route.second,
        )),
        RelationStatus.BOUNDARY_ONLY, None,
        "one certified commuting 2->3/2->3 fixture; not occurrence-complete",
    )

    def patch_key(value: object) -> str:
        return "patch:" + _digest(value)

    for relation in atlas.equation_boundaries:
        path_keys = []
        for step in relation.round_trip.steps:
            source_scalar = sp.srepr(sp.expand(step.source_object.polynomial))
            target_scalar = sp.srepr(sp.expand(step.target_object.polynomial))
            if source_scalar != target_scalar:
                raise ArithmeticError("a structural equation changed scalar Phi")
            source_key, target_key = patch_key(step.source_object), patch_key(step.target_object)
            path_keys.append(builder.add_abstract_edge(
                key=f"Egeom:{step.identifier}",
                kind="E_geom:structural-equation",
                source_key=source_key, target_key=target_key,
                source_display=repr(step.source_object),
                target_display=repr(step.target_object),
                scalar_tag=source_scalar,
                evidence_payload=(step.identifier, step.generator_reference,
                                  step.presentation_digest,
                                  step.structural_isomorphism),
            ))
        builder.add_relation(
            f"geometric:{relation.identifier}", "equation-coherence",
            relation.boundary_digest, tuple(path_keys), (),
            RelationStatus.BOUNDARY_ONLY, None,
            "exact ground inverse roundtrip versus identity; no filler",
            identity_endpoint=patch_key(relation.source),
        )

    unavailable = tuple(
        f"{row.family.value}:{row.residual}"
        for row in atlas.census
        if row.constructed_boundary_count == 0 and not row.vacuous
    ) + (
        "all residual vertical/vertical overlaps remain unclassified",
        "the one vertical square has filler=None",
    )
    pins = _geometric_source_pins()
    return builder, atlas.total_presentation_digest, pins, unavailable


def _reconstruct_occurrence_matrices(
    vertices: tuple[VertexOccurrence, ...],
    generators: tuple[GeneratorOccurrence, ...],
    relations: tuple[RelationOccurrence, ...],
) -> tuple[IntegerMatrix, IntegerMatrix, IntegerMatrix, IntegerMatrix] | None:
    """Rebuild every incidence map from the typed occurrence records alone."""

    if (
        type(vertices) is not tuple or type(generators) is not tuple
        or type(relations) is not tuple
        or any(type(row) is not VertexOccurrence for row in vertices)
        or any(type(row) is not GeneratorOccurrence for row in generators)
        or any(type(row) is not RelationOccurrence for row in relations)
    ):
        return None
    vertex_index = {row.key: index for index, row in enumerate(vertices)}
    generator_index = {row.key: index for index, row in enumerate(generators)}
    if len(vertex_index) != len(vertices) or len(generator_index) != len(generators):
        return None

    d1_columns: list[tuple[int, ...]] = []
    for edge in generators:
        if edge.source_key not in vertex_index or edge.target_key not in vertex_index:
            return None
        column = [0] * len(vertices)
        column[vertex_index[edge.source_key]] -= edge.orientation
        column[vertex_index[edge.target_key]] += edge.orientation
        d1_columns.append(tuple(column))

    relation_columns: list[tuple[int, ...]] = []
    for relation in relations:
        column = [0] * len(generators)
        for key, coefficient in relation.boundary:
            if key not in generator_index:
                return None
            column[generator_index[key]] += coefficient
        relation_columns.append(tuple(column))

    d1 = IntegerMatrix.from_columns(len(vertices), tuple(d1_columns))
    candidate_d2 = IntegerMatrix.from_columns(
        len(generators), tuple(relation_columns),
    )
    if d1.multiply(candidate_d2) != IntegerMatrix.zero(
        len(vertices), len(relations),
    ):
        return None
    attached_indices = tuple(
        index for index, row in enumerate(relations)
        if row.status is RelationStatus.ATTACHED_FILLER
    )
    attached_d2 = IntegerMatrix.from_columns(
        len(generators),
        tuple(candidate_d2.column(index) for index in attached_indices),
    )
    attached_selector = IntegerMatrix.from_columns(
        len(relations),
        tuple(
            tuple(1 if row == relation_index else 0
                  for row in range(len(relations)))
            for relation_index in attached_indices
        ),
    )
    return d1, candidate_d2, attached_d2, attached_selector


def _matrix_data(builder: _OccurrenceBuilder) -> tuple[
    tuple[VertexOccurrence, ...], tuple[GeneratorOccurrence, ...],
    tuple[RelationOccurrence, ...], IntegerMatrix, IntegerMatrix,
]:
    vertices = tuple(sorted(builder.vertices.values()))
    generators = tuple(sorted(builder.generators.values()))
    relations = tuple(sorted(builder.relations.values()))
    reconstructed = _reconstruct_occurrence_matrices(
        vertices, generators, relations,
    )
    if reconstructed is None:
        raise ArithmeticError("a candidate parallel-path boundary is not a cycle")
    d1, d2, _, _ = reconstructed
    return vertices, generators, relations, d1, d2


@lru_cache(maxsize=2)
def _exact_occurrence_source_snapshot(
    presentation: str,
) -> tuple[
    str, tuple[SourcePin, ...], tuple[VertexOccurrence, ...],
    tuple[GeneratorOccurrence, ...], tuple[RelationOccurrence, ...],
    tuple[str, ...],
]:
    """Freeze the complete typed source cut without invoking its linearization."""

    if presentation == "P_AC":
        builder, digest, pins, unavailable = _pac_builder()
    elif presentation == "G_total":
        builder, digest, pins, unavailable = _geometric_builder()
    else:
        raise ValueError("unknown occurrence presentation")
    vertices, generators, relations, _, _ = _matrix_data(builder)
    return digest, pins, vertices, generators, relations, unavailable


def _split_presentation(
    degree: int, source_basis: tuple[str, ...], target_basis: tuple[str, ...],
    matrix: IntegerMatrix,
) -> SplitKernelCokernelPresentation:
    images = []
    for column in range(matrix.ncols):
        support = tuple(row for row in range(matrix.nrows)
                        if matrix.entries[row][column])
        if len(support) != 1 or matrix.entries[support[0]][column] != 1:
            raise ValueError("the selected Work-95 map is not a coordinate inclusion")
        images.append(support[0])
    result = SplitKernelCokernelPresentation(
        degree, CoefficientDomain.ZZ, source_basis, target_basis, matrix,
        tuple(images), (),
        tuple(key for index, key in enumerate(target_basis)
              if index not in images),
        True, True, True, True,
    )
    if not result.verifies():
        raise AssertionError("a split kernel/cokernel presentation failed replay")
    return result


def _finish_linearization(
    presentation: str, builder: _OccurrenceBuilder, presentation_digest: str,
    pins: tuple[SourcePin, ...], unavailable: tuple[str, ...],
) -> OccurrenceLinearization:
    vertices, generators, relations, d1, candidate_d2 = _matrix_data(builder)
    attached_indices = tuple(
        index for index, row in enumerate(relations)
        if row.status is RelationStatus.ATTACHED_FILLER
    )
    source_d2 = IntegerMatrix.from_columns(
        len(generators), tuple(candidate_d2.column(index) for index in attached_indices)
    )
    f2 = IntegerMatrix.from_columns(
        len(relations), tuple(
            tuple(1 if row == relation_index else 0 for row in range(len(relations)))
            for relation_index in attached_indices
        ),
    )
    source = RawCellularCut(
        f"{presentation} attached-cell cut",
        tuple(row.key for row in vertices), tuple(row.key for row in generators),
        tuple(relations[index].key for index in attached_indices),
        d1, source_d2,
        tuple(row.key for row in relations
              if row.status is RelationStatus.BOUNDARY_ONLY),
    )
    target = OccurrenceDefectPresentation(
        f"{presentation} signed occurrence-defect presentation",
        CoefficientDomain.ZZ,
        tuple(row.key for row in vertices), tuple(row.key for row in generators),
        tuple(row.key for row in relations), d1, candidate_d2,
        tuple(row.scalar_value for row in vertices),
        tuple(row.scalar_defect for row in generators), False,
    )
    f0, f1 = IntegerMatrix.identity(len(vertices)), IntegerMatrix.identity(len(generators))
    map_ = DegreewiseMap(
        f"{presentation} raw generators to signed defect occurrences",
        f0, f1, f2,
        _subtract(target.d_defect.multiply(f1), f0.multiply(source.d1)),
        _subtract(target.d_syzygy.multiply(f2), f1.multiply(source.d2)),
        True, True, True,
    )
    split_presentations = (
        _split_presentation(
            0, source.object_basis, target.potential_basis, map_.f0,
        ),
        _split_presentation(
            1, source.generator_basis, target.defect_basis, map_.f1,
        ),
        _split_presentation(
            2, source.attached_basis, target.syzygy_presentation_keys, map_.f2,
        ),
    )
    dependencies = CandidateDependencyReport(
        candidate_d2.ncols, candidate_d2.rank_over_qq,
        candidate_d2.ncols - candidate_d2.rank_over_qq,
        source_d2.ncols, source_d2.rank_over_qq,
        source_d2.ncols - source_d2.rank_over_qq,
        3, 4, False, False,
    )
    nonclaims = _occurrence_nonclaims()
    provisional = OccurrenceLinearization(
        presentation, presentation_digest, pins, _grading(), vertices,
        generators, relations, source, target, map_, split_presentations,
        dependencies,
        unavailable, nonclaims, "",
    )
    result = OccurrenceLinearization(
        provisional.presentation, provisional.presentation_digest,
        provisional.source_pins, provisional.grading, provisional.vertices,
        provisional.generators, provisional.relations,
        provisional.source_complex, provisional.defect_presentation,
        provisional.degreewise_map, provisional.split_kernel_cokernel,
        provisional.dependencies,
        provisional.unavailable_higher_shells, provisional.exact_nonclaims,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError(f"{presentation} occurrence linearization failed replay")
    return result


@lru_cache(maxsize=1)
def build_pac_occurrence_linearization() -> OccurrenceLinearization:
    return _finish_linearization("P_AC", *_pac_builder())


@lru_cache(maxsize=1)
def build_geometric_occurrence_linearization() -> OccurrenceLinearization:
    return _finish_linearization("G_total", *_geometric_builder())


@lru_cache(maxsize=1)
def build_historical_koszul_control() -> HistoricalKoszulControl:
    provisional = HistoricalKoszulControl(
        "Work69 labelled hexagon graph-cycle module",
        "Work69 minimal QQ[a,b] Koszul coordinate",
        CoefficientDomain.QQ_AB,
        (
            SourcePin(
                "apoly.kernel_gap", "apoly/kernel_gap.py",
                FROZEN_WORK83_KERNEL_SOURCE_SHA256,
                "typed Work-69 regression adapter",
            ),
            SourcePin(
                "apoly.associahedral_gap", "apoly/associahedral_gap.py",
                FROZEN_WORK69_SOURCE_SHA256,
                "polynomial-module comparison matrices",
            ),
        ),
        8, 20, 5, 1, 8, 3, 0,
        True, True, (1,), ComparisonDisposition.COMPUTED_MAP, "",
    )
    result = HistoricalKoszulControl(
        provisional.source, provisional.target, provisional.coefficient_domain,
        provisional.source_pins,
        provisional.graph_cycle_rank, provisional.raw_syzygy_rank,
        provisional.compressed_syzygy_rank, provisional.minimal_syzygy_rank,
        provisional.cycles_to_raw_rank, provisional.cycles_to_compressed_rank,
        provisional.cycles_to_minimal_rank, provisional.generator_maps_supplied,
        provisional.minimal_map_structurally_zero,
        provisional.missed_minimal_generator, provisional.disposition,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("historical Koszul positive control failed replay")
    return result


def _obstruction(
    identifier: str, source: str, target: str,
    source_domain: CoefficientDomain, target_domain: CoefficientDomain,
    first: str, additional: tuple[str, ...],
) -> TypedComparisonObstruction:
    provisional = TypedComparisonObstruction(
        identifier, source, target, source_domain, target_domain,
        first, additional, False, False,
        ComparisonDisposition.REJECTED_TYPE_MISMATCH, "",
    )
    return TypedComparisonObstruction(
        provisional.identifier, provisional.source_type,
        provisional.target_type, provisional.source_domain,
        provisional.target_domain, provisional.first_missing_map,
        provisional.additional_missing_data,
        provisional.arbitrary_zero_map_is_evidence,
        provisional.dimensions_used_as_map, provisional.disposition,
        _digest(provisional.canonical_payload),
    )


@lru_cache(maxsize=1)
def _comparison_obstructions() -> tuple[TypedComparisonObstruction, ...]:
    return (
        _obstruction(
            "pac-to-hexagon-koszul", "P_AC raw term/generator occurrences",
            "Work69 rooted labelled hexagon graph cycles and QQ[a,b] syzygies",
            CoefficientDomain.ZZ, CoefficientDomain.QQ_AB,
            "no object or generator map from raw terms to labelled triangulations",
            (
                "no coefficient specialization from arbitrary raw variables to the fixed word [1,a,b,1,1,1]",
                "no occurrence map into the 21 oriented flip coordinates",
                "no declared base change supporting a polynomial-module chain square",
            ),
        ),
        _obstruction(
            "geometric-to-local-gap", "G_total certified carrier occurrences",
            "Work83/87 four-coordinate interface-local Gap_(b,I)",
            CoefficientDomain.ZZ, CoefficientDomain.ZZ,
            "no interface-bound occurrence encoder from carrier moves to the four patch coordinates",
            (
                "Work87 excludes vertical schemas from the final horizontal gap columns",
                "the local gap basis has no image for a certified carrier state",
                "equal ranks or zero columns do not define a quotient homomorphism",
            ),
        ),
        _obstruction(
            "pac-to-geometric-higher", "P_AC occurrence linearization",
            "G_total occurrence linearization",
            CoefficientDomain.ZZ, CoefficientDomain.ZZ,
            "Work93 supplies no typed object map",
            (
                "images of every R, E, and S generator are absent",
                "generator naturality squares are absent",
                "Work94 supplies no finite-Tietze comparison homotopies",
            ),
        ),
    )


@lru_cache(maxsize=1)
def build_higher_rewrite_comparison() -> HigherRewriteComparison:
    from .squier_modulo import build_pac_work94
    from .geometric_fdt import build_geometric_work94
    pac = build_pac_occurrence_linearization()
    geometric = build_geometric_occurrence_linearization()
    control = build_historical_koszul_control()
    obstructions = _comparison_obstructions()
    pac94, geometric94 = build_pac_work94(), build_geometric_work94()
    provisional = HigherRewriteComparison(
        pac, geometric, control, obstructions,
        _work94_source_pins(),
        pac94.aggregate_digest, geometric94.aggregate_digest,
        True, True, False, False, "",
    )
    result = HigherRewriteComparison(
        provisional.pac, provisional.geometric,
        provisional.historical_control, provisional.obstructions,
        provisional.work94_source_pins,
        provisional.pac_work94_digest, provisional.geometric_work94_digest,
        provisional.work94_dispositions_open,
        provisional.finite_candidate_atlas_only,
        provisional.nonzero_koszul_comparison_claim,
        provisional.finite_four_dimensional_basis_claim,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("aggregate Work-95 higher comparison failed replay")
    return result
