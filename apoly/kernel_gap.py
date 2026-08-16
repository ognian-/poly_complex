"""Exact integral local-kernel gaps for Audit-4 Work 83.

This module is deliberately finite and presentation-parameterised.  For one
locality bound ``b`` and one *literal* outer interface ``I`` it constructs

``d_phi : Z[occurrences] -> Z[evaluation coordinates]``

and

``d_move : Z[moves] -> Z[occurrences]``.

The chain condition is checked entry by entry before the integral quotient

``ker_Z(d_phi) / im_Z(d_move)``

is formed.  Smith witnesses retain both unimodular transformations; a column
Hermite witness is retained independently.  Free and torsion classes are
reported by primitive vectors in the original occurrence basis, together
with replayable lift or no-lift witnesses.  No rational saturation or rank
surrogate is used.

The module imports Sage only inside exact matrix operations.  It is therefore
safe to import in a plain Python process, but certification requires the
frozen SageMath backend.  It is intentionally not imported by
``apoly.__init__``.

The four coordinate layers used by the historical hexagon comparison are
different enum cases.  A graph cycle can be compared with an algebraic
syzygy only through an explicitly typed map; it can never silently become an
occurrence, compressed defect, or minimal-resolution coordinate.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from hashlib import sha256
from itertools import permutations, product
import json
from math import gcd
from typing import Iterable, Sequence


__all__ = [
    "INTEGRAL_BACKEND",
    "LabelScopeKind",
    "CoordinateKind",
    "PresentationKind",
    "MoveEvidenceKind",
    "GapClassKind",
    "PatchLayer",
    "FiniteLabelScope",
    "LocalityBound",
    "InterfaceCell",
    "OuterInterface",
    "PatchCell",
    "FinitePatch",
    "FinitePermutation",
    "StabilizerCertificate",
    "OccurrenceRecord",
    "TypedBasis",
    "OccurrenceModule",
    "ExactMove",
    "PresentationParameter",
    "IntegerMatrixSnapshot",
    "TypedIntegerMap",
    "KernelPresentation",
    "SmithWitness",
    "HermiteWitness",
    "ChainConditionCertificate",
    "LiftWitness",
    "NoLiftWitness",
    "LatticeMembershipCertificate",
    "GapClass",
    "IntegralGapCertificate",
    "CandidateSchema",
    "CandidateKillWitness",
    "CandidateRanking",
    "HexagonKoszulRegression",
    "KernelGapFixturePanel",
    "KernelGapError",
    "ChainConditionError",
    "canonical_patch",
    "full_stabilizer",
    "build_occurrence_module",
    "build_kernel_presentation",
    "enumerate_all_exact",
    "certify_integral_gap",
    "rank_candidate_schemata",
    "hexagon_koszul_regression",
    "build_kernel_gap_fixture_panel",
]


INTEGRAL_BACKEND = (
    "SageMath ZZ smith_form/hermite_form; certificates replay both exact "
    "matrix equalities and every claimed unimodular transform"
)


# ---------------------------------------------------------------------------
# Frozen finite bounds, labels, interfaces, and canonical patch occurrences
# ---------------------------------------------------------------------------


class LabelScopeKind(str, Enum):
    FINITE_ATOMIC_ALPHABET = "finite-atomic-alphabet"
    CANONICAL_RENAME_ORBITS = "canonical-rename-orbits"


class CoordinateKind(str, Enum):
    ORIENTED_PATCH_OCCURRENCE = "oriented-patch-occurrence"
    RELATIVE_EVALUATION = "relative-evaluation"
    SEED_EXACT_MOVE = "seed-exact-move"
    FINAL_EXACT_MOVE = "final-exact-move"
    ALL_EXACT_MOVE = "all-exact-move"
    RAW_OCCURRENCE_SYZYGY = "raw-occurrence-syzygy"
    COMPRESSED_DEFECT_SYZYGY = "compressed-defect-syzygy"
    GRAPH_CYCLE = "graph-cycle"
    MINIMAL_RESOLUTION = "minimal-resolution"


class PresentationKind(str, Enum):
    SEED = "seed"
    FINAL = "final"
    ALL_EXACT = "all-exact"


class MoveEvidenceKind(str, Enum):
    # This tag says the seed came from a prior typed exact-local API.  The
    # stored artifact/digest is an explicit provenance seam, not a theorem
    # invented by this matrix module.
    TYPED_LOCAL_MOVE = "typed-local-move"
    # A dPhi-kernel relation proposed for later geometric realization.  It is
    # deliberately inadmissible in a seed/final KernelPresentation.
    ALGEBRAIC_CANDIDATE = "algebraic-candidate"
    EXHAUSTIVE_EXACT_RELATION = "exhaustive-exact-relation"


class GapClassKind(str, Enum):
    FREE = "free"
    TORSION = "torsion"


class PatchLayer(str, Enum):
    SEMANTIC = "semantic"
    FINE = "fine"
    INCIDENCE = "incidence"


_CONSTANT_LABELS = ("-1", "0", "1")


def _require_key(value: object, noun: str) -> str:
    if type(value) is not str or not value or value.strip() != value:
        raise ValueError(f"{noun} must be one nonempty, trim-stable string")
    return value


def _is_hex_digest(value: str) -> bool:
    return len(value) == 64 and all(character in "0123456789abcdef" for character in value)


@dataclass(frozen=True)
class FiniteLabelScope:
    """Either a literal finite alphabet or a proved finite rename orbit.

    Atom tokens have the exact spelling ``x:<nonnegative integer>``.  Under
    ``CANONICAL_RENAME_ORBITS`` they are renamed by order of first occurrence,
    which is a complete finite orbit representative for the declared support
    bound.  There is no implicit supply of fresh labels.
    """

    kind: LabelScopeKind
    atomic_tokens: tuple[str, ...] = ()
    max_orbit_atoms: int = 0

    def __post_init__(self) -> None:
        if type(self.kind) is not LabelScopeKind:
            raise TypeError("label scope needs an exact LabelScopeKind")
        if type(self.atomic_tokens) is not tuple or any(
            type(token) is not str or not token for token in self.atomic_tokens
        ):
            raise TypeError("atomic label tokens must be nonempty strings in a tuple")
        if len(set(self.atomic_tokens)) != len(self.atomic_tokens):
            raise ValueError("the finite atomic alphabet cannot repeat a token")
        if any(token in _CONSTANT_LABELS for token in self.atomic_tokens):
            raise ValueError("the constants -1,0,1 are built in, not atomic tokens")
        if any(not token.startswith("x:") or not token[2:].isdigit() for token in self.atomic_tokens):
            raise ValueError("literal atom tokens must have spelling x:<nonnegative integer>")
        if type(self.max_orbit_atoms) is not int or self.max_orbit_atoms < 0:
            raise ValueError("max_orbit_atoms must be an exact nonnegative integer")
        if self.kind is LabelScopeKind.FINITE_ATOMIC_ALPHABET:
            if self.max_orbit_atoms != 0:
                raise ValueError("a literal finite alphabet has no rename-orbit bound")
        elif self.atomic_tokens:
            raise ValueError("rename-orbit labels cannot hide an additional literal alphabet")

    @property
    def finite_tokens(self) -> tuple[str, ...]:
        if self.kind is LabelScopeKind.FINITE_ATOMIC_ALPHABET:
            return _CONSTANT_LABELS + self.atomic_tokens
        return _CONSTANT_LABELS + tuple(f"x:{index}" for index in range(self.max_orbit_atoms))

    def canonicalize(self, labels: Sequence[str]) -> tuple[str, ...]:
        if isinstance(labels, (str, bytes)):
            raise TypeError("a label word must be a finite sequence, not a string")
        values = tuple(labels)
        if any(type(token) is not str for token in values):
            raise TypeError("label tokens must be exact strings")
        if self.kind is LabelScopeKind.FINITE_ATOMIC_ALPHABET:
            if any(token not in self.finite_tokens for token in values):
                raise ValueError("a patch used a label outside the finite atomic alphabet")
            return values
        rename: dict[str, str] = {}
        answer = []
        for token in values:
            if token in _CONSTANT_LABELS:
                answer.append(token)
                continue
            if not token.startswith("x:") or not token[2:].isdigit():
                raise ValueError("rename-orbit atoms must have spelling x:<nonnegative integer>")
            if token not in rename:
                if len(rename) >= self.max_orbit_atoms:
                    raise ValueError("the patch exceeds the proved rename-orbit support")
                rename[token] = f"x:{len(rename)}"
            answer.append(rename[token])
        return tuple(answer)


@dataclass(frozen=True)
class LocalityBound:
    """All coordinates of the finite Work-83 locality cut."""

    max_changed_semantic_cells: int
    max_changed_fine_cells: int
    max_vertices: int
    max_incidences: int
    max_valence: int
    max_label_support: int
    labels: FiniteLabelScope
    coefficient_alphabet: tuple[int, ...] = (-1, 0, 1)

    def __post_init__(self) -> None:
        for name in (
            "max_changed_semantic_cells",
            "max_changed_fine_cells",
            "max_vertices",
            "max_incidences",
            "max_valence",
            "max_label_support",
        ):
            value = getattr(self, name)
            if type(value) is not int or value < 0:
                raise ValueError(f"{name} must be an exact nonnegative integer")
        if type(self.labels) is not FiniteLabelScope:
            raise TypeError("a locality bound needs an exact finite label scope")
        if (
            type(self.coefficient_alphabet) is not tuple
            or any(type(value) is not int for value in self.coefficient_alphabet)
        ):
            raise TypeError("the coefficient alphabet must contain exact integers")
        if self.coefficient_alphabet != (-1, 0, 1):
            raise ValueError("Work 83 freezes the ordered coefficient convention (-1,0,1)")
        available = (
            len(self.labels.atomic_tokens)
            if self.labels.kind is LabelScopeKind.FINITE_ATOMIC_ALPHABET
            else self.labels.max_orbit_atoms
        )
        if self.max_label_support > available:
            raise ValueError("the locality label support exceeds its finite label proof")

    @property
    def coordinates(self) -> tuple[int, ...]:
        return (
            self.max_changed_semantic_cells,
            self.max_changed_fine_cells,
            self.max_vertices,
            self.max_incidences,
            self.max_valence,
            self.max_label_support,
        )

    def leq(self, other: "LocalityBound") -> bool:
        if type(other) is not LocalityBound or self.labels.kind is not other.labels.kind:
            return False
        if self.labels.kind is LabelScopeKind.FINITE_ATOMIC_ALPHABET:
            if not set(self.labels.atomic_tokens).issubset(other.labels.atomic_tokens):
                return False
        elif self.labels.max_orbit_atoms > other.labels.max_orbit_atoms:
            return False
        return all(left <= right for left, right in zip(self.coordinates, other.coordinates))


def _permutation_sign(values: Sequence[int]) -> int:
    inversions = sum(
        values[left] > values[right]
        for left in range(len(values))
        for right in range(left + 1, len(values))
    )
    return -1 if inversions % 2 else 1


@dataclass(frozen=True, order=True)
class InterfaceCell:
    dimension: int
    vertices: tuple[int, ...]
    orientation: int

    def __post_init__(self) -> None:
        if type(self.dimension) is not int or self.dimension < 0:
            raise ValueError("an interface-cell dimension must be nonnegative")
        if type(self.vertices) is not tuple or len(self.vertices) != self.dimension + 1:
            raise ValueError("an interface cell needs dimension+1 vertices")
        if any(type(vertex) is not int or vertex < 0 for vertex in self.vertices):
            raise TypeError("interface vertices must be exact nonnegative integers")
        if len(set(self.vertices)) != len(self.vertices):
            raise ValueError("an interface cell cannot repeat a vertex")
        if tuple(sorted(self.vertices)) != self.vertices:
            raise ValueError("interface cell vertices must be stored in increasing order")
        if type(self.orientation) is not int:
            raise TypeError("interface orientations must be exact integers")
        if self.orientation not in (-1, 1):
            raise ValueError("interface orientations are exactly +/-1")

    @classmethod
    def from_oriented(cls, vertices: Sequence[int], coefficient: int = 1) -> "InterfaceCell":
        word = tuple(vertices)
        if type(coefficient) is not int:
            raise TypeError("oriented interface coefficients must be exact integers")
        if coefficient not in (-1, 1) or len(set(word)) != len(word):
            raise ValueError("an oriented interface cell needs distinct vertices and sign +/-1")
        order = tuple(sorted(range(len(word)), key=lambda index: word[index]))
        return cls(
            len(word) - 1,
            tuple(sorted(word)),
            coefficient * _permutation_sign(order),
        )


@dataclass(frozen=True)
class OuterInterface:
    """One literal, canonically indexed outer interface type ``I``."""

    key: str
    vertex_labels: tuple[str, ...]
    cells: tuple[InterfaceCell, ...]

    def __post_init__(self) -> None:
        _require_key(self.key, "outer-interface key")
        if type(self.vertex_labels) is not tuple or any(
            type(label) is not str for label in self.vertex_labels
        ):
            raise TypeError("interface labels must be an immutable string tuple")
        if type(self.cells) is not tuple or any(type(cell) is not InterfaceCell for cell in self.cells):
            raise TypeError("interface cells must be exact InterfaceCell values")
        if tuple(sorted(self.cells)) != self.cells or len(set(self.cells)) != len(self.cells):
            raise ValueError("interface cells must be distinct and canonically sorted")
        if any(vertex >= len(self.vertex_labels) for cell in self.cells for vertex in cell.vertices):
            raise ValueError("an interface cell references a missing vertex")

    @property
    def canonical_key(self) -> str:
        payload = (
            self.key,
            self.vertex_labels,
            tuple((cell.dimension, cell.vertices, cell.orientation) for cell in self.cells),
        )
        return sha256(repr(payload).encode("utf-8")).hexdigest()


@dataclass(frozen=True, order=True)
class PatchCell:
    layer: PatchLayer
    dimension: int
    vertices: tuple[int, ...]
    orientation: int

    def __post_init__(self) -> None:
        if type(self.layer) is not PatchLayer:
            raise TypeError("patch cells need an exact PatchLayer")
        if type(self.dimension) is not int or self.dimension < 0:
            raise ValueError("a patch-cell dimension must be nonnegative")
        if type(self.vertices) is not tuple or len(self.vertices) != self.dimension + 1:
            raise ValueError("a patch cell needs dimension+1 vertices")
        if any(type(vertex) is not int or vertex < 0 for vertex in self.vertices):
            raise TypeError("patch vertices must be exact nonnegative integers")
        if len(set(self.vertices)) != len(self.vertices):
            raise ValueError("a patch cell cannot repeat a vertex")
        if tuple(sorted(self.vertices)) != self.vertices:
            raise ValueError("patch cell vertices must be stored in increasing order")
        if type(self.orientation) is not int:
            raise TypeError("patch-cell orientations must be exact integers")
        if self.orientation not in (-1, 1):
            raise ValueError("patch-cell orientations are exactly +/-1")

    @classmethod
    def from_oriented(
        cls, layer: PatchLayer, vertices: Sequence[int], coefficient: int = 1
    ) -> "PatchCell":
        word = tuple(vertices)
        if type(coefficient) is not int:
            raise TypeError("oriented patch coefficients must be exact integers")
        if coefficient not in (-1, 1) or len(set(word)) != len(word):
            raise ValueError("an oriented patch cell needs distinct vertices and sign +/-1")
        order = tuple(sorted(range(len(word)), key=lambda index: word[index]))
        return cls(
            layer,
            len(word) - 1,
            tuple(sorted(word)),
            coefficient * _permutation_sign(order),
        )


def _transport_patch_cell(cell: PatchCell, images: Sequence[int]) -> PatchCell:
    mapped = tuple(images[vertex] for vertex in cell.vertices)
    order = tuple(sorted(range(len(mapped)), key=lambda index: mapped[index]))
    return PatchCell(
        cell.layer,
        cell.dimension,
        tuple(sorted(mapped)),
        cell.orientation * _permutation_sign(order),
    )


@dataclass(frozen=True)
class FinitePatch:
    boundary_vertex_count: int
    vertex_labels: tuple[str, ...]
    cells: tuple[PatchCell, ...]
    outer_interface_cells: tuple[InterfaceCell, ...] = ()
    label_scope: FiniteLabelScope | None = None

    def __post_init__(self) -> None:
        if type(self.boundary_vertex_count) is not int or not (
            0 <= self.boundary_vertex_count <= len(self.vertex_labels)
        ):
            raise ValueError("boundary_vertex_count must index a literal vertex prefix")
        if type(self.vertex_labels) is not tuple or any(
            type(label) is not str for label in self.vertex_labels
        ):
            raise TypeError("patch labels must be an immutable string tuple")
        if type(self.cells) is not tuple or any(type(cell) is not PatchCell for cell in self.cells):
            raise TypeError("patch cells must be exact PatchCell values")
        if tuple(sorted(self.cells)) != self.cells or len(set(self.cells)) != len(self.cells):
            raise ValueError("patch cells must be distinct and canonically sorted")
        if any(vertex >= len(self.vertex_labels) for cell in self.cells for vertex in cell.vertices):
            raise ValueError("a patch cell references a missing vertex")
        if type(self.outer_interface_cells) is not tuple or any(
            type(cell) is not InterfaceCell for cell in self.outer_interface_cells
        ):
            raise TypeError("literal outer-interface cells must be an InterfaceCell tuple")
        if (
            tuple(sorted(self.outer_interface_cells)) != self.outer_interface_cells
            or len(set(self.outer_interface_cells)) != len(self.outer_interface_cells)
        ):
            raise ValueError("literal outer-interface cells must be distinct and sorted")
        if any(
            vertex >= self.boundary_vertex_count
            for cell in self.outer_interface_cells
            for vertex in cell.vertices
        ):
            raise ValueError("a literal outer-interface cell leaves the boundary prefix")
        if self.label_scope is not None and type(self.label_scope) is not FiniteLabelScope:
            raise TypeError("a patch label scope must be a FiniteLabelScope when supplied")

    @property
    def signature(self) -> tuple:
        return (
            self.boundary_vertex_count,
            self.vertex_labels,
            tuple(
                (cell.layer.value, cell.dimension, cell.vertices, cell.orientation)
                for cell in self.cells
            ),
            tuple(
                (cell.dimension, cell.vertices, cell.orientation)
                for cell in self.outer_interface_cells
            ),
            None if self.label_scope is None else (
                self.label_scope.kind.value,
                self.label_scope.atomic_tokens,
                self.label_scope.max_orbit_atoms,
            ),
        )

    @property
    def atom_support(self) -> frozenset[str]:
        return frozenset(label for label in self.vertex_labels if label not in _CONSTANT_LABELS)

    @property
    def incidence_count(self) -> int:
        return sum(len(cell.vertices) for cell in self.cells)

    @property
    def max_valence(self) -> int:
        counts = [0] * len(self.vertex_labels)
        for cell in self.cells:
            for vertex in cell.vertices:
                counts[vertex] += 1
        return max(counts, default=0)


def _transport_patch(patch: FinitePatch, images: Sequence[int]) -> FinitePatch:
    if tuple(sorted(images)) != tuple(range(len(patch.vertex_labels))):
        raise ValueError("patch transport needs one full vertex permutation")
    labels = [""] * len(images)
    for source, target in enumerate(images):
        labels[target] = patch.vertex_labels[source]
    transported_labels = tuple(labels)
    if patch.label_scope is not None:
        transported_labels = patch.label_scope.canonicalize(transported_labels)
    return FinitePatch(
        patch.boundary_vertex_count,
        transported_labels,
        tuple(sorted(_transport_patch_cell(cell, images) for cell in patch.cells)),
        patch.outer_interface_cells,
        patch.label_scope,
    )


def _boundary_fixed_permutations(vertex_count: int, boundary_count: int) -> Iterable[tuple[int, ...]]:
    interior = tuple(range(boundary_count, vertex_count))
    for target in permutations(interior):
        yield tuple(range(boundary_count)) + target


def canonical_patch(
    boundary_vertex_count: int,
    vertex_labels: Sequence[str],
    cells: Sequence[PatchCell],
    labels: FiniteLabelScope,
    outer_interface_cells: Sequence[InterfaceCell] = (),
) -> FinitePatch:
    """Canonicalise a finite patch modulo interior renaming only."""

    if type(labels) is not FiniteLabelScope:
        raise TypeError("canonical patch construction needs a finite label scope")
    supplied = tuple(vertex_labels)
    normalized = labels.canonicalize(supplied)
    initial_labels = (
        supplied
        if labels.kind is LabelScopeKind.CANONICAL_RENAME_ORBITS
        else normalized
    )
    raw = FinitePatch(
        boundary_vertex_count,
        initial_labels,
        tuple(sorted(cells)),
        tuple(sorted(outer_interface_cells)),
        labels,
    )
    candidates = (
        _transport_patch(raw, images)
        for images in _boundary_fixed_permutations(len(normalized), boundary_vertex_count)
    )
    return min(candidates, key=lambda patch: patch.signature)


@dataclass(frozen=True, order=True)
class FinitePermutation:
    images: tuple[int, ...]

    def __post_init__(self) -> None:
        if type(self.images) is not tuple or any(type(value) is not int for value in self.images):
            raise TypeError("permutation images must be exact integers in a tuple")
        if tuple(sorted(self.images)) != tuple(range(len(self.images))):
            raise ValueError("permutation images must be a bijection of their finite degree")

    @classmethod
    def identity(cls, degree: int) -> "FinitePermutation":
        if type(degree) is not int or degree < 0:
            raise ValueError("permutation degree must be nonnegative")
        return cls(tuple(range(degree)))

    def compose(self, other: "FinitePermutation") -> "FinitePermutation":
        if type(other) is not FinitePermutation or len(other.images) != len(self.images):
            raise TypeError("finite permutation composition needs equal degrees")
        return FinitePermutation(tuple(self.images[other.images[index]] for index in range(len(self.images))))

    def inverse(self) -> "FinitePermutation":
        result = [0] * len(self.images)
        for source, target in enumerate(self.images):
            result[target] = source
        return FinitePermutation(tuple(result))


@dataclass(frozen=True)
class StabilizerCertificate:
    degree: int
    elements: tuple[FinitePermutation, ...]

    def __post_init__(self) -> None:
        if type(self.degree) is not int or self.degree < 0:
            raise ValueError("a stabilizer degree must be nonnegative")
        if type(self.elements) is not tuple or any(
            type(element) is not FinitePermutation for element in self.elements
        ):
            raise TypeError("stabilizer elements must be finite permutations")

    def verifies_group(self) -> bool:
        if not self.elements or any(len(element.images) != self.degree for element in self.elements):
            return False
        if tuple(sorted(set(self.elements))) != self.elements:
            return False
        values = set(self.elements)
        identity = FinitePermutation.identity(self.degree)
        return (
            identity in values
            and all(element.inverse() in values for element in values)
            and all(left.compose(right) in values for left in values for right in values)
        )

    def verifies_for(self, patch: FinitePatch) -> bool:
        if type(patch) is not FinitePatch or len(patch.vertex_labels) != self.degree:
            return False
        if not self.verifies_group():
            return False
        expected = tuple(sorted(
            FinitePermutation(images)
            for images in _boundary_fixed_permutations(self.degree, patch.boundary_vertex_count)
            if _transport_patch(patch, images) == patch
        ))
        return self.elements == expected


def full_stabilizer(patch: FinitePatch) -> StabilizerCertificate:
    if type(patch) is not FinitePatch:
        raise TypeError("stabilizer computation needs one finite patch")
    result = StabilizerCertificate(
        len(patch.vertex_labels),
        tuple(sorted(
            FinitePermutation(images)
            for images in _boundary_fixed_permutations(
                len(patch.vertex_labels), patch.boundary_vertex_count
            )
            if _transport_patch(patch, images) == patch
        )),
    )
    if not result.verifies_for(patch):
        raise AssertionError("full finite stabilizer failed replay")
    return result


@dataclass(frozen=True)
class OccurrenceRecord:
    key: str
    patch: FinitePatch
    stabilizer: StabilizerCertificate
    orientation: int = 1

    def __post_init__(self) -> None:
        _require_key(self.key, "occurrence key")
        if type(self.patch) is not FinitePatch:
            raise TypeError("an occurrence needs one exact finite patch")
        if type(self.stabilizer) is not StabilizerCertificate:
            raise TypeError("an occurrence must retain its exact stabilizer")
        if type(self.orientation) is not int:
            raise TypeError("occurrence orientations must be exact integers")
        if self.orientation not in (-1, 1):
            raise ValueError("occurrence orientations are exactly +/-1")


@dataclass(frozen=True)
class TypedBasis:
    kind: CoordinateKind
    keys: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.kind) is not CoordinateKind:
            raise TypeError("a typed basis needs an exact CoordinateKind")
        if type(self.keys) is not tuple or any(type(key) is not str or not key for key in self.keys):
            raise TypeError("basis keys must be nonempty strings in an immutable tuple")
        if len(set(self.keys)) != len(self.keys):
            raise ValueError("basis keys must be unique")

    @property
    def rank(self) -> int:
        return len(self.keys)

    def index(self, key: str) -> int:
        return self.keys.index(key)


@dataclass(frozen=True)
class OccurrenceModule:
    bound: LocalityBound
    interface: OuterInterface
    basis: TypedBasis
    occurrences: tuple[OccurrenceRecord, ...]

    def verifies(self) -> bool:
        if (
            type(self.bound) is not LocalityBound
            or type(self.interface) is not OuterInterface
            or type(self.basis) is not TypedBasis
            or self.basis.kind is not CoordinateKind.ORIENTED_PATCH_OCCURRENCE
            or type(self.occurrences) is not tuple
            or any(type(row) is not OccurrenceRecord for row in self.occurrences)
            or self.basis.keys != tuple(row.key for row in self.occurrences)
            or tuple(sorted(self.basis.keys)) != self.basis.keys
        ):
            return False
        try:
            canonical_interface_labels = self.bound.labels.canonicalize(self.interface.vertex_labels)
        except (TypeError, ValueError):
            return False
        if canonical_interface_labels != self.interface.vertex_labels:
            return False
        for row in self.occurrences:
            patch = row.patch
            if patch.label_scope != self.bound.labels:
                return False
            if patch.boundary_vertex_count != len(self.interface.vertex_labels):
                return False
            if patch.vertex_labels[:patch.boundary_vertex_count] != self.interface.vertex_labels:
                return False
            if patch.outer_interface_cells != self.interface.cells:
                return False
            try:
                rebuilt = canonical_patch(
                    patch.boundary_vertex_count,
                    patch.vertex_labels,
                    patch.cells,
                    self.bound.labels,
                    patch.outer_interface_cells,
                )
            except (TypeError, ValueError):
                return False
            if rebuilt != patch or not row.stabilizer.verifies_for(patch):
                return False
            semantic = sum(cell.layer is PatchLayer.SEMANTIC for cell in patch.cells)
            fine = sum(cell.layer is PatchLayer.FINE for cell in patch.cells)
            if (
                semantic > self.bound.max_changed_semantic_cells
                or fine > self.bound.max_changed_fine_cells
                or len(patch.vertex_labels) > self.bound.max_vertices
                or patch.incidence_count > self.bound.max_incidences
                or patch.max_valence > self.bound.max_valence
                or len(patch.atom_support) > self.bound.max_label_support
            ):
                return False
        return True

    @property
    def rank(self) -> int:
        return self.basis.rank


def build_occurrence_module(
    bound: LocalityBound,
    interface: OuterInterface,
    occurrences: Sequence[OccurrenceRecord],
) -> OccurrenceModule:
    rows = tuple(sorted(tuple(occurrences), key=lambda row: row.key))
    result = OccurrenceModule(
        bound,
        interface,
        TypedBasis(CoordinateKind.ORIENTED_PATCH_OCCURRENCE, tuple(row.key for row in rows)),
        rows,
    )
    if not result.verifies():
        raise ValueError("the finite canonical occurrence module failed exact replay")
    return result


# ---------------------------------------------------------------------------
# Immutable integer matrices and typed maps
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class IntegerMatrixSnapshot:
    nrows: int
    ncols: int
    entries: tuple[tuple[int, ...], ...]

    def __post_init__(self) -> None:
        if type(self.nrows) is not int or type(self.ncols) is not int or self.nrows < 0 or self.ncols < 0:
            raise ValueError("integer matrix dimensions must be exact nonnegative integers")
        if type(self.entries) is not tuple or len(self.entries) != self.nrows:
            raise TypeError("integer matrix entries must have exactly nrows immutable rows")
        if any(
            type(row) is not tuple
            or len(row) != self.ncols
            or any(type(value) is not int for value in row)
            for row in self.entries
        ):
            raise TypeError("integer matrix entries must be exact Python integers")

    @classmethod
    def zero(cls, nrows: int, ncols: int) -> "IntegerMatrixSnapshot":
        return cls(nrows, ncols, tuple(tuple(0 for _ in range(ncols)) for _ in range(nrows)))

    @classmethod
    def identity(cls, rank: int) -> "IntegerMatrixSnapshot":
        if type(rank) is not int or rank < 0:
            raise ValueError("identity rank must be nonnegative")
        return cls(rank, rank, tuple(
            tuple(1 if row == column else 0 for column in range(rank))
            for row in range(rank)
        ))

    @classmethod
    def from_rows(cls, rows: Sequence[Sequence[int]], ncols: int | None = None) -> "IntegerMatrixSnapshot":
        values = tuple(tuple(row) for row in rows)
        columns = ncols if ncols is not None else (len(values[0]) if values else 0)
        return cls(len(values), columns, values)

    @classmethod
    def from_sage(cls, value) -> "IntegerMatrixSnapshot":
        from sage.all import ZZ

        if any(value[row, column] not in ZZ for row in range(value.nrows()) for column in range(value.ncols())):
            raise ValueError("a nonintegral matrix cannot enter an integer snapshot")
        return cls(
            int(value.nrows()),
            int(value.ncols()),
            tuple(tuple(int(value[row, column]) for column in range(value.ncols())) for row in range(value.nrows())),
        )

    def sage_matrix(self):
        from sage.all import ZZ, matrix

        return matrix(ZZ, self.nrows, self.ncols, [value for row in self.entries for value in row])

    def transpose(self) -> "IntegerMatrixSnapshot":
        return IntegerMatrixSnapshot(
            self.ncols,
            self.nrows,
            tuple(tuple(self.entries[row][column] for row in range(self.nrows)) for column in range(self.ncols)),
        )

    def column(self, index: int) -> tuple[int, ...]:
        if type(index) is not int or not 0 <= index < self.ncols:
            raise IndexError("matrix column index out of range")
        return tuple(row[index] for row in self.entries)

    def row(self, index: int) -> tuple[int, ...]:
        return self.entries[index]

    @property
    def digest(self) -> str:
        payload = json.dumps((self.nrows, self.ncols, self.entries), separators=(",", ":"))
        return sha256(payload.encode("utf-8")).hexdigest()


def _as_snapshot(value, *, nrows: int | None = None, ncols: int | None = None) -> IntegerMatrixSnapshot:
    if type(value) is IntegerMatrixSnapshot:
        result = value
    elif hasattr(value, "nrows") and callable(value.nrows):
        result = IntegerMatrixSnapshot.from_sage(value)
    else:
        result = IntegerMatrixSnapshot.from_rows(value, ncols=ncols)
    if nrows is not None and result.nrows != nrows:
        raise ValueError("integer matrix has the wrong row count")
    if ncols is not None and result.ncols != ncols:
        raise ValueError("integer matrix has the wrong column count")
    return result


def _matmul(left: IntegerMatrixSnapshot, right: IntegerMatrixSnapshot) -> IntegerMatrixSnapshot:
    if left.ncols != right.nrows:
        raise ValueError("integer matrix multiplication has incompatible dimensions")
    return IntegerMatrixSnapshot(
        left.nrows,
        right.ncols,
        tuple(tuple(
            sum(left.entries[row][inner] * right.entries[inner][column] for inner in range(left.ncols))
            for column in range(right.ncols)
        ) for row in range(left.nrows)),
    )


def _matvec(matrix_value: IntegerMatrixSnapshot, vector_value: Sequence[int]) -> tuple[int, ...]:
    vector_tuple = tuple(vector_value)
    if len(vector_tuple) != matrix_value.ncols or any(type(value) is not int for value in vector_tuple):
        raise ValueError("integer matrix-vector multiplication has malformed input")
    return tuple(sum(row[column] * vector_tuple[column] for column in range(matrix_value.ncols)) for row in matrix_value.entries)


def _column_snapshot(nrows: int, columns: Sequence[Sequence[int]]) -> IntegerMatrixSnapshot:
    values = tuple(tuple(column) for column in columns)
    if any(len(column) != nrows or any(type(value) is not int for value in column) for column in values):
        raise ValueError("matrix columns must be exact integer vectors of the declared height")
    return IntegerMatrixSnapshot(
        nrows,
        len(values),
        tuple(tuple(values[column][row] for column in range(len(values))) for row in range(nrows)),
    )


@dataclass(frozen=True)
class TypedIntegerMap:
    source: TypedBasis
    target: TypedBasis
    matrix: IntegerMatrixSnapshot

    def verifies(self) -> bool:
        return (
            type(self.source) is TypedBasis
            and type(self.target) is TypedBasis
            and type(self.matrix) is IntegerMatrixSnapshot
            and self.matrix.nrows == self.target.rank
            and self.matrix.ncols == self.source.rank
        )


# ---------------------------------------------------------------------------
# Exact presentations and chain condition
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PresentationParameter:
    kind: PresentationKind
    name: str
    digest: str = ""

    def __post_init__(self) -> None:
        if type(self.kind) is not PresentationKind:
            raise TypeError("presentation parameter needs an exact PresentationKind")
        _require_key(self.name, "presentation name")
        if type(self.digest) is not str:
            raise TypeError("presentation digest must be a string")
        if self.kind is PresentationKind.FINAL:
            if not _is_hex_digest(self.digest):
                raise ValueError("a final presentation needs its frozen SHA-256 digest")
        elif self.digest and not _is_hex_digest(self.digest):
            raise ValueError("a supplied presentation digest must be lowercase SHA-256")

    @classmethod
    def seed(cls, name: str = "M_h^seed") -> "PresentationParameter":
        return cls(PresentationKind.SEED, name)

    @classmethod
    def all_exact(cls, name: str = "AllExact") -> "PresentationParameter":
        return cls(PresentationKind.ALL_EXACT, name)

    @classmethod
    def final(cls, name: str, digest: str) -> "PresentationParameter":
        return cls(PresentationKind.FINAL, name, digest)

    @property
    def coordinate_kind(self) -> CoordinateKind:
        return {
            PresentationKind.SEED: CoordinateKind.SEED_EXACT_MOVE,
            PresentationKind.FINAL: CoordinateKind.FINAL_EXACT_MOVE,
            PresentationKind.ALL_EXACT: CoordinateKind.ALL_EXACT_MOVE,
        }[self.kind]


@dataclass(frozen=True)
class ExactMove:
    key: str
    schema_key: str
    interface: OuterInterface
    coefficients: tuple[int, ...]
    locality: tuple[int, ...]
    source_patch_key: str
    target_patch_key: str
    inverse_schema_key: str
    evidence_kind: MoveEvidenceKind
    evidence_artifact: str
    evidence_digest: str

    def __post_init__(self) -> None:
        for value, noun in (
            (self.key, "move key"),
            (self.schema_key, "move schema key"),
            (self.source_patch_key, "move source patch key"),
            (self.target_patch_key, "move target patch key"),
            (self.inverse_schema_key, "inverse move schema key"),
        ):
            _require_key(value, noun)
        if type(self.interface) is not OuterInterface:
            raise TypeError("an exact move needs one literal outer interface")
        if type(self.coefficients) is not tuple or any(type(value) is not int for value in self.coefficients):
            raise TypeError("move coefficients must be exact integers in a tuple")
        if not self.coefficients or all(value == 0 for value in self.coefficients):
            raise ValueError("an exact move column must be nonzero")
        if type(self.locality) is not tuple or len(self.locality) != 6 or any(
            type(value) is not int or value < 0 for value in self.locality
        ):
            raise ValueError("move locality must give all six nonnegative bound coordinates")
        if type(self.evidence_kind) is not MoveEvidenceKind:
            raise TypeError("an exact move needs a typed exactness-evidence kind")
        _require_key(self.evidence_artifact, "move evidence artifact")
        if type(self.evidence_digest) is not str or not _is_hex_digest(self.evidence_digest):
            raise ValueError("move evidence needs one frozen lowercase SHA-256 digest")


@dataclass(frozen=True)
class KernelPresentation:
    bound: LocalityBound
    interface: OuterInterface
    labels: FiniteLabelScope
    occurrences: OccurrenceModule
    evaluation_basis: TypedBasis
    moves: tuple[ExactMove, ...]
    move_basis: TypedBasis
    presentation: PresentationParameter
    d_phi: IntegerMatrixSnapshot
    d_move: IntegerMatrixSnapshot

    @property
    def occurrence_basis(self) -> TypedBasis:
        return self.occurrences.basis

    @property
    def occurrence_rank(self) -> int:
        return self.occurrence_basis.rank

    @property
    def evaluation_rank(self) -> int:
        return self.evaluation_basis.rank

    @property
    def move_rank(self) -> int:
        return self.move_basis.rank

    def verifies_types(self) -> bool:
        return (
            type(self.bound) is LocalityBound
            and type(self.interface) is OuterInterface
            and self.labels == self.bound.labels
            and type(self.occurrences) is OccurrenceModule
            and self.occurrences.bound == self.bound
            and self.occurrences.interface == self.interface
            and self.occurrences.verifies()
            and type(self.evaluation_basis) is TypedBasis
            and self.evaluation_basis.kind is CoordinateKind.RELATIVE_EVALUATION
            and type(self.presentation) is PresentationParameter
            and type(self.moves) is tuple
            and all(type(move) is ExactMove for move in self.moves)
            and type(self.move_basis) is TypedBasis
            and self.move_basis.kind is self.presentation.coordinate_kind
            and self.move_basis.keys == tuple(move.key for move in self.moves)
            and len(set(self.move_basis.keys)) == len(self.move_basis.keys)
            and all(move.interface == self.interface for move in self.moves)
            and all(
                move.source_patch_key in self.occurrence_basis.keys
                and move.target_patch_key in self.occurrence_basis.keys
                for move in self.moves
            )
            and all(
                move.evidence_kind
                is (
                    MoveEvidenceKind.EXHAUSTIVE_EXACT_RELATION
                    if self.presentation.kind is PresentationKind.ALL_EXACT
                    else MoveEvidenceKind.TYPED_LOCAL_MOVE
                )
                for move in self.moves
            )
            and all(len(move.coefficients) == self.occurrence_rank for move in self.moves)
            and all(set(move.coefficients).issubset(self.bound.coefficient_alphabet) for move in self.moves)
            and all(all(left <= right for left, right in zip(move.locality, self.bound.coordinates)) for move in self.moves)
            and type(self.d_phi) is IntegerMatrixSnapshot
            and (self.d_phi.nrows, self.d_phi.ncols) == (self.evaluation_rank, self.occurrence_rank)
            and type(self.d_move) is IntegerMatrixSnapshot
            and (self.d_move.nrows, self.d_move.ncols) == (self.occurrence_rank, self.move_rank)
            and self.d_move == _column_snapshot(
                self.occurrence_rank, tuple(move.coefficients for move in self.moves)
            )
        )

    @property
    def structural_digest(self) -> str:
        payload = (
            self.bound.coordinates,
            self.labels.kind.value,
            self.labels.finite_tokens,
            self.interface.canonical_key,
            self.occurrence_basis.keys,
            tuple((row.key, row.patch.signature, row.orientation,
                   tuple(item.images for item in row.stabilizer.elements)) for row in self.occurrences.occurrences),
            self.evaluation_basis.keys,
            self.move_basis.keys,
            tuple((
                move.key,
                move.schema_key,
                move.coefficients,
                move.locality,
                move.source_patch_key,
                move.target_patch_key,
                move.inverse_schema_key,
                move.evidence_kind.value,
                move.evidence_artifact,
                move.evidence_digest,
            ) for move in self.moves),
            self.presentation.kind.value,
            self.presentation.name,
            self.presentation.digest,
            self.d_phi.entries,
            self.d_move.entries,
        )
        return sha256(repr(payload).encode("utf-8")).hexdigest()


def build_kernel_presentation(
    bound: LocalityBound,
    interface: OuterInterface,
    occurrences: OccurrenceModule,
    evaluation_keys: Sequence[str],
    d_phi,
    moves: Sequence[ExactMove],
    presentation: PresentationParameter,
) -> KernelPresentation:
    if type(occurrences) is not OccurrenceModule:
        raise TypeError("kernel presentation needs a certified occurrence module")
    if occurrences.bound != bound or occurrences.interface != interface:
        raise ValueError("occurrence module, bound, and literal interface must agree exactly")
    evaluation_basis = TypedBasis(CoordinateKind.RELATIVE_EVALUATION, tuple(evaluation_keys))
    matrix_phi = _as_snapshot(d_phi, nrows=evaluation_basis.rank, ncols=occurrences.rank)
    move_rows = tuple(moves)
    if tuple(sorted(move.key for move in move_rows)) != tuple(move.key for move in move_rows):
        raise ValueError("move occurrences must be supplied in canonical key order")
    move_basis = TypedBasis(presentation.coordinate_kind, tuple(move.key for move in move_rows))
    matrix_move = _column_snapshot(occurrences.rank, tuple(move.coefficients for move in move_rows))
    result = KernelPresentation(
        bound,
        interface,
        bound.labels,
        occurrences,
        evaluation_basis,
        move_rows,
        move_basis,
        presentation,
        matrix_phi,
        matrix_move,
    )
    if not result.verifies_types():
        raise ValueError("the typed finite kernel presentation failed replay")
    return result


@dataclass(frozen=True)
class ChainConditionCertificate:
    d_phi: IntegerMatrixSnapshot
    d_move: IntegerMatrixSnapshot
    composite: IntegerMatrixSnapshot

    @property
    def valid(self) -> bool:
        return self.composite == IntegerMatrixSnapshot.zero(self.d_phi.nrows, self.d_move.ncols)

    def verifies(self) -> bool:
        if any(
            type(value) is not IntegerMatrixSnapshot
            for value in (self.d_phi, self.d_move, self.composite)
        ):
            return False
        try:
            return self.composite == _matmul(self.d_phi, self.d_move) and self.valid
        except (TypeError, ValueError):
            return False


class KernelGapError(ValueError):
    """Fail-closed error raised before an integral gap can be advertised."""


class ChainConditionError(KernelGapError):
    """The supplied exact presentation does not satisfy dPhi*dM=0."""


# ---------------------------------------------------------------------------
# Smith/Hermite witnesses and the integral quotient
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SmithWitness:
    """A complete equality ``diagonal = left * matrix * right`` over ZZ."""

    matrix: IntegerMatrixSnapshot
    diagonal: IntegerMatrixSnapshot
    left: IntegerMatrixSnapshot
    right: IntegerMatrixSnapshot
    dependency: str = INTEGRAL_BACKEND

    @property
    def rank(self) -> int:
        return sum(
            self.diagonal.entries[index][index] != 0
            for index in range(min(self.diagonal.nrows, self.diagonal.ncols))
        )

    @property
    def nonzero_diagonal(self) -> tuple[int, ...]:
        return tuple(
            self.diagonal.entries[index][index]
            for index in range(min(self.diagonal.nrows, self.diagonal.ncols))
            if self.diagonal.entries[index][index] != 0
        )

    def verifies(self) -> bool:
        if (
            type(self.matrix) is not IntegerMatrixSnapshot
            or type(self.diagonal) is not IntegerMatrixSnapshot
            or type(self.left) is not IntegerMatrixSnapshot
            or type(self.right) is not IntegerMatrixSnapshot
            or self.dependency != INTEGRAL_BACKEND
            or (self.diagonal.nrows, self.diagonal.ncols) != (self.matrix.nrows, self.matrix.ncols)
            or (self.left.nrows, self.left.ncols) != (self.matrix.nrows, self.matrix.nrows)
            or (self.right.nrows, self.right.ncols) != (self.matrix.ncols, self.matrix.ncols)
        ):
            return False
        try:
            source = self.matrix.sage_matrix()
            diagonal = self.diagonal.sage_matrix()
            left = self.left.sage_matrix()
            right = self.right.sage_matrix()
        except (ImportError, TypeError, ValueError):
            return False
        if left * source * right != diagonal:
            return False
        if abs(int(left.det())) != 1 or abs(int(right.det())) != 1:
            return False
        width = min(self.diagonal.nrows, self.diagonal.ncols)
        values = []
        for row in range(self.diagonal.nrows):
            for column in range(self.diagonal.ncols):
                entry = self.diagonal.entries[row][column]
                if row != column and entry != 0:
                    return False
                if row == column:
                    if entry < 0:
                        return False
                    values.append(entry)
        nonzero = tuple(value for value in values if value)
        if tuple(values[:len(nonzero)]) != nonzero or any(values[len(nonzero):]):
            return False
        return all(right_value % left_value == 0 for left_value, right_value in zip(nonzero, nonzero[1:]))


def _smith_witness(value: IntegerMatrixSnapshot) -> SmithWitness:
    from sage.all import ZZ, matrix

    source = value.sage_matrix()
    diagonal, left, right = source.smith_form()
    diagonal = matrix(ZZ, diagonal)
    left = matrix(ZZ, left)
    right = matrix(ZZ, right)
    for index in range(min(diagonal.nrows(), diagonal.ncols())):
        if diagonal[index, index] < 0:
            diagonal.rescale_row(index, -1)
            left.rescale_row(index, -1)
    result = SmithWitness(
        value,
        IntegerMatrixSnapshot.from_sage(diagonal),
        IntegerMatrixSnapshot.from_sage(left),
        IntegerMatrixSnapshot.from_sage(right),
    )
    if not result.verifies():
        raise AssertionError("Sage Smith data failed exact integral replay")
    return result


@dataclass(frozen=True)
class HermiteWitness:
    """Column-Hermite equality ``hermite = matrix * right`` over ZZ.

    Sage computes row Hermite form.  We apply it to the transpose and retain
    the transposed unimodular row transformation.  This independently checks
    the same image lattice used by the quotient computation.
    """

    matrix: IntegerMatrixSnapshot
    hermite: IntegerMatrixSnapshot
    right: IntegerMatrixSnapshot
    dependency: str = INTEGRAL_BACKEND

    def verifies(self) -> bool:
        if (
            type(self.matrix) is not IntegerMatrixSnapshot
            or type(self.hermite) is not IntegerMatrixSnapshot
            or type(self.right) is not IntegerMatrixSnapshot
            or self.dependency != INTEGRAL_BACKEND
            or (self.hermite.nrows, self.hermite.ncols) != (self.matrix.nrows, self.matrix.ncols)
            or (self.right.nrows, self.right.ncols) != (self.matrix.ncols, self.matrix.ncols)
        ):
            return False
        try:
            source = self.matrix.sage_matrix()
            hermite = self.hermite.sage_matrix()
            right = self.right.sage_matrix()
        except (ImportError, TypeError, ValueError):
            return False
        if source * right != hermite or abs(int(right.det())) != 1:
            return False
        expected = source.transpose().hermite_form().transpose()
        return hermite == expected


def _column_hermite_witness(value: IntegerMatrixSnapshot) -> HermiteWitness:
    from sage.all import ZZ, matrix

    source = value.sage_matrix()
    # Sage's transformation convention is H = U * A.  Transposition gives
    # H^T = A^T * U^T, the desired column-lattice equality.
    hermite_transpose, row_change = source.transpose().hermite_form(transformation=True)
    hermite = matrix(ZZ, hermite_transpose.transpose())
    right = matrix(ZZ, row_change.transpose())
    result = HermiteWitness(
        value,
        IntegerMatrixSnapshot.from_sage(hermite),
        IntegerMatrixSnapshot.from_sage(right),
    )
    if not result.verifies():
        raise AssertionError("Sage Hermite data failed exact integral replay")
    return result


def _inverse_unimodular(value: IntegerMatrixSnapshot) -> IntegerMatrixSnapshot:
    from sage.all import ZZ, matrix

    source = value.sage_matrix()
    if source.nrows() != source.ncols() or abs(int(source.det())) != 1:
        raise ValueError("an integral inverse is requested only for a unimodular matrix")
    return IntegerMatrixSnapshot.from_sage(matrix(ZZ, source.inverse()))


def _gcd_vector(values: Sequence[int]) -> int:
    answer = 0
    for value in values:
        answer = gcd(answer, abs(value))
    return answer


@dataclass(frozen=True)
class LiftWitness:
    kernel_vector: tuple[int, ...]
    move_coefficients: tuple[int, ...]

    def verifies(self, relation_matrix: IntegerMatrixSnapshot) -> bool:
        return (
            type(relation_matrix) is IntegerMatrixSnapshot
            and type(self.kernel_vector) is tuple
            and type(self.move_coefficients) is tuple
            and all(type(value) is int for value in self.kernel_vector + self.move_coefficients)
            and len(self.kernel_vector) == relation_matrix.nrows
            and len(self.move_coefficients) == relation_matrix.ncols
            and _matvec(relation_matrix, self.move_coefficients) == self.kernel_vector
        )


@dataclass(frozen=True)
class NoLiftWitness:
    """One exact separating functional on kernel coordinates.

    ``modulus=0`` means an integral functional which annihilates the image.
    A positive modulus means every image value is zero modulo that modulus,
    while the representative has the displayed nonzero residue.
    """

    kernel_vector: tuple[int, ...]
    functional: tuple[int, ...]
    modulus: int
    residue: int

    def verifies(self, relation_matrix: IntegerMatrixSnapshot) -> bool:
        if (
            type(relation_matrix) is not IntegerMatrixSnapshot
            or type(self.kernel_vector) is not tuple
            or type(self.functional) is not tuple
            or len(self.kernel_vector) != relation_matrix.nrows
            or len(self.functional) != relation_matrix.nrows
            or any(type(value) is not int for value in self.kernel_vector + self.functional)
            or type(self.modulus) is not int
            or type(self.residue) is not int
            or self.modulus < 0
        ):
            return False
        image_values = tuple(
            sum(self.functional[row] * relation_matrix.entries[row][column] for row in range(relation_matrix.nrows))
            for column in range(relation_matrix.ncols)
        )
        representative_value = sum(
            self.functional[row] * self.kernel_vector[row]
            for row in range(relation_matrix.nrows)
        )
        if self.modulus == 0:
            return all(value == 0 for value in image_values) and representative_value == self.residue != 0
        return (
            self.modulus > 1
            and all(value % self.modulus == 0 for value in image_values)
            and representative_value % self.modulus == self.residue % self.modulus
            and self.residue % self.modulus != 0
        )


@dataclass(frozen=True)
class LatticeMembershipCertificate:
    occurrence_vector: tuple[int, ...]
    kernel_vector: tuple[int, ...]
    is_member: bool
    lift: LiftWitness | None
    no_lift: NoLiftWitness | None

    def verifies(self, gap: "IntegralGapCertificate") -> bool:
        if (
            type(gap) is not IntegralGapCertificate
            or type(self.occurrence_vector) is not tuple
            or len(self.occurrence_vector) != gap.presentation_data.occurrence_rank
            or type(self.kernel_vector) is not tuple
            or len(self.kernel_vector) != gap.kernel_rank
            or any(type(value) is not int for value in self.occurrence_vector + self.kernel_vector)
            or type(self.is_member) is not bool
            or _matvec(gap.presentation_data.d_phi, self.occurrence_vector)
            != (0,) * gap.presentation_data.evaluation_rank
            or _matvec(gap.kernel_basis, self.kernel_vector) != self.occurrence_vector
        ):
            return False
        if self.is_member:
            return (
                type(self.lift) is LiftWitness
                and self.no_lift is None
                and self.lift.kernel_vector == self.kernel_vector
                and self.lift.verifies(gap.move_in_kernel_coordinates)
            )
        return (
            self.lift is None
            and type(self.no_lift) is NoLiftWitness
            and self.no_lift.kernel_vector == self.kernel_vector
            and self.no_lift.verifies(gap.move_in_kernel_coordinates)
        )


@dataclass(frozen=True)
class GapClass:
    kind: GapClassKind
    smith_index: int
    order: int | None
    kernel_coordinates: tuple[int, ...]
    occurrence_representative: tuple[int, ...]
    primitive: bool
    no_lift: NoLiftWitness
    order_lift: LiftWitness | None

    def verifies(self, gap: "IntegralGapCertificate") -> bool:
        if (
            type(gap) is not IntegralGapCertificate
            or type(self.kind) is not GapClassKind
            or type(self.smith_index) is not int
            or not 0 <= self.smith_index < gap.kernel_rank
            or type(self.kernel_coordinates) is not tuple
            or type(self.occurrence_representative) is not tuple
            or _matvec(gap.kernel_basis, self.kernel_coordinates) != self.occurrence_representative
            or type(self.primitive) is not bool
            or self.primitive != (_gcd_vector(self.occurrence_representative) == 1)
            or not self.primitive
            or type(self.no_lift) is not NoLiftWitness
            or self.no_lift.kernel_vector != self.kernel_coordinates
            or not self.no_lift.verifies(gap.move_in_kernel_coordinates)
        ):
            return False
        diagonal = gap.relation_smith.nonzero_diagonal
        if self.kind is GapClassKind.TORSION:
            if (
                type(self.order) is not int
                or self.order <= 1
                or self.smith_index >= len(diagonal)
                or diagonal[self.smith_index] != self.order
                or self.no_lift.modulus != self.order
                or type(self.order_lift) is not LiftWitness
            ):
                return False
            multiple = tuple(self.order * value for value in self.kernel_coordinates)
            return self.order_lift.kernel_vector == multiple and self.order_lift.verifies(
                gap.move_in_kernel_coordinates
            )
        return (
            self.order is None
            and self.smith_index >= gap.relation_smith.rank
            and self.no_lift.modulus == 0
            and self.order_lift is None
        )


@dataclass(frozen=True)
class IntegralGapCertificate:
    presentation_data: KernelPresentation
    chain_condition: ChainConditionCertificate
    evaluation_smith: SmithWitness
    kernel_basis: IntegerMatrixSnapshot
    move_in_kernel_coordinates: IntegerMatrixSnapshot
    relation_smith: SmithWitness
    relation_hermite: HermiteWitness
    free_classes: tuple[GapClass, ...]
    torsion_classes: tuple[GapClass, ...]

    # Compact aliases used by the functor/tower layer.
    @property
    def bound(self) -> LocalityBound:
        return self.presentation_data.bound

    @property
    def interface(self) -> OuterInterface:
        return self.presentation_data.interface

    @property
    def labels(self) -> FiniteLabelScope:
        return self.presentation_data.labels

    @property
    def occurrences(self) -> OccurrenceModule:
        return self.presentation_data.occurrences

    @property
    def occurrence_basis(self) -> TypedBasis:
        return self.presentation_data.occurrence_basis

    @property
    def evaluation_basis(self) -> TypedBasis:
        return self.presentation_data.evaluation_basis

    @property
    def moves(self) -> tuple[ExactMove, ...]:
        return self.presentation_data.moves

    @property
    def move_basis(self) -> TypedBasis:
        return self.presentation_data.move_basis

    @property
    def presentation(self) -> PresentationParameter:
        return self.presentation_data.presentation

    @property
    def d_phi(self) -> IntegerMatrixSnapshot:
        return self.presentation_data.d_phi

    @property
    def d_move(self) -> IntegerMatrixSnapshot:
        return self.presentation_data.d_move

    @property
    def move_kernel_coordinates(self) -> IntegerMatrixSnapshot:
        return self.move_in_kernel_coordinates

    @property
    def kernel_rank(self) -> int:
        return self.kernel_basis.ncols

    @property
    def free_rank(self) -> int:
        return len(self.free_classes)

    @property
    def torsion_invariants(self) -> tuple[int, ...]:
        return tuple(row.order for row in self.torsion_classes if row.order is not None)

    @property
    def basis_independent_signature(self) -> tuple[int, tuple[int, ...]]:
        return (self.free_rank, self.torsion_invariants)

    def verifies(self) -> bool:
        presentation = self.presentation_data
        if (
            type(presentation) is not KernelPresentation
            or not presentation.verifies_types()
            or type(self.chain_condition) is not ChainConditionCertificate
            or self.chain_condition.d_phi != presentation.d_phi
            or self.chain_condition.d_move != presentation.d_move
            or not self.chain_condition.verifies()
            or type(self.evaluation_smith) is not SmithWitness
            or self.evaluation_smith.matrix != presentation.d_phi
            or not self.evaluation_smith.verifies()
            or type(self.kernel_basis) is not IntegerMatrixSnapshot
            or (self.kernel_basis.nrows, self.kernel_basis.ncols)
            != (presentation.occurrence_rank, presentation.occurrence_rank - self.evaluation_smith.rank)
            or _matmul(presentation.d_phi, self.kernel_basis)
            != IntegerMatrixSnapshot.zero(presentation.evaluation_rank, self.kernel_basis.ncols)
            or type(self.move_in_kernel_coordinates) is not IntegerMatrixSnapshot
            or (self.move_in_kernel_coordinates.nrows, self.move_in_kernel_coordinates.ncols)
            != (self.kernel_basis.ncols, presentation.move_rank)
            or _matmul(self.kernel_basis, self.move_in_kernel_coordinates) != presentation.d_move
            or type(self.relation_smith) is not SmithWitness
            or self.relation_smith.matrix != self.move_in_kernel_coordinates
            or not self.relation_smith.verifies()
            or type(self.relation_hermite) is not HermiteWitness
            or self.relation_hermite.matrix != self.move_in_kernel_coordinates
            or not self.relation_hermite.verifies()
            or type(self.free_classes) is not tuple
            or type(self.torsion_classes) is not tuple
            or any(type(row) is not GapClass for row in self.free_classes + self.torsion_classes)
            or any(row.kind is not GapClassKind.FREE for row in self.free_classes)
            or any(row.kind is not GapClassKind.TORSION for row in self.torsion_classes)
            or not all(row.verifies(self) for row in self.free_classes + self.torsion_classes)
        ):
            return False
        expected_free = self.kernel_rank - self.relation_smith.rank
        expected_torsion = tuple(value for value in self.relation_smith.nonzero_diagonal if value > 1)
        if self.free_rank != expected_free or self.torsion_invariants != expected_torsion:
            return False
        # The Smith-derived kernel is not merely independent: it is a direct
        # summand of the occurrence lattice because it consists of columns of
        # one retained unimodular matrix.
        right = self.evaluation_smith.right
        expected = IntegerMatrixSnapshot(
            right.nrows,
            self.kernel_rank,
            tuple(tuple(row[column] for column in range(self.evaluation_smith.rank, right.ncols)) for row in right.entries),
        )
        if self.kernel_basis != expected:
            return False
        rebuilt_free, rebuilt_torsion = _gap_classes(
            self.kernel_basis, self.move_in_kernel_coordinates, self.relation_smith
        )
        return self.free_classes == rebuilt_free and self.torsion_classes == rebuilt_torsion

    def certify_membership(self, occurrence_vector: Sequence[int]) -> LatticeMembershipCertificate:
        values = tuple(occurrence_vector)
        if len(values) != self.presentation_data.occurrence_rank or any(type(value) is not int for value in values):
            raise ValueError("membership needs one exact vector in the occurrence basis")
        if _matvec(self.d_phi, values) != (0,) * self.presentation_data.evaluation_rank:
            raise ValueError("the requested vector is not in ker_Z(dPhi)")
        evaluation_right_inverse = _inverse_unimodular(self.evaluation_smith.right)
        smith_coordinates = _matvec(evaluation_right_inverse, values)
        if any(smith_coordinates[index] != 0 for index in range(self.evaluation_smith.rank)):
            raise AssertionError("a kernel vector acquired a nonkernel Smith coordinate")
        kernel_vector = tuple(smith_coordinates[self.evaluation_smith.rank:])
        transformed = _matvec(self.relation_smith.left, kernel_vector)
        diagonal = self.relation_smith.nonzero_diagonal
        obstruction: NoLiftWitness | None = None
        for index, divisor in enumerate(diagonal):
            if transformed[index] % divisor:
                obstruction = NoLiftWitness(
                    kernel_vector,
                    self.relation_smith.left.row(index),
                    divisor,
                    transformed[index] % divisor,
                )
                break
        if obstruction is None:
            for index in range(self.relation_smith.rank, self.kernel_rank):
                if transformed[index] != 0:
                    obstruction = NoLiftWitness(
                        kernel_vector,
                        self.relation_smith.left.row(index),
                        0,
                        transformed[index],
                    )
                    break
        if obstruction is not None:
            result = LatticeMembershipCertificate(values, kernel_vector, False, None, obstruction)
        else:
            smith_source = [0] * self.presentation_data.move_rank
            for index, divisor in enumerate(diagonal):
                smith_source[index] = transformed[index] // divisor
            move_coefficients = _matvec(self.relation_smith.right, smith_source)
            lift = LiftWitness(kernel_vector, move_coefficients)
            result = LatticeMembershipCertificate(values, kernel_vector, True, lift, None)
        if not result.verifies(self):
            raise AssertionError("integral lattice membership certificate failed replay")
        return result


def _gap_classes(
    kernel_basis: IntegerMatrixSnapshot,
    relation: IntegerMatrixSnapshot,
    smith: SmithWitness,
) -> tuple[tuple[GapClass, ...], tuple[GapClass, ...]]:
    left_inverse = _inverse_unimodular(smith.left)
    diagonal = smith.nonzero_diagonal
    torsion = []
    free = []
    for index in range(relation.nrows):
        standard = tuple(1 if row == index else 0 for row in range(relation.nrows))
        kernel_vector = _matvec(left_inverse, standard)
        occurrence = _matvec(kernel_basis, kernel_vector)
        functional = smith.left.row(index)
        if index < smith.rank:
            order = diagonal[index]
            if order == 1:
                continue
            no_lift = NoLiftWitness(kernel_vector, functional, order, 1)
            smith_source = tuple(1 if column == index else 0 for column in range(relation.ncols))
            move_coefficients = _matvec(smith.right, smith_source)
            order_lift = LiftWitness(tuple(order * value for value in kernel_vector), move_coefficients)
            torsion.append(GapClass(
                GapClassKind.TORSION,
                index,
                order,
                kernel_vector,
                occurrence,
                _gcd_vector(occurrence) == 1,
                no_lift,
                order_lift,
            ))
        else:
            no_lift = NoLiftWitness(kernel_vector, functional, 0, 1)
            free.append(GapClass(
                GapClassKind.FREE,
                index,
                None,
                kernel_vector,
                occurrence,
                _gcd_vector(occurrence) == 1,
                no_lift,
                None,
            ))
    return tuple(free), tuple(torsion)


def certify_integral_gap(presentation: KernelPresentation) -> IntegralGapCertificate:
    """Compute and replay ``ker_Z(dPhi)/im_Z(dM)`` exactly.

    The first matrix multiplication is deliberately performed before any
    Smith or Hermite request.  A failed chain condition therefore cannot be
    hidden by coincident ranks or invariant-factor profiles.
    """

    if type(presentation) is not KernelPresentation or not presentation.verifies_types():
        raise KernelGapError("integral gap certification needs one valid typed presentation")
    composite = _matmul(presentation.d_phi, presentation.d_move)
    chain = ChainConditionCertificate(presentation.d_phi, presentation.d_move, composite)
    if not chain.verifies():
        raise ChainConditionError("dPhi*dM is nonzero; quotient formation refused")
    evaluation_smith = _smith_witness(presentation.d_phi)
    right = evaluation_smith.right
    kernel_rank = presentation.occurrence_rank - evaluation_smith.rank
    kernel_basis = IntegerMatrixSnapshot(
        right.nrows,
        kernel_rank,
        tuple(tuple(row[column] for column in range(evaluation_smith.rank, right.ncols)) for row in right.entries),
    )
    right_inverse = _inverse_unimodular(right)
    all_coordinates = _matmul(right_inverse, presentation.d_move)
    if any(
        all_coordinates.entries[row][column] != 0
        for row in range(evaluation_smith.rank)
        for column in range(all_coordinates.ncols)
    ):
        raise ChainConditionError("a move has nonzero coordinates outside the integral kernel")
    relation = IntegerMatrixSnapshot(
        kernel_rank,
        all_coordinates.ncols,
        tuple(all_coordinates.entries[row] for row in range(evaluation_smith.rank, all_coordinates.nrows)),
    )
    if _matmul(kernel_basis, relation) != presentation.d_move:
        raise AssertionError("integral move lifts do not reconstruct dMove")
    relation_smith = _smith_witness(relation)
    relation_hermite = _column_hermite_witness(relation)
    free_classes, torsion_classes = _gap_classes(kernel_basis, relation, relation_smith)
    result = IntegralGapCertificate(
        presentation,
        chain,
        evaluation_smith,
        kernel_basis,
        relation,
        relation_smith,
        relation_hermite,
        free_classes,
        torsion_classes,
    )
    if not result.verifies():
        raise AssertionError("integral local-kernel gap failed exact replay")
    return result


# ---------------------------------------------------------------------------
# AllExact enumeration and primitive-class candidate ranking
# ---------------------------------------------------------------------------


def _oriented_relation(vector_value: Sequence[int]) -> tuple[int, ...]:
    values = tuple(vector_value)
    first = next((value for value in values if value), 0)
    return tuple(-value for value in values) if first < 0 else values


def _relation_token(values: Sequence[int]) -> str:
    return ".".join({-1: "m", 0: "z", 1: "p"}[value] for value in values)


def enumerate_all_exact(presentation: KernelPresentation) -> KernelPresentation:
    """Enumerate every nonzero ``{-1,0,1}`` relation for this exact ``(b,I)``.

    Opposite columns generate the same subgroup and are represented by the
    unique orientation whose first nonzero coefficient is ``+1``.  The
    enumeration has no hidden cutoff: it examines all ``3^n`` vectors for the
    finite occurrence rank ``n`` and either completes or is interrupted by
    the caller.  This is ``AllExact_(b,I)`` for the frozen coefficient
    convention, not a claim about relations with arbitrary coefficients or a
    larger locality bound.
    """

    if type(presentation) is not KernelPresentation or not presentation.verifies_types():
        raise TypeError("AllExact enumeration needs one valid typed presentation")
    exact = set()
    for values in product(presentation.bound.coefficient_alphabet, repeat=presentation.occurrence_rank):
        if all(value == 0 for value in values):
            continue
        if _matvec(presentation.d_phi, values) == (0,) * presentation.evaluation_rank:
            exact.add(_oriented_relation(values))
    columns = tuple(sorted(exact))
    support_keys = presentation.occurrence_basis.keys
    evidence_payload = (
        presentation.bound.coordinates,
        presentation.interface.canonical_key,
        presentation.d_phi.entries,
        columns,
    )
    evidence_digest = sha256(repr(evidence_payload).encode("utf-8")).hexdigest()
    moves = []
    for index, coefficients in enumerate(columns):
        support = tuple(position for position, value in enumerate(coefficients) if value)
        source = support_keys[support[0]]
        target = support_keys[support[-1]]
        token = _relation_token(coefficients)
        moves.append(ExactMove(
            f"all-exact:{index:06d}:{token}",
            "all-exact-bounded-relation",
            presentation.interface,
            coefficients,
            presentation.bound.coordinates,
            source,
            target,
            "all-exact-bounded-relation",
            MoveEvidenceKind.EXHAUSTIVE_EXACT_RELATION,
            "apoly.kernel_gap.enumerate_all_exact",
            evidence_digest,
        ))
    return build_kernel_presentation(
        presentation.bound,
        presentation.interface,
        presentation.occurrences,
        presentation.evaluation_basis.keys,
        presentation.d_phi,
        tuple(moves),
        PresentationParameter.all_exact(
            f"AllExact[{presentation.interface.key};{presentation.bound.coordinates}]"
        ),
    )


@dataclass(frozen=True)
class CandidateSchema:
    key: str
    moves: tuple[ExactMove, ...]
    locality: tuple[int, ...]

    def __post_init__(self) -> None:
        _require_key(self.key, "candidate schema key")
        if type(self.moves) is not tuple or not self.moves or any(type(move) is not ExactMove for move in self.moves):
            raise TypeError("a candidate schema needs a nonempty tuple of exact moves")
        if len(set(move.key for move in self.moves)) != len(self.moves):
            raise ValueError("a candidate schema cannot repeat a move key")
        if type(self.locality) is not tuple or len(self.locality) != 6 or any(
            type(value) is not int or value < 0 for value in self.locality
        ):
            raise ValueError("candidate locality must give all six bound coordinates")
        exact_locality = tuple(max(move.locality[index] for move in self.moves) for index in range(6))
        if self.locality != exact_locality:
            raise ValueError("candidate locality must equal the componentwise maximum of its moves")


@dataclass(frozen=True)
class CandidateKillWitness:
    class_key: str
    occurrence_representative: tuple[int, ...]
    kernel_coordinates: tuple[int, ...]
    lift: LiftWitness

    def verifies(
        self,
        seed_class: GapClass,
        augmented_relation: IntegerMatrixSnapshot,
    ) -> bool:
        return (
            type(seed_class) is GapClass
            and type(augmented_relation) is IntegerMatrixSnapshot
            and type(self.class_key) is str
            and self.class_key == _class_key(seed_class)
            and self.occurrence_representative == seed_class.occurrence_representative
            and self.kernel_coordinates == seed_class.kernel_coordinates
            and type(self.lift) is LiftWitness
            and self.lift.kernel_vector == self.kernel_coordinates
            and self.lift.verifies(augmented_relation)
        )


@dataclass(frozen=True)
class CandidateRanking:
    schema_key: str
    killed_class_keys: tuple[str, ...]
    kill_witnesses: tuple[CandidateKillWitness, ...]
    killed_free: int
    killed_torsion: int
    locality: tuple[int, ...]
    resulting_signature: tuple[int, tuple[int, ...]]
    augmented_relation: IntegerMatrixSnapshot
    relation_smith: SmithWitness
    relation_hermite: HermiteWitness

    @property
    def augmented_relation_digest(self) -> str:
        return self.augmented_relation.digest

    @property
    def augmented_presentation_digest(self) -> str:
        """Compatibility alias: this hashes only the ranked relation matrix."""

        return self.augmented_relation_digest

    @property
    def score(self) -> tuple:
        # Larger kill count is better; a smaller locality vector breaks ties.
        return (
            -(self.killed_free + self.killed_torsion),
            -self.killed_free,
            -self.killed_torsion,
            self.locality,
            self.schema_key,
        )

    def verifies_against(
        self,
        seed: IntegralGapCertificate,
        schema: CandidateSchema,
    ) -> bool:
        if (
            type(seed) is not IntegralGapCertificate
            or not seed.verifies()
            or type(schema) is not CandidateSchema
            or self.schema_key != schema.key
            or self.locality != schema.locality
            or type(self.killed_class_keys) is not tuple
            or any(type(key) is not str for key in self.killed_class_keys)
            or type(self.kill_witnesses) is not tuple
            or any(type(row) is not CandidateKillWitness for row in self.kill_witnesses)
            or type(self.killed_free) is not int
            or type(self.killed_torsion) is not int
            or self.killed_free < 0
            or self.killed_torsion < 0
            or type(self.resulting_signature) is not tuple
            or any(
                move.interface != seed.interface
                or move.evidence_kind is not MoveEvidenceKind.ALGEBRAIC_CANDIDATE
                or len(move.coefficients) != seed.presentation_data.occurrence_rank
                or not set(move.coefficients).issubset(seed.bound.coefficient_alphabet)
                or move.source_patch_key not in seed.occurrence_basis.keys
                or move.target_patch_key not in seed.occurrence_basis.keys
                or not all(left <= right for left, right in zip(move.locality, seed.bound.coordinates))
                for move in schema.moves
            )
            or not all(left <= right for left, right in zip(schema.locality, seed.bound.coordinates))
            or type(self.augmented_relation) is not IntegerMatrixSnapshot
            or type(self.relation_smith) is not SmithWitness
            or self.relation_smith.matrix != self.augmented_relation
            or not self.relation_smith.verifies()
            or type(self.relation_hermite) is not HermiteWitness
            or self.relation_hermite.matrix != self.augmented_relation
            or not self.relation_hermite.verifies()
        ):
            return False
        try:
            candidate_kernel_columns = tuple(
                _kernel_coordinates_for_occurrence(seed, move.coefficients)
                for move in schema.moves
            )
        except (TypeError, ValueError):
            return False
        expected_relation = _column_snapshot(
            seed.kernel_rank,
            tuple(seed.move_in_kernel_coordinates.column(index)
                  for index in range(seed.move_in_kernel_coordinates.ncols))
            + candidate_kernel_columns,
        )
        if self.augmented_relation != expected_relation:
            return False
        expected_signature = (
            expected_relation.nrows - self.relation_smith.rank,
            tuple(value for value in self.relation_smith.nonzero_diagonal if value > 1),
        )
        if self.resulting_signature != expected_signature:
            return False
        seed_classes = seed.free_classes + seed.torsion_classes
        expected_witnesses = []
        for row in seed_classes:
            lift, _ = _relation_membership_witness(
                expected_relation, self.relation_smith, row.kernel_coordinates
            )
            if lift is not None:
                expected_witnesses.append(CandidateKillWitness(
                    _class_key(row),
                    row.occurrence_representative,
                    row.kernel_coordinates,
                    lift,
                ))
        expected_witnesses_tuple = tuple(expected_witnesses)
        expected_keys = tuple(row.class_key for row in expected_witnesses_tuple)
        class_by_key = {_class_key(row): row for row in seed_classes}
        return (
            self.kill_witnesses == expected_witnesses_tuple
            and self.killed_class_keys == expected_keys
            and all(
                witness.class_key in class_by_key
                and witness.verifies(class_by_key[witness.class_key], expected_relation)
                for witness in self.kill_witnesses
            )
            and self.killed_free
            == sum(key in expected_keys for key in map(_class_key, seed.free_classes))
            and self.killed_torsion
            == sum(key in expected_keys for key in map(_class_key, seed.torsion_classes))
        )


def _class_key(row: GapClass) -> str:
    suffix = "free" if row.order is None else f"torsion-{row.order}"
    return f"smith-{row.smith_index}:{suffix}"


def _kernel_coordinates_for_occurrence(
    gap: IntegralGapCertificate,
    occurrence_vector: Sequence[int],
) -> tuple[int, ...]:
    values = tuple(occurrence_vector)
    if len(values) != gap.presentation_data.occurrence_rank or any(type(value) is not int for value in values):
        raise ValueError("an occurrence relation has malformed integer coordinates")
    if _matvec(gap.d_phi, values) != (0,) * gap.presentation_data.evaluation_rank:
        raise ValueError("a candidate column is not an exact relative-evaluation relation")
    inverse = _inverse_unimodular(gap.evaluation_smith.right)
    coordinates = _matvec(inverse, values)
    if any(coordinates[index] for index in range(gap.evaluation_smith.rank)):
        raise AssertionError("an exact occurrence relation left the Smith kernel")
    return tuple(coordinates[gap.evaluation_smith.rank:])


def _relation_membership_witness(
    relation: IntegerMatrixSnapshot,
    smith: SmithWitness,
    kernel_vector: Sequence[int],
) -> tuple[LiftWitness | None, NoLiftWitness | None]:
    values = tuple(kernel_vector)
    if len(values) != relation.nrows or any(type(value) is not int for value in values):
        raise ValueError("relation membership needs exact kernel coordinates")
    transformed = _matvec(smith.left, values)
    diagonal = smith.nonzero_diagonal
    for index, divisor in enumerate(diagonal):
        if transformed[index] % divisor:
            no_lift = NoLiftWitness(values, smith.left.row(index), divisor, transformed[index] % divisor)
            if not no_lift.verifies(relation):
                raise AssertionError("candidate modular no-lift failed replay")
            return None, no_lift
    for index in range(smith.rank, relation.nrows):
        if transformed[index] != 0:
            no_lift = NoLiftWitness(values, smith.left.row(index), 0, transformed[index])
            if not no_lift.verifies(relation):
                raise AssertionError("candidate free no-lift failed replay")
            return None, no_lift
    smith_source = [0] * relation.ncols
    for index, divisor in enumerate(diagonal):
        smith_source[index] = transformed[index] // divisor
    lift = LiftWitness(values, _matvec(smith.right, smith_source))
    if not lift.verifies(relation):
        raise AssertionError("candidate integral lift failed replay")
    return lift, None


def rank_candidate_schemata(
    seed: IntegralGapCertificate,
    candidates: Sequence[CandidateSchema],
) -> tuple[CandidateRanking, ...]:
    """Rank candidates by certified primitive seed-gap classes they kill."""

    if type(seed) is not IntegralGapCertificate or not seed.verifies():
        raise TypeError("candidate ranking needs one replayable seed gap")
    if seed.presentation.kind is not PresentationKind.SEED:
        raise ValueError("candidate discovery is ranked against M_h^seed only")
    candidate_rows = tuple(candidates)
    if any(type(row) is not CandidateSchema for row in candidate_rows):
        raise TypeError("candidate rows must be exact CandidateSchema values")
    if len(set(row.key for row in candidate_rows)) != len(candidate_rows):
        raise ValueError("candidate schema keys must be unique")
    original_classes = seed.free_classes + seed.torsion_classes
    rankings = []
    for schema in candidate_rows:
        if any(move.interface != seed.interface for move in schema.moves):
            raise ValueError("a candidate cannot mix outer interfaces")
        if any(move.evidence_kind is not MoveEvidenceKind.ALGEBRAIC_CANDIDATE for move in schema.moves):
            raise ValueError("candidate schemata need explicit algebraic-candidate evidence")
        if any(
            len(move.coefficients) != seed.presentation_data.occurrence_rank
            or not set(move.coefficients).issubset(seed.bound.coefficient_alphabet)
            for move in schema.moves
        ):
            raise ValueError("candidate columns must obey the frozen {-1,0,1} occurrence convention")
        if any(
            move.source_patch_key not in seed.occurrence_basis.keys
            or move.target_patch_key not in seed.occurrence_basis.keys
            for move in schema.moves
        ):
            raise ValueError("candidate source and target patch keys must lie in the occurrence atlas")
        if any(not all(left <= right for left, right in zip(move.locality, seed.bound.coordinates)) for move in schema.moves):
            raise ValueError("a candidate move exceeds the declared finite bound")
        if not all(left <= right for left, right in zip(schema.locality, seed.bound.coordinates)):
            raise ValueError("a candidate schema exceeds the declared finite bound")
        if set(move.key for move in seed.moves) & set(move.key for move in schema.moves):
            raise ValueError("a candidate collides with an existing seed move key")
        candidate_kernel_columns = tuple(
            _kernel_coordinates_for_occurrence(seed, move.coefficients)
            for move in schema.moves
        )
        augmented_relation = _column_snapshot(
            seed.kernel_rank,
            tuple(seed.move_in_kernel_coordinates.column(index)
                  for index in range(seed.move_in_kernel_coordinates.ncols))
            + candidate_kernel_columns,
        )
        relation_smith = _smith_witness(augmented_relation)
        relation_hermite = _column_hermite_witness(augmented_relation)
        witnesses = []
        for row in original_classes:
            lift, _ = _relation_membership_witness(
                augmented_relation, relation_smith, row.kernel_coordinates
            )
            if lift is not None:
                witnesses.append(CandidateKillWitness(
                    _class_key(row),
                    row.occurrence_representative,
                    row.kernel_coordinates,
                    lift,
                ))
        witness_rows = tuple(witnesses)
        killed = tuple(row.class_key for row in witness_rows)
        killed_set = set(killed)
        result = CandidateRanking(
            schema.key,
            killed,
            witness_rows,
            sum(_class_key(row) in killed_set for row in seed.free_classes),
            sum(_class_key(row) in killed_set for row in seed.torsion_classes),
            schema.locality,
            (
                augmented_relation.nrows - relation_smith.rank,
                tuple(value for value in relation_smith.nonzero_diagonal if value > 1),
            ),
            augmented_relation,
            relation_smith,
            relation_hermite,
        )
        if not result.verifies_against(seed, schema):
            raise AssertionError("candidate ranking failed integral witness replay")
        rankings.append(result)
    return tuple(sorted(rankings, key=lambda row: row.score))


# ---------------------------------------------------------------------------
# Historical hexagon regression with hard coordinate-type separation
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class HexagonKoszulRegression:
    graph_cycles: TypedBasis
    raw_occurrence_syzygies: TypedBasis
    compressed_defect_syzygies: TypedBasis
    minimal_resolution: TypedBasis
    cycles_to_raw: TypedIntegerMap
    cycles_to_compressed: TypedIntegerMap
    compressed_to_minimal: TypedIntegerMap
    cycles_to_minimal: TypedIntegerMap
    missed_koszul_representative: tuple[int, ...]
    missed_koszul_no_lift: NoLiftWitness
    triangulation_count: int = 14
    flip_count: int = 21
    facet_count: int = 9

    def verifies(self) -> bool:
        try:
            from .associahedral_gap import build_associahedral_gap

            historical = build_associahedral_gap()
            expected_matrices = (
                IntegerMatrixSnapshot.from_sage(historical.cycles_to_raw.matrix),
                IntegerMatrixSnapshot.from_sage(historical.cycles_to_six.matrix),
                IntegerMatrixSnapshot.from_sage(historical.defect.six_to_minimal_syzygy),
                IntegerMatrixSnapshot.from_sage(historical.cycles_to_minimal.matrix),
            )
        except (ImportError, ArithmeticError, TypeError, ValueError):
            return False
        if (
            self.graph_cycles != TypedBasis(
                CoordinateKind.GRAPH_CYCLE,
                tuple(f"hex-cycle-{index}" for index in range(8)),
            )
            or self.raw_occurrence_syzygies != TypedBasis(
                CoordinateKind.RAW_OCCURRENCE_SYZYGY,
                tuple(f"hex-raw-syzygy-{index}" for index in range(20)),
            )
            or self.compressed_defect_syzygies != TypedBasis(
                CoordinateKind.COMPRESSED_DEFECT_SYZYGY,
                tuple(f"hex-compressed-syzygy-{index}" for index in range(5)),
            )
            or self.minimal_resolution != TypedBasis(
                CoordinateKind.MINIMAL_RESOLUTION,
                ("hex-minimal-koszul",),
            )
            or any(
                type(value) is not TypedIntegerMap or not value.verifies()
                for value in (
                    self.cycles_to_raw,
                    self.cycles_to_compressed,
                    self.compressed_to_minimal,
                    self.cycles_to_minimal,
                )
            )
            or self.cycles_to_raw.source != self.graph_cycles
            or self.cycles_to_raw.target != self.raw_occurrence_syzygies
            or self.cycles_to_compressed.source != self.graph_cycles
            or self.cycles_to_compressed.target != self.compressed_defect_syzygies
            or self.compressed_to_minimal.source != self.compressed_defect_syzygies
            or self.compressed_to_minimal.target != self.minimal_resolution
            or self.cycles_to_minimal.source != self.graph_cycles
            or self.cycles_to_minimal.target != self.minimal_resolution
            or tuple(value.matrix for value in (
                self.cycles_to_raw,
                self.cycles_to_compressed,
                self.compressed_to_minimal,
                self.cycles_to_minimal,
            )) != expected_matrices
            or _matmul(self.compressed_to_minimal.matrix, self.cycles_to_compressed.matrix)
            != self.cycles_to_minimal.matrix
            or self.cycles_to_minimal.matrix
            != IntegerMatrixSnapshot.zero(self.minimal_resolution.rank, self.graph_cycles.rank)
            or self.missed_koszul_representative != (1,)
            or not self.missed_koszul_no_lift.verifies(self.cycles_to_minimal.matrix)
            or (self.triangulation_count, self.flip_count, self.facet_count) != (14, 21, 9)
        ):
            return False
        return (
            self.missed_koszul_no_lift.kernel_vector == self.missed_koszul_representative
            and _smith_witness(self.cycles_to_raw.matrix).rank == 8
            and _smith_witness(self.cycles_to_compressed.matrix).rank == 3
            and _smith_witness(self.cycles_to_minimal.matrix).rank == 0
        )


def hexagon_koszul_regression() -> HexagonKoszulRegression:
    """Transport the exact Work-69 missed-Koszul fixture, without analogy."""

    from .associahedral_gap import build_associahedral_gap

    historical = build_associahedral_gap()
    graph = TypedBasis(CoordinateKind.GRAPH_CYCLE, tuple(f"hex-cycle-{index}" for index in range(8)))
    raw = TypedBasis(
        CoordinateKind.RAW_OCCURRENCE_SYZYGY,
        tuple(f"hex-raw-syzygy-{index}" for index in range(20)),
    )
    compressed = TypedBasis(
        CoordinateKind.COMPRESSED_DEFECT_SYZYGY,
        tuple(f"hex-compressed-syzygy-{index}" for index in range(5)),
    )
    minimal = TypedBasis(CoordinateKind.MINIMAL_RESOLUTION, ("hex-minimal-koszul",))
    cycle_raw_matrix = IntegerMatrixSnapshot.from_sage(historical.cycles_to_raw.matrix)
    cycle_compressed_matrix = IntegerMatrixSnapshot.from_sage(historical.cycles_to_six.matrix)
    compressed_minimal_matrix = IntegerMatrixSnapshot.from_sage(
        historical.defect.six_to_minimal_syzygy
    )
    cycle_minimal_matrix = IntegerMatrixSnapshot.from_sage(historical.cycles_to_minimal.matrix)
    result = HexagonKoszulRegression(
        graph,
        raw,
        compressed,
        minimal,
        TypedIntegerMap(graph, raw, cycle_raw_matrix),
        TypedIntegerMap(graph, compressed, cycle_compressed_matrix),
        TypedIntegerMap(compressed, minimal, compressed_minimal_matrix),
        TypedIntegerMap(graph, minimal, cycle_minimal_matrix),
        (1,),
        NoLiftWitness((1,), (1,), 0, 1),
    )
    if not result.verifies():
        raise AssertionError("the Work-69 missed-Koszul regression failed replay")
    return result


# ---------------------------------------------------------------------------
# A nontrivial finite (b,I) atlas used by the experiment and tower layer
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class KernelGapFixturePanel:
    bounds: tuple[LocalityBound, ...]
    primary_interface: OuterInterface
    foreign_interface: OuterInterface
    seed_presentations: tuple[KernelPresentation, ...]
    seed_gaps: tuple[IntegralGapCertificate, ...]
    all_exact_presentations: tuple[KernelPresentation, ...]
    all_exact_gaps: tuple[IntegralGapCertificate, ...]
    candidates: tuple[CandidateSchema, ...]
    rankings: tuple[CandidateRanking, ...]

    def verifies(self) -> bool:
        expected_labels = FiniteLabelScope(
            LabelScopeKind.FINITE_ATOMIC_ALPHABET, ("x:0",)
        )
        expected_bounds = (
            LocalityBound(1, 1, 3, 3, 1, 1, expected_labels),
            LocalityBound(2, 2, 4, 6, 2, 1, expected_labels),
            LocalityBound(3, 3, 5, 9, 3, 1, expected_labels),
        )
        expected_primary = OuterInterface(
            "fixture-I-positive",
            ("1",),
            (InterfaceCell.from_oriented((0,), 1),),
        )
        expected_foreign = OuterInterface(
            "fixture-I-negative",
            ("1",),
            (InterfaceCell.from_oriented((0,), -1),),
        )
        expected_phi = IntegerMatrixSnapshot.from_rows(((-1, -1, 0, 0),))
        expected_move = _column_snapshot(
            4, ((-1, 1, -1, 0), (-1, 1, 1, 0))
        )
        if (
            type(self.bounds) is not tuple
            or self.bounds != expected_bounds
            or not self.bounds[0].leq(self.bounds[1])
            or not self.bounds[1].leq(self.bounds[2])
            or self.primary_interface != expected_primary
            or self.foreign_interface != expected_foreign
            or len(self.seed_presentations) != 3
            or len(self.seed_gaps) != 3
            or len(self.all_exact_presentations) != 3
            or len(self.all_exact_gaps) != 3
            or any(type(row) is not KernelPresentation for row in self.seed_presentations + self.all_exact_presentations)
            or any(type(row) is not IntegralGapCertificate for row in self.seed_gaps + self.all_exact_gaps)
            or any(not row.verifies_types() for row in self.seed_presentations + self.all_exact_presentations)
            or any(not row.verifies() for row in self.seed_gaps + self.all_exact_gaps)
            or any(row.presentation.kind is not PresentationKind.SEED for row in self.seed_presentations)
            or any(row.presentation.kind is not PresentationKind.ALL_EXACT for row in self.all_exact_presentations)
            or any(row.interface != self.primary_interface for row in self.seed_gaps + self.all_exact_gaps)
            or any(row.basis_independent_signature != (1, (2,)) for row in self.seed_gaps)
            or any(row.basis_independent_signature != (0, ()) for row in self.all_exact_gaps)
            or tuple(len(row.moves) for row in self.all_exact_presentations) != (13, 13, 13)
            or type(self.candidates) is not tuple
            or type(self.rankings) is not tuple
            or len(self.candidates) != 3
            or len(self.rankings) != 3
            or any(type(row) is not CandidateSchema for row in self.candidates)
            or any(type(row) is not CandidateRanking for row in self.rankings)
        ):
            return False
        seed_columns = ((-1, 1, -1, 0), (-1, 1, 1, 0))
        seed_evidence = _evidence_digest("fixture-typed-seed", seed_columns)
        for index in range(3):
            seed_presentation = self.seed_presentations[index]
            seed_gap = self.seed_gaps[index]
            all_presentation = self.all_exact_presentations[index]
            all_gap = self.all_exact_gaps[index]
            expected_occurrences = _fixture_occurrences(
                expected_bounds[index], expected_primary
            )
            expected_moves = tuple(ExactMove(
                f"seed:parity-{letter}",
                f"fixture-parity-{letter}",
                expected_primary,
                coefficients,
                expected_bounds[0].coordinates,
                "occ:0",
                "occ:1",
                f"fixture-parity-{letter}-inverse",
                MoveEvidenceKind.TYPED_LOCAL_MOVE,
                "work-83.fixture.typed-seed",
                seed_evidence,
            ) for letter, coefficients in zip(("a", "b"), seed_columns))
            expected_seed = build_kernel_presentation(
                expected_bounds[index],
                expected_primary,
                expected_occurrences,
                ("fixture-relative-value",),
                expected_phi,
                expected_moves,
                PresentationParameter.seed("fixture-seed-tower"),
            )
            if (
                seed_presentation != expected_seed
                or seed_presentation.bound != self.bounds[index]
                or seed_gap.presentation_data != seed_presentation
                or all_presentation.bound != self.bounds[index]
                or all_gap.presentation_data != all_presentation
                or seed_presentation.d_phi != expected_phi
                or seed_presentation.d_move != expected_move
                or seed_presentation.presentation != PresentationParameter.seed("fixture-seed-tower")
                or all_presentation != enumerate_all_exact(seed_presentation)
            ):
                return False
        expected_candidate_columns = {
            "candidate:kill-free": ((0, 0, 0, 1),),
            "candidate:kill-torsion": ((0, 0, 1, 0),),
            "candidate:kill-both": ((0, 0, 0, 1), (0, 0, 1, 0)),
        }
        expected_candidate_rows = []
        for schema_key, columns in expected_candidate_columns.items():
            digest = _evidence_digest(schema_key, columns)
            moves = tuple(ExactMove(
                f"{schema_key}:move-{move_index}",
                schema_key,
                expected_primary,
                coefficients,
                expected_bounds[0].coordinates,
                "occ:0",
                "occ:3" if coefficients[-1] else "occ:2",
                f"{schema_key}:inverse-{move_index}",
                MoveEvidenceKind.ALGEBRAIC_CANDIDATE,
                "work-83.fixture.candidate",
                digest,
            ) for move_index, coefficients in enumerate(columns))
            expected_candidate_rows.append(CandidateSchema(
                schema_key, moves, expected_bounds[0].coordinates
            ))
        if self.candidates != tuple(sorted(expected_candidate_rows, key=lambda row: row.key)):
            return False
        if self.rankings != rank_candidate_schemata(self.seed_gaps[0], self.candidates):
            return False
        names = tuple(row.schema_key for row in self.rankings)
        return (
            names[0] == "candidate:kill-both"
            and self.rankings[0].killed_free == 1
            and self.rankings[0].killed_torsion == 1
            and {row.schema_key for row in self.rankings[1:]}
            == {"candidate:kill-free", "candidate:kill-torsion"}
            and all(
                row.killed_free + row.killed_torsion == 1
                for row in self.rankings[1:]
            )
        )


def _fixture_occurrences(
    bound: LocalityBound, interface: OuterInterface
) -> OccurrenceModule:
    cell_rows = (
        (PatchCell.from_oriented(PatchLayer.SEMANTIC, (0, 1)),),
        (PatchCell.from_oriented(PatchLayer.SEMANTIC, (0, 2)),),
        (PatchCell.from_oriented(PatchLayer.SEMANTIC, (0, 1, 2)),),
        (PatchCell.from_oriented(PatchLayer.FINE, (0, 1, 2)),),
    )
    records = []
    for index, cells in enumerate(cell_rows):
        patch = canonical_patch(
            1,
            ("1", "x:0", "0"),
            cells,
            bound.labels,
            interface.cells,
        )
        records.append(OccurrenceRecord(
            f"occ:{index}", patch, full_stabilizer(patch), 1
        ))
    return build_occurrence_module(bound, interface, tuple(records))


def _evidence_digest(name: str, columns: Sequence[Sequence[int]]) -> str:
    return sha256(repr((name, tuple(tuple(row) for row in columns))).encode("utf-8")).hexdigest()


def build_kernel_gap_fixture_panel() -> KernelGapFixturePanel:
    """Build the declared three-bound exact atlas for Work 83.

    This is an algebraic regression atlas, not evidence that its deliberately
    tiny self-contained schemata are the later geometric ``M_h^seed`` or
    final ``M_h``.  Work 87 must rerun this same API with the frozen geometric
    presentation.

    The semantic patch atlas has four canonical occurrences with literal
    oriented boundary, a finite one-atom alphabet, and fully enumerated
    stabilizers.  Its relative evaluation row is ``(-1,-1,0,0)``.  The two
    seed relations

    ``(-1,1,-1,0)`` and ``(-1,1,1,0)``

    span an index-two sublattice in the first two kernel directions and leave
    the fourth occurrence free.  Thus every seed gap is ``Z + Z/2`` even
    though rational rank sees only the free summand.  The bounded AllExact
    enumeration has all thirteen oriented nonzero ``{-1,0,1}`` relations and
    kills the complete integral gap.
    """

    labels = FiniteLabelScope(LabelScopeKind.FINITE_ATOMIC_ALPHABET, ("x:0",))
    bounds = (
        LocalityBound(1, 1, 3, 3, 1, 1, labels),
        LocalityBound(2, 2, 4, 6, 2, 1, labels),
        LocalityBound(3, 3, 5, 9, 3, 1, labels),
    )
    primary = OuterInterface(
        "fixture-I-positive",
        ("1",),
        (InterfaceCell.from_oriented((0,), 1),),
    )
    foreign = OuterInterface(
        "fixture-I-negative",
        ("1",),
        (InterfaceCell.from_oriented((0,), -1),),
    )
    seed_columns = ((-1, 1, -1, 0), (-1, 1, 1, 0))
    seed_evidence = _evidence_digest("fixture-typed-seed", seed_columns)
    seed_presentations = []
    seed_gaps = []
    all_presentations = []
    all_gaps = []
    for index, bound in enumerate(bounds):
        occurrences = _fixture_occurrences(bound, primary)
        seed_moves = tuple(ExactMove(
            f"seed:parity-{letter}",
            f"fixture-parity-{letter}",
            primary,
            coefficients,
            bounds[0].coordinates,
            "occ:0",
            "occ:1",
            f"fixture-parity-{letter}-inverse",
            MoveEvidenceKind.TYPED_LOCAL_MOVE,
            "work-83.fixture.typed-seed",
            seed_evidence,
        ) for letter, coefficients in zip(("a", "b"), seed_columns))
        seed_presentation = build_kernel_presentation(
            bound,
            primary,
            occurrences,
            ("fixture-relative-value",),
            ((-1, -1, 0, 0),),
            seed_moves,
            PresentationParameter.seed("fixture-seed-tower"),
        )
        seed_gap = certify_integral_gap(seed_presentation)
        all_presentation = enumerate_all_exact(seed_presentation)
        all_gap = certify_integral_gap(all_presentation)
        seed_presentations.append(seed_presentation)
        seed_gaps.append(seed_gap)
        all_presentations.append(all_presentation)
        all_gaps.append(all_gap)

    candidate_columns = {
        "candidate:kill-free": ((0, 0, 0, 1),),
        "candidate:kill-torsion": ((0, 0, 1, 0),),
        "candidate:kill-both": ((0, 0, 0, 1), (0, 0, 1, 0)),
    }
    candidate_rows = []
    for schema_key, columns in candidate_columns.items():
        digest = _evidence_digest(schema_key, columns)
        moves = tuple(ExactMove(
            f"{schema_key}:move-{move_index}",
            schema_key,
            primary,
            coefficients,
            bounds[0].coordinates,
            "occ:0",
            "occ:3" if coefficients[-1] else "occ:2",
            f"{schema_key}:inverse-{move_index}",
            MoveEvidenceKind.ALGEBRAIC_CANDIDATE,
            "work-83.fixture.candidate",
            digest,
        ) for move_index, coefficients in enumerate(columns))
        candidate_rows.append(CandidateSchema(schema_key, moves, bounds[0].coordinates))
    candidates = tuple(sorted(candidate_rows, key=lambda row: row.key))
    rankings = rank_candidate_schemata(seed_gaps[0], candidates)
    result = KernelGapFixturePanel(
        bounds,
        primary,
        foreign,
        tuple(seed_presentations),
        tuple(seed_gaps),
        tuple(all_presentations),
        tuple(all_gaps),
        candidates,
        rankings,
    )
    if not result.verifies():
        raise AssertionError("the declared finite Work-83 (b,I) atlas failed replay")
    return result
