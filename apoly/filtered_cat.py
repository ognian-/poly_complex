"""Filtered categorification on one explicitly named finite move category.

Work 59 deliberately uses a small category.  Its objects are the fourteen
triangulations of the labelled convex hexagon ``[1,a,b,1,1,1]`` and its only
nonidentity generating arrows are the two zero-defect flip occurrences

``T7 <-> T12`` and ``T8 <-> T13``.

No other arithmetic, braid, geometric, Pachner, or rewrite move is silently
added.  In particular, a balanced path whose *total* defect vanishes is not a
generator unless each of its occurrences is one of the two named flips.

For an object ``K`` the filtered integral complex is the direct sum of

* the Work-46 coefficientwise cancellation complex of ``Phi(K)``;
* the reduced Work-49/50 ``U_(4,3)`` natural three-complex; and
* the reduced Work-53 hexagon face/coherence complex.

The last two summands are split-exact over ``ZZ``.  They retain their literal
occurrence bases and have literal coordinate source maps into every object.
The bicomplex has the coefficient differential horizontally and the two
occurrence differentials vertically.  The filtration of a cell of source
degree ``q`` is

``semantic_height(K) + (0, 1, 2, 2)[q]``.

Here ``semantic_height`` is the exhaustive shortest-path metric from ``T0``
in the full 21-edge Work-53 graph, assigning cost zero to the two named
zero-defect occurrences and cost one to every nonzero occurrence.  It is
therefore constant on every component of the named move category, without
being an arbitrary component number.  It has heights ``0`` and ``3`` at the
equal-``Phi`` objects ``T0`` and ``T9``.  Their filtered homology is thus a
strict separator across two declared components.

The module requires Sage only when the occurrence sources are constructed.
It is intentionally not imported by :mod:`apoly.__init__`.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from functools import lru_cache
import heapq
from typing import Hashable, Mapping, Sequence

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form as _sympy_smith_normal_form

from .certification import (
    ChainMap,
    IntegralChainComplex,
    compose_chain_maps,
    identity_chain_map,
    permute_chain_basis,
    stabilize_canceling_pair,
    verify_chain_homotopy,
)
from .secondary import flip_graph, triangulation_value


__all__ = [
    "EXCLUDED_MOVE_FAMILIES",
    "DefectOccurrence",
    "HexagonObject",
    "NamedMorphism",
    "MoveGenerator",
    "NamedMoveCategory",
    "FilteredComplex",
    "FilteredChainMap",
    "FilteredIsomorphism",
    "FilteredRetraction",
    "IntegralSourceProfile",
    "OccurrenceSource",
    "SourceEmbedding",
    "CoefficientData",
    "BicomplexCertificate",
    "SpectralPage",
    "SpectralSequenceReport",
    "FilteredObject",
    "FilteredMoveCertificate",
    "EqualPhiSeparator",
    "FilteredFunctor",
    "build_named_move_category",
    "rewrite_coherence_source",
    "defect_coherence_source",
    "defect_tietze_retraction",
    "build_filtered_object",
    "build_filtered_functor",
    "source_embedding",
    "coefficient_pair_retraction",
    "tietze_object_retraction",
    "permutation_covariance",
    "sign_gauge_covariance",
    "reverse_filtration",
    "field_rank_comparison",
]


EXCLUDED_MOVE_FAMILIES = (
    "nonzero-defect arithmetic flips",
    "balanced multi-flip paths",
    "braid moves",
    "stellar insertions and collapses",
    "other geometric carrier moves",
    "Pachner moves",
    "Work-49 rewrite moves between hexagon objects",
)

_LABEL_EXPONENTS = (
    (0, 0),  # vertex 0: 1
    (1, 0),  # vertex 1: a
    (0, 1),  # vertex 2: b
    (0, 0),  # vertices 3,4,5: 1
    (0, 0),
    (0, 0),
)
_SOURCE_FILTRATION = {0: 0, 1: 1, 2: 2, 3: 2}


def _immutable(value) -> sp.ImmutableMatrix:
    return sp.ImmutableMatrix(value)


def _zero(rows: int, columns: int) -> sp.ImmutableMatrix:
    return sp.ImmutableMatrix.zeros(int(rows), int(columns))


def _eye(rank: int) -> sp.ImmutableMatrix:
    return sp.ImmutableMatrix.eye(int(rank))


def _sage_to_sympy(value) -> sp.ImmutableMatrix:
    """Convert an integral Sage matrix without passing through strings."""

    return sp.ImmutableMatrix(
        int(value.nrows()), int(value.ncols()), [int(entry) for entry in value.list()]
    )


def _matrix_nonzero_positions(value: sp.ImmutableMatrix):
    return value.todok().keys()


def _copy_block(target: sp.MutableDenseMatrix, block, row: int, column: int) -> None:
    block = sp.Matrix(block)
    if block.rows and block.cols:
        target[row:row + block.rows, column:column + block.cols] = block


def _canonical_relation(row: Sequence) -> tuple[int, ...]:
    values = tuple(int(entry) for entry in row)
    first = next((entry for entry in values if entry), 0)
    if first < 0:
        values = tuple(-entry for entry in values)
    return values


def _validate_index(value, *, size: int, field_name: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{field_name} must be an integer")
    if value < 0 or value >= size:
        raise ValueError(f"{field_name} is outside 0..{size - 1}")
    return value


def _triangle_grade(triangle: Sequence[int]) -> tuple[int, int]:
    frozen = tuple(triangle)
    if (len(frozen) != 3 or any(type(vertex) is not int
                                or vertex < 0 or vertex >= 6
                                for vertex in frozen)
            or len(set(frozen)) != 3):
        raise ValueError("a coefficient face must be a hexagon triangle")
    return tuple(
        sum(_LABEL_EXPONENTS[vertex][coordinate] for vertex in frozen)
        for coordinate in (0, 1)
    )


def _flip_face_bijection(
    source_triangles: Sequence[tuple[int, int, int]],
    target_triangles: Sequence[tuple[int, int, int]],
    quadrilateral: Sequence[int],
) -> tuple[tuple[tuple[int, int, int], tuple[int, int, int]], ...]:
    """Return the literal face bijection carried by one zero-defect flip.

    Common faces are fixed.  The two removed faces and two inserted faces are
    paired in grade/lexicographic order, and the pairing is accepted only when
    the complete multigrade multisets agree.  Thus equality of aggregate
    polynomials alone cannot manufacture a coefficient-row map.
    """

    source = tuple(tuple(triangle) for triangle in source_triangles)
    target = tuple(tuple(triangle) for triangle in target_triangles)
    quad = tuple(quadrilateral)
    if (len(source) != 4 or len(set(source)) != 4
            or len(target) != 4 or len(set(target)) != 4
            or len(quad) != 4 or len(set(quad)) != 4):
        raise ValueError("a hexagon flip needs four distinct faces/vertices")
    common = set(source) & set(target)
    removed = set(source) - common
    inserted = set(target) - common
    if len(common) != 2 or len(removed) != 2 or len(inserted) != 2:
        raise ValueError("the occurrence endpoints do not differ by one flip")
    if (set().union(*(set(face) for face in removed)) != set(quad)
            or set().union(*(set(face) for face in inserted)) != set(quad)):
        raise ValueError("the changed faces do not triangulate the quadrilateral")
    removed_by_grade: dict[tuple[int, int], list[tuple[int, int, int]]] = {}
    inserted_by_grade: dict[tuple[int, int], list[tuple[int, int, int]]] = {}
    for face in removed:
        removed_by_grade.setdefault(_triangle_grade(face), []).append(face)
    for face in inserted:
        inserted_by_grade.setdefault(_triangle_grade(face), []).append(face)
    if {grade: len(faces) for grade, faces in removed_by_grade.items()} != {
            grade: len(faces) for grade, faces in inserted_by_grade.items()}:
        raise ArithmeticError(
            "a zero aggregate defect has no occurrence-level face matching"
        )
    mapping = {face: face for face in common}
    for grade in sorted(removed_by_grade):
        for old, new in zip(
                sorted(removed_by_grade[grade]), sorted(inserted_by_grade[grade])):
            mapping[old] = new
    if set(mapping) != set(source) or set(mapping.values()) != set(target):
        raise ArithmeticError("the flip face correspondence is not bijective")
    return tuple((face, mapping[face]) for face in sorted(source))


def _semantic_metric(
    occurrences: Sequence["DefectOccurrence"], vertex_count: int,
) -> tuple[tuple[int, ...], tuple[tuple[tuple[int, int, int], ...], ...]]:
    """Compute the deterministic exhaustive 0/1 metric and its paths."""

    adjacency: dict[int, list[tuple[int, int, int]]] = {
        index: [] for index in range(vertex_count)
    }
    for occurrence in occurrences:
        cost = 0 if occurrence.is_zero else 1
        adjacency[occurrence.source].append(
            (occurrence.target, cost, occurrence.index)
        )
        adjacency[occurrence.target].append(
            (occurrence.source, cost, occurrence.index)
        )
    infinity = 10 ** 9
    heights = [infinity] * vertex_count
    paths: list[tuple[tuple[int, int, int], ...] | None] = [None] * vertex_count
    heights[0] = 0
    paths[0] = ()
    heap: list[tuple[int, tuple[tuple[int, int, int], ...], int]] = [(0, (), 0)]
    while heap:
        height, path, source = heapq.heappop(heap)
        if height != heights[source] or path != paths[source]:
            continue
        for target, cost, occurrence in sorted(
                adjacency[source], key=lambda item: (item[2], item[0])):
            candidate_height = height + cost
            candidate_path = path + ((occurrence, source, target),)
            if (candidate_height < heights[target]
                    or (candidate_height == heights[target]
                        and (paths[target] is None
                             or candidate_path < paths[target]))):
                heights[target] = candidate_height
                paths[target] = candidate_path
                heapq.heappush(heap, (candidate_height, candidate_path, target))
    if infinity in heights or any(path is None for path in paths):
        raise ArithmeticError("the full Work-53 occurrence graph disconnected")
    return tuple(map(int, heights)), tuple(tuple(path or ()) for path in paths)


# ---------------------------------------------------------------------------
# The exact finite move category
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DefectOccurrence:
    """One oriented occurrence in the fixed Work-53 flip graph."""

    index: int
    source: int
    target: int
    quadrilateral: tuple[int, int, int, int]
    defect: sp.Expr

    @property
    def is_zero(self) -> bool:
        return sp.expand(self.defect) == 0


@dataclass(frozen=True)
class HexagonObject:
    """One of the fourteen fully labelled triangulation presentations."""

    index: int
    triangles: tuple[tuple[int, int, int], ...]
    phi: sp.Expr
    component: int
    semantic_height: int
    height_path: tuple[tuple[int, int, int], ...]


@dataclass(frozen=True)
class NamedMorphism:
    """A morphism of the finite thin groupoid."""

    name: str
    source: int
    target: int
    generator_word: tuple[str, ...]


@dataclass(frozen=True)
class MoveGenerator:
    """One directed named generator and its literal inverse name."""

    name: str
    source: int
    target: int
    occurrence: int
    inverse_name: str
    face_bijection: tuple[
        tuple[tuple[int, int, int], tuple[int, int, int]], ...
    ]


@dataclass(frozen=True)
class NamedMoveCategory:
    """The 14-object groupoid generated only by occurrences 14 and 15."""

    objects: tuple[HexagonObject, ...]
    occurrences: tuple[DefectOccurrence, ...]
    generators: tuple[MoveGenerator, ...]
    morphisms: tuple[NamedMorphism, ...]
    components: tuple[tuple[int, ...], ...]
    base_object: int
    excluded_move_families: tuple[str, ...] = EXCLUDED_MOVE_FAMILIES
    _morphism_index: Mapping[tuple[int, int], NamedMorphism] = field(
        default_factory=dict, repr=False, compare=False
    )

    def morphism(self, source: int, target: int) -> NamedMorphism:
        source = _validate_index(source, size=len(self.objects), field_name="source")
        target = _validate_index(target, size=len(self.objects), field_name="target")
        try:
            return self._morphism_index[(source, target)]
        except KeyError as exc:
            raise ValueError(
                "the requested arrow is outside the named zero-defect category"
            ) from exc

    def component_of(self, index: int) -> tuple[int, ...]:
        index = _validate_index(index, size=len(self.objects), field_name="object")
        return self.components[self.objects[index].component]

    def compose(
        self, after: NamedMorphism, before: NamedMorphism,
    ) -> NamedMorphism:
        """Compose two explicitly present arrows in the thin groupoid."""

        if not isinstance(after, NamedMorphism) or not isinstance(
                before, NamedMorphism):
            raise TypeError("composition requires two named morphisms")
        for value in (after, before):
            canonical = self.morphism(value.source, value.target)
            if value != canonical:
                raise ValueError("a composed morphism is not a category record")
        if before.target != after.source:
            raise ValueError("the named morphisms are not composable")
        return self.morphism(before.source, after.target)

    def verifies(self) -> bool:
        try:
            graph = flip_graph(6)
            a, b = sp.symbols("a b")
            labels = (
                sp.Integer(1), a, b, sp.Integer(1), sp.Integer(1), sp.Integer(1)
            )
            potentials = tuple(
                sp.expand(triangulation_value(triangulation, labels))
                for triangulation in graph["triangulations"]
            )
            expected_occurrences = tuple(
                DefectOccurrence(
                    index,
                    int(source),
                    int(target),
                    tuple(map(int, quadrilateral)),
                    sp.expand(potentials[source] - potentials[target]),
                )
                for index, (source, target, quadrilateral)
                in enumerate(graph["edges"])
            )
            expected_components = (
                (0,), (1,), (2,), (3,), (4,), (5,), (6,),
                (7, 12), (8, 13), (9,), (10,), (11,),
            )
            component_of = {
                vertex: component
                for component, vertices in enumerate(expected_components)
                for vertex in vertices
            }
            heights, paths = _semantic_metric(expected_occurrences, 14)
            expected_objects = tuple(
                HexagonObject(
                    index,
                    tuple(tuple(map(int, triangle))
                          for triangle in graph["triangulations"][index]),
                    potentials[index],
                    component_of[index],
                    heights[index],
                    paths[index],
                )
                for index in range(14)
            )
            expected_generators: list[MoveGenerator] = []
            for occurrence in expected_occurrences[14:16]:
                correspondence = _flip_face_bijection(
                    expected_objects[occurrence.source].triangles,
                    expected_objects[occurrence.target].triangles,
                    occurrence.quadrilateral,
                )
                forward = f"z{occurrence.index}"
                inverse = f"z{occurrence.index}_inv"
                expected_generators.extend((
                    MoveGenerator(
                        forward, occurrence.source, occurrence.target,
                        occurrence.index, inverse, correspondence,
                    ),
                    MoveGenerator(
                        inverse, occurrence.target, occurrence.source,
                        occurrence.index, forward,
                        tuple((target, source)
                              for source, target in correspondence),
                    ),
                ))
            generator_by_endpoints = {
                (generator.source, generator.target): generator
                for generator in expected_generators
            }
            expected_morphisms: list[NamedMorphism] = []
            for component in expected_components:
                for source in component:
                    for target in component:
                        if source == target:
                            expected_morphisms.append(NamedMorphism(
                                f"id_T{source}", source, target, ()
                            ))
                        else:
                            generator = generator_by_endpoints[(source, target)]
                            expected_morphisms.append(NamedMorphism(
                                generator.name, source, target, (generator.name,)
                            ))
            expected_index = {
                (item.source, item.target): item for item in expected_morphisms
            }
            if not (
                self.objects == expected_objects
                and self.occurrences == expected_occurrences
                and self.generators == tuple(expected_generators)
                and self.morphisms == tuple(expected_morphisms)
                and self.components == expected_components
                and type(self.base_object) is int and self.base_object == 0
                and self.excluded_move_families == EXCLUDED_MOVE_FAMILIES
                and dict(self._morphism_index) == expected_index
            ):
                return False
            # Exhaust the composition table.  The only loops in this thin
            # groupoid are the fourteen identities.
            for before in self.morphisms:
                for after in self.morphisms:
                    if before.target == after.source:
                        if self.compose(after, before) != self.morphism(
                                before.source, after.target):
                            return False
            return all(
                not morphism.generator_word
                for morphism in self.morphisms
                if morphism.source == morphism.target
            )
        except Exception:
            return False


@lru_cache(maxsize=1)
def build_named_move_category() -> NamedMoveCategory:
    """Build and exhaustively validate the fixed zero-defect groupoid."""

    graph = flip_graph(6)
    a, b = sp.symbols("a b")
    labels = (sp.Integer(1), a, b, sp.Integer(1), sp.Integer(1), sp.Integer(1))
    potentials = tuple(
        sp.expand(triangulation_value(triangulation, labels))
        for triangulation in graph["triangulations"]
    )
    occurrences = tuple(
        DefectOccurrence(
            index,
            int(source),
            int(target),
            tuple(map(int, quadrilateral)),
            sp.expand(potentials[source] - potentials[target]),
        )
        for index, (source, target, quadrilateral) in enumerate(graph["edges"])
    )
    zero_indices = tuple(item.index for item in occurrences if item.is_zero)
    if zero_indices != (14, 15):
        raise ArithmeticError("the fixed Work-53 zero occurrences changed")

    zero_adjacency = {index: set() for index in range(14)}
    for occurrence in occurrences:
        if occurrence.is_zero:
            zero_adjacency[occurrence.source].add(occurrence.target)
            zero_adjacency[occurrence.target].add(occurrence.source)
    unseen = set(range(14))
    components: list[tuple[int, ...]] = []
    component_of: dict[int, int] = {}
    while unseen:
        start = min(unseen)
        queue = [start]
        unseen.remove(start)
        component: list[int] = []
        for vertex in queue:
            component.append(vertex)
            for neighbour in sorted(zero_adjacency[vertex]):
                if neighbour in unseen:
                    unseen.remove(neighbour)
                    queue.append(neighbour)
        frozen = tuple(sorted(component))
        component_number = len(components)
        components.append(frozen)
        for vertex in frozen:
            component_of[vertex] = component_number

    # Deterministic exhaustive 0/1 shortest paths from T0.  A path entry is
    # (occurrence index, oriented source, oriented target).
    heights, paths = _semantic_metric(occurrences, 14)

    objects = tuple(
        HexagonObject(
            index,
            tuple(tuple(map(int, triangle)) for triangle in graph["triangulations"][index]),
            potentials[index],
            component_of[index],
            heights[index],
            paths[index],
        )
        for index in range(14)
    )

    generators: list[MoveGenerator] = []
    for occurrence in (occurrences[14], occurrences[15]):
        forward = f"z{occurrence.index}"
        inverse = f"z{occurrence.index}_inv"
        correspondence = _flip_face_bijection(
            objects[occurrence.source].triangles,
            objects[occurrence.target].triangles,
            occurrence.quadrilateral,
        )
        generators.extend((
            MoveGenerator(
                forward, occurrence.source, occurrence.target,
                occurrence.index, inverse, correspondence,
            ),
            MoveGenerator(
                inverse, occurrence.target, occurrence.source,
                occurrence.index, forward,
                tuple((target, source) for source, target in correspondence),
            ),
        ))

    generator_by_endpoints = {
        (generator.source, generator.target): generator
        for generator in generators
    }
    morphisms: list[NamedMorphism] = []
    for component in components:
        for source in component:
            for target in component:
                if source == target:
                    morphisms.append(NamedMorphism(
                        f"id_T{source}", source, target, ()
                    ))
                else:
                    generator = generator_by_endpoints[(source, target)]
                    morphisms.append(NamedMorphism(
                        generator.name, source, target, (generator.name,)
                    ))
    index = {(item.source, item.target): item for item in morphisms}
    category = NamedMoveCategory(
        objects,
        occurrences,
        tuple(generators),
        tuple(morphisms),
        tuple(components),
        0,
        EXCLUDED_MOVE_FAMILIES,
        index,
    )
    if not category.verifies():
        raise AssertionError("the named finite move category failed replay")
    return category


# ---------------------------------------------------------------------------
# Filtered integral complexes and exact certificates
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class FilteredComplex:
    """A based integral chain complex with an increasing/decreasing filtration."""

    chain: IntegralChainComplex
    filtration: Mapping[int, tuple[int, ...]]
    direction: str = "increasing"

    def __post_init__(self) -> None:
        if self.direction not in ("increasing", "decreasing"):
            raise ValueError("filtration direction must be increasing or decreasing")
        normalized: dict[int, tuple[int, ...]] = {}
        if set(self.filtration) - set(self.chain.ranks):
            raise ValueError("filtration supplied in an absent chain degree")
        for degree in self.chain.degrees:
            values = tuple(self.filtration.get(degree, ()))
            if len(values) != self.chain.rank(degree):
                raise ValueError(
                    f"degree {degree}: filtration length differs from chain rank"
                )
            if any(type(value) is not int for value in values):
                raise TypeError("filtration values must be literal integers")
            normalized[degree] = values
        object.__setattr__(self, "filtration", normalized)
        if not self.verifies():
            raise ValueError("the differential does not preserve the filtration")

    def permits(self, source_value: int, target_value: int) -> bool:
        if self.direction == "increasing":
            return target_value <= source_value
        return target_value >= source_value

    def verifies(self) -> bool:
        if not self.chain.is_chain_complex():
            return False
        for degree in self.chain.degrees:
            differential = self.chain.differential(degree)
            for row, column in _matrix_nonzero_positions(differential):
                if not self.permits(
                    self.filtration[degree][column],
                    self.filtration.get(degree - 1, ())[row],
                ):
                    return False
        return True

    def shifted(self, amount: int) -> "FilteredComplex":
        if type(amount) is not int:
            raise TypeError("a filtration shift must be an integer")
        return FilteredComplex(
            self.chain,
            {
                degree: tuple(value + amount for value in values)
                for degree, values in self.filtration.items()
            },
            self.direction,
        )

    def support(self) -> tuple[tuple[int, int, int], ...]:
        counter: Counter[tuple[int, int]] = Counter()
        for degree, values in self.filtration.items():
            for value in values:
                counter[(value, degree)] += 1
        return tuple(
            (filtration, degree, rank)
            for (filtration, degree), rank in sorted(counter.items())
        )


@dataclass(frozen=True)
class FilteredChainMap:
    """A filtration-preserving integral chain map."""

    source: FilteredComplex
    target: FilteredComplex
    chain_map: ChainMap

    def __post_init__(self) -> None:
        if self.chain_map.source != self.source.chain:
            raise ValueError("filtered-map source does not match its chain map")
        if self.chain_map.target != self.target.chain:
            raise ValueError("filtered-map target does not match its chain map")
        if self.source.direction != self.target.direction:
            raise ValueError("filtered maps require one filtration direction")
        if not self.verifies():
            raise ValueError("map is not a filtered chain map")

    def verifies(self) -> bool:
        if not self.chain_map.is_chain_map():
            return False
        for degree in set(self.source.chain.ranks) | set(self.target.chain.ranks):
            component = self.chain_map.component(degree)
            for row, column in _matrix_nonzero_positions(component):
                if not self.source.permits(
                    self.source.filtration.get(degree, ())[column],
                    self.target.filtration.get(degree, ())[row],
                ):
                    return False
        return True


@dataclass(frozen=True)
class FilteredIsomorphism:
    source: FilteredComplex
    target: FilteredComplex
    forward: FilteredChainMap
    inverse: FilteredChainMap

    def verifies(self) -> bool:
        try:
            if (self.forward.source != self.source
                    or self.forward.target != self.target
                    or self.inverse.source != self.target
                    or self.inverse.target != self.source):
                return False
            left = compose_chain_maps(
                self.inverse.chain_map, self.forward.chain_map
            )
            right = compose_chain_maps(
                self.forward.chain_map, self.inverse.chain_map
            )
            return (
                self.forward.verifies()
                and self.inverse.verifies()
                and all(
                    left.component(degree) == _eye(self.source.chain.rank(degree))
                    for degree in self.source.chain.degrees
                )
                and all(
                    right.component(degree) == _eye(self.target.chain.rank(degree))
                    for degree in self.target.chain.degrees
                )
            )
        except Exception:
            return False


def _filtered_homotopy(
    complex_: FilteredComplex,
    homotopy: Mapping[int, sp.ImmutableMatrix],
) -> bool:
    for degree, value in homotopy.items():
        matrix = _immutable(value)
        if matrix.shape != (
                complex_.chain.rank(degree + 1), complex_.chain.rank(degree)):
            return False
        for row, column in _matrix_nonzero_positions(matrix):
            if not complex_.permits(
                complex_.filtration.get(degree, ())[column],
                complex_.filtration.get(degree + 1, ())[row],
            ):
                return False
    return True


@dataclass(frozen=True)
class FilteredRetraction:
    """A filtered deformation retraction ``large -> small``."""

    small: FilteredComplex
    large: FilteredComplex
    inclusion: FilteredChainMap
    projection: FilteredChainMap
    homotopy: Mapping[int, sp.ImmutableMatrix]

    def verifies(self) -> bool:
        try:
            if (self.inclusion.source != self.small
                    or self.inclusion.target != self.large
                    or self.projection.source != self.large
                    or self.projection.target != self.small):
                return False
            projection_inclusion = compose_chain_maps(
                self.projection.chain_map, self.inclusion.chain_map
            )
            if any(
                projection_inclusion.component(degree)
                != _eye(self.small.chain.rank(degree))
                for degree in self.small.chain.degrees
            ):
                return False
            inclusion_projection = compose_chain_maps(
                self.inclusion.chain_map, self.projection.chain_map
            )
            identity = identity_chain_map(self.large.chain)
            return (
                _filtered_homotopy(self.large, self.homotopy)
                and verify_chain_homotopy(
                    identity, inclusion_projection, self.homotopy
                )
            )
        except Exception:
            return False


def reverse_filtration(complex_: FilteredComplex) -> FilteredComplex:
    """Reverse values and convention together; the differential remains filtered."""

    direction = "decreasing" if complex_.direction == "increasing" else "increasing"
    return FilteredComplex(
        complex_.chain,
        {
            degree: tuple(-value for value in values)
            for degree, values in complex_.filtration.items()
        },
        direction,
    )


def _identity_filtered_between(
    source: FilteredComplex, target: FilteredComplex
) -> FilteredChainMap:
    if source.chain != target.chain:
        raise ValueError("identity coordinates require equal based chain complexes")
    chain_map = ChainMap(
        source.chain,
        target.chain,
        {degree: _eye(source.chain.rank(degree)) for degree in source.chain.degrees},
    )
    return FilteredChainMap(source, target, chain_map)


# ---------------------------------------------------------------------------
# Literal Work-49/50 and Work-53 occurrence sources
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class IntegralSourceProfile:
    ranks: tuple[int, int, int, int]
    boundary_ranks: tuple[int, int, int]
    smith_diagonals: tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]
    homology_free_ranks: tuple[int, int, int, int]
    homology_torsion: tuple[tuple[int, ...], ...]

    @property
    def split_integral(self) -> bool:
        return all(
            set(diagonal) <= {1} for diagonal in self.smith_diagonals
        ) and not any(self.homology_torsion)


@dataclass(frozen=True)
class OccurrenceSource:
    """A reduced based occurrence complex with frozen provenance."""

    name: str
    filtered: FilteredComplex
    profile: IntegralSourceProfile
    root_label: Hashable
    provenance: Mapping[str, object] = field(default_factory=dict, compare=False)

    def verifies(self) -> bool:
        try:
            ranks = tuple(self.filtered.chain.rank(degree) for degree in range(4))
            boundary_ranks = tuple(
                int(self.filtered.chain.differential(degree).rank())
                for degree in (1, 2, 3)
            )
            actual_smith = tuple(
                _actual_smith_profile(self.filtered.chain.differential(degree))
                for degree in (1, 2, 3)
            )
            expected_homology = tuple(
                ranks[degree]
                - (boundary_ranks[degree - 1] if degree >= 1 else 0)
                - (boundary_ranks[degree] if degree <= 2 else 0)
                for degree in range(4)
            )
            return (
                self.filtered.verifies()
                and ranks == self.profile.ranks
                and boundary_ranks == self.profile.boundary_ranks
                and actual_smith == self.profile.smith_diagonals
                and expected_homology == self.profile.homology_free_ranks
                and self.profile.homology_torsion == ((), (), (), ())
                and self.profile.split_integral
                and _occurrence_source_provenance_replays(self)
            )
        except Exception:
            return False


@lru_cache(maxsize=128)
def _actual_smith_profile(value: sp.ImmutableMatrix) -> tuple[int, ...]:
    """Recompute a matrix's integral Smith diagonal independently of metadata."""

    diagonal = _sympy_smith_normal_form(sp.Matrix(value), domain=sp.ZZ)
    return tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.rows, diagonal.cols))
        if diagonal[index, index]
    )


def _smith_profile(value) -> tuple[int, ...]:
    diagonal, _, _ = value.smith_form()
    return tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
        if diagonal[index, index]
    )


@lru_cache(maxsize=1)
def _rewrite_raw_data():
    from .polygraph3 import build_natural_three_complex
    from .rewrite_tower import (
        build_tower_stage,
        stable_cell_witness,
        stable_edge_key,
    )

    stage = build_tower_stage(
        (4, 3), "nearest", retain_h2_basis=False
    )
    natural = build_natural_three_complex(stage)
    root = stage.fiber.vertex_index[natural.section.normal]
    vertex_rows = [index for index in range(len(stage.fiber.vertices)) if index != root]
    d1 = stage.d1.matrix_from_rows(vertex_rows)
    d2 = stage.d2
    d3 = natural.d3
    basis = {
        0: tuple(stage.fiber.vertices[index] for index in vertex_rows),
        1: tuple(stable_edge_key(stage.fiber, edge) for edge in stage.fiber.edges),
        2: tuple(stable_cell_witness(stage.fiber, cell) for cell in stage.cells),
        3: tuple(("natural-sphere", sphere) for sphere in natural.attached),
    }
    return stage, natural, root, d1, d2, d3, basis


@lru_cache(maxsize=32)
def rewrite_coherence_source(
    delete_coherence: int | None = None,
) -> OccurrenceSource:
    """Reduced ``U_(4,3)`` natural complex, optionally deleting one 3-cell."""

    stage, natural, root, sage_d1, sage_d2, sage_d3, raw_basis = _rewrite_raw_data()
    if delete_coherence is not None:
        delete_coherence = _validate_index(
            delete_coherence,
            size=sage_d3.ncols(),
            field_name="delete_coherence",
        )
        kept = [index for index in range(sage_d3.ncols())
                if index != delete_coherence]
        sage_d3 = sage_d3.matrix_from_columns(kept)
        basis3 = tuple(raw_basis[3][index] for index in kept)
    else:
        basis3 = raw_basis[3]
    ranks = (49, 111, 83, int(sage_d3.ncols()))
    basis = dict(raw_basis)
    basis[3] = basis3
    chain = IntegralChainComplex(
        {degree: rank for degree, rank in enumerate(ranks) if rank},
        {
            1: _sage_to_sympy(sage_d1),
            2: _sage_to_sympy(sage_d2),
            3: _sage_to_sympy(sage_d3),
        },
        {degree: labels for degree, labels in basis.items() if labels},
    )
    filtered = FilteredComplex(
        chain,
        {
            degree: (_SOURCE_FILTRATION[degree],) * rank
            for degree, rank in enumerate(ranks) if rank
        },
    )
    boundary_ranks = (
        int(sage_d1.rank()), int(sage_d2.rank()), int(sage_d3.rank())
    )
    homology = tuple(
        ranks[degree]
        - (boundary_ranks[degree - 1] if degree >= 1 else 0)
        - (boundary_ranks[degree] if degree <= 2 else 0)
        for degree in range(4)
    )
    profile = IntegralSourceProfile(
        ranks,
        boundary_ranks,
        (_smith_profile(sage_d1), _smith_profile(sage_d2),
         _smith_profile(sage_d3)),
        homology,
        ((), (), (), ()),
    )
    source = OccurrenceSource(
        "rewrite-U43" if delete_coherence is None
        else f"rewrite-U43-minus-natural-{delete_coherence}",
        filtered,
        profile,
        stage.fiber.vertices[root],
        {
            "bound": (4, 3),
            "join_policy": "nearest",
            "normal_section": "lex-first",
            "vertices_before_reduction": 50,
            "edge_occurrences": 111,
            "branching_cells": 83,
            "natural_cells_before_deletion": 21,
            "deleted_natural_cell": delete_coherence,
            "private_unit_coordinates": tuple(natural.attached_candidate_indices),
        },
    )
    if not source.verifies():
        raise AssertionError("Work-49/50 reduced occurrence source failed")
    return source


@lru_cache(maxsize=1)
def _defect_raw_data():
    from .defect_resolution import hexagon_defect_resolution
    from sage.all import ZZ, matrix

    data = hexagon_defect_resolution()
    relation_matrix = data.face_boundaries.right_kernel_matrix()
    if relation_matrix.nrows() != 1 or relation_matrix.ncols() != 9:
        raise ArithmeticError("the Work-53 face relation is no longer unique")
    relation = _canonical_relation(relation_matrix.row(0))
    if set(abs(value) for value in relation) != {1}:
        raise ArithmeticError("the Work-53 face relation is not primitive/full")
    d3 = matrix(ZZ, 9, 1, list(relation))
    # A 9x1 constructor has an unambiguous list order.  Replay the boundary
    # explicitly rather than trusting only the kernel-basis routine.
    if data.face_boundaries * d3 != 0:
        raise ArithmeticError("the canonical Work-53 face relation changed")
    face_to_raw_syzygies = (
        data.cycles_to_occurrence_syzygies * data.face_to_cycles
    )
    if (data.occurrence_d2
            * matrix(data.ring, face_to_raw_syzygies)
            != matrix(data.ring, data.face_boundaries)):
        raise ArithmeticError(
            "Work-53 face occurrences no longer replay in the raw syzygy basis"
        )
    return data, relation, d3, face_to_raw_syzygies


@lru_cache(maxsize=4)
def defect_coherence_source(
    presentation: str = "full",
) -> OccurrenceSource:
    """Reduced Work-53 face complex in full or Tietze-collapsed form."""

    if presentation not in ("full", "compressed"):
        raise ValueError("defect presentation must be 'full' or 'compressed'")
    data, relation, full_d3, full_face_to_raw = _defect_raw_data()
    root = 0
    vertex_rows = [index for index in data.vertices if index != root]
    d1 = data.incidence.matrix_from_rows(vertex_rows)
    deleted_face = 8
    if presentation == "full":
        d2 = data.face_boundaries
        d3 = full_d3
        face_indices = tuple(range(9))
        face_to_raw = full_face_to_raw
    else:
        face_indices = tuple(index for index in range(9) if index != deleted_face)
        d2 = data.face_boundaries.matrix_from_columns(face_indices)
        from sage.all import matrix, ZZ
        d3 = matrix(ZZ, 8, 0)
        face_to_raw = full_face_to_raw.matrix_from_columns(face_indices)
    ranks = (13, 21, int(d2.ncols()), int(d3.ncols()))
    category = build_named_move_category()
    basis = {
        0: tuple(
            (
                "triangulation",
                index,
                category.objects[index].triangles,
                str(data.potentials[index]),
            )
            for index in vertex_rows
        ),
        1: tuple(
            (
                "defect-occurrence",
                index,
                int(source),
                int(target),
                category.occurrences[index].quadrilateral,
                str(data.occurrence_defects[index]),
            )
            for index, (source, target) in enumerate(data.edges)
        ),
        2: tuple(
            (
                "associahedron-face",
                data.face_names[index],
                tuple(int(data.face_boundaries[row, index])
                      for row in range(data.face_boundaries.nrows())),
            )
            for index in face_indices
        ),
        3: (("primitive-face-relation", relation),) if presentation == "full" else (),
    }
    boundaries = {1: _sage_to_sympy(d1), 2: _sage_to_sympy(d2)}
    if d3.ncols():
        boundaries[3] = _sage_to_sympy(d3)
    chain = IntegralChainComplex(
        {degree: rank for degree, rank in enumerate(ranks) if rank},
        boundaries,
        {degree: labels for degree, labels in basis.items() if labels},
    )
    filtered = FilteredComplex(
        chain,
        {
            degree: (_SOURCE_FILTRATION[degree],) * rank
            for degree, rank in enumerate(ranks) if rank
        },
    )
    boundary_ranks = (int(d1.rank()), int(d2.rank()), int(d3.rank()))
    homology = tuple(
        ranks[degree]
        - (boundary_ranks[degree - 1] if degree >= 1 else 0)
        - (boundary_ranks[degree] if degree <= 2 else 0)
        for degree in range(4)
    )
    profile = IntegralSourceProfile(
        ranks,
        boundary_ranks,
        (_smith_profile(d1), _smith_profile(d2), _smith_profile(d3)),
        homology,
        ((), (), (), ()),
    )
    source = OccurrenceSource(
        f"defect-hexagon-{presentation}",
        filtered,
        profile,
        ("triangulation", root),
        {
            "vertices_before_reduction": 14,
            "edge_occurrences": 21,
            "face_names": tuple(data.face_names[index] for index in face_indices),
            "primitive_relation": relation,
            "deleted_tietze_face": deleted_face if presentation == "compressed" else None,
            "occurrence_defects": tuple(str(value) for value in data.occurrence_defects),
            "raw_syzygy_coordinates": tuple(
                tuple(int(face_to_raw[row, column])
                      for column in range(face_to_raw.ncols()))
                for row in range(face_to_raw.nrows())
            ),
            "raw_syzygy_replay": True,
        },
    )
    if not source.verifies():
        raise AssertionError("Work-53 reduced occurrence source failed")
    return source


def _rewrite_source_provenance_replays(source: OccurrenceSource) -> bool:
    stage, natural, root, sage_d1, sage_d2, sage_d3, raw_basis = _rewrite_raw_data()
    provenance = dict(source.provenance)
    deleted = provenance.get("deleted_natural_cell")
    if deleted is None:
        expected_name = "rewrite-U43"
        kept = tuple(range(sage_d3.ncols()))
    else:
        if type(deleted) is not int or deleted < 0 or deleted >= sage_d3.ncols():
            return False
        expected_name = f"rewrite-U43-minus-natural-{deleted}"
        kept = tuple(index for index in range(sage_d3.ncols()) if index != deleted)
    d3 = sage_d3.matrix_from_columns(kept)
    basis = dict(raw_basis)
    basis[3] = tuple(raw_basis[3][index] for index in kept)
    ranks = (49, 111, 83, int(d3.ncols()))
    expected_chain = IntegralChainComplex(
        {degree: rank for degree, rank in enumerate(ranks) if rank},
        {
            1: _sage_to_sympy(sage_d1),
            2: _sage_to_sympy(sage_d2),
            3: _sage_to_sympy(d3),
        },
        {degree: labels for degree, labels in basis.items() if labels},
    )
    expected_filtered = FilteredComplex(
        expected_chain,
        {
            degree: (_SOURCE_FILTRATION[degree],) * rank
            for degree, rank in enumerate(ranks) if rank
        },
    )
    expected_provenance = {
        "bound": (4, 3),
        "join_policy": "nearest",
        "normal_section": "lex-first",
        "vertices_before_reduction": 50,
        "edge_occurrences": 111,
        "branching_cells": 83,
        "natural_cells_before_deletion": 21,
        "deleted_natural_cell": deleted,
        "private_unit_coordinates": tuple(natural.attached_candidate_indices),
    }
    return (
        source.name == expected_name
        and source.root_label == stage.fiber.vertices[root]
        and source.filtered == expected_filtered
        and provenance == expected_provenance
    )


def _defect_source_provenance_replays(source: OccurrenceSource) -> bool:
    if source.name == "defect-hexagon-full":
        presentation = "full"
    elif source.name == "defect-hexagon-compressed":
        presentation = "compressed"
    else:
        return False
    data, relation, full_d3, full_face_to_raw = _defect_raw_data()
    root = 0
    vertex_rows = tuple(index for index in data.vertices if index != root)
    d1 = data.incidence.matrix_from_rows(vertex_rows)
    deleted_face = 8
    if presentation == "full":
        face_indices = tuple(range(9))
        d2 = data.face_boundaries
        d3 = full_d3
        face_to_raw = full_face_to_raw
    else:
        from sage.all import matrix, ZZ
        face_indices = tuple(index for index in range(9) if index != deleted_face)
        d2 = data.face_boundaries.matrix_from_columns(face_indices)
        d3 = matrix(ZZ, 8, 0)
        face_to_raw = full_face_to_raw.matrix_from_columns(face_indices)
    ranks = (13, 21, int(d2.ncols()), int(d3.ncols()))
    category = build_named_move_category()
    basis = {
        0: tuple(
            (
                "triangulation", index, category.objects[index].triangles,
                str(data.potentials[index]),
            )
            for index in vertex_rows
        ),
        1: tuple(
            (
                "defect-occurrence", index, int(source_index), int(target_index),
                category.occurrences[index].quadrilateral,
                str(data.occurrence_defects[index]),
            )
            for index, (source_index, target_index) in enumerate(data.edges)
        ),
        2: tuple(
            (
                "associahedron-face", data.face_names[index],
                tuple(int(data.face_boundaries[row, index])
                      for row in range(data.face_boundaries.nrows())),
            )
            for index in face_indices
        ),
        3: (("primitive-face-relation", relation),)
        if presentation == "full" else (),
    }
    boundaries = {1: _sage_to_sympy(d1), 2: _sage_to_sympy(d2)}
    if d3.ncols():
        boundaries[3] = _sage_to_sympy(d3)
    expected_chain = IntegralChainComplex(
        {degree: rank for degree, rank in enumerate(ranks) if rank},
        boundaries,
        {degree: labels for degree, labels in basis.items() if labels},
    )
    expected_filtered = FilteredComplex(
        expected_chain,
        {
            degree: (_SOURCE_FILTRATION[degree],) * rank
            for degree, rank in enumerate(ranks) if rank
        },
    )
    expected_provenance = {
        "vertices_before_reduction": 14,
        "edge_occurrences": 21,
        "face_names": tuple(data.face_names[index] for index in face_indices),
        "primitive_relation": relation,
        "deleted_tietze_face": (
            deleted_face if presentation == "compressed" else None
        ),
        "occurrence_defects": tuple(str(value) for value in data.occurrence_defects),
        "raw_syzygy_coordinates": tuple(
            tuple(int(face_to_raw[row, column])
                  for column in range(face_to_raw.ncols()))
            for row in range(face_to_raw.nrows())
        ),
        "raw_syzygy_replay": True,
    }
    return (
        source.root_label == ("triangulation", root)
        and source.filtered == expected_filtered
        and dict(source.provenance) == expected_provenance
    )


def _occurrence_source_provenance_replays(source: OccurrenceSource) -> bool:
    if source.name.startswith("rewrite-U43"):
        return _rewrite_source_provenance_replays(source)
    if source.name.startswith("defect-hexagon-"):
        return _defect_source_provenance_replays(source)
    return False


@lru_cache(maxsize=1)
def defect_tietze_retraction() -> FilteredRetraction:
    """Collapse the primitive Work-53 3/2-cell pair with explicit homotopy."""

    full = defect_coherence_source("full").filtered
    compressed = defect_coherence_source("compressed").filtered
    relation = tuple(
        defect_coherence_source("full").provenance["primitive_relation"]
    )
    deleted = int(
        defect_coherence_source("compressed").provenance["deleted_tietze_face"]
    )
    coefficient = relation[deleted]
    if abs(coefficient) != 1:
        raise ArithmeticError("Tietze pair has a nonunit coefficient")
    kept = tuple(index for index in range(9) if index != deleted)

    inclusion_components: dict[int, sp.ImmutableMatrix] = {}
    projection_components: dict[int, sp.ImmutableMatrix] = {}
    for degree in (0, 1):
        inclusion_components[degree] = _eye(compressed.chain.rank(degree))
        projection_components[degree] = _eye(full.chain.rank(degree))
    inclusion2 = sp.zeros(9, 8)
    for compressed_index, full_index in enumerate(kept):
        inclusion2[full_index, compressed_index] = 1
    projection2 = sp.zeros(8, 9)
    for compressed_index, full_index in enumerate(kept):
        projection2[compressed_index, full_index] = 1
        projection2[compressed_index, deleted] = -coefficient * relation[full_index]
    inclusion_components[2] = _immutable(inclusion2)
    projection_components[2] = _immutable(projection2)
    inclusion_components[3] = _zero(1, 0)
    projection_components[3] = _zero(0, 1)
    inclusion = FilteredChainMap(
        compressed,
        full,
        ChainMap(compressed.chain, full.chain, inclusion_components),
    )
    projection = FilteredChainMap(
        full,
        compressed,
        ChainMap(full.chain, compressed.chain, projection_components),
    )
    h2 = sp.zeros(1, 9)
    h2[0, deleted] = coefficient
    retraction = FilteredRetraction(
        compressed,
        full,
        inclusion,
        projection,
        {2: _immutable(h2)},
    )
    if not retraction.verifies():
        raise AssertionError("the Work-53 Tietze collapse failed")
    return retraction


# ---------------------------------------------------------------------------
# Coefficient row, direct sums, bicomplex, and spectral pages
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CoefficientData:
    complex: IntegralChainComplex
    grades: Mapping[int, tuple[tuple[int, int], ...]]
    coefficient_table: Mapping[tuple[int, int], int]
    phi: sp.Expr
    inserted_pair_grade: tuple[int, int] | None = None

    def euler_polynomial(self) -> sp.Expr:
        a, b = sp.symbols("a b")
        value = sp.S.Zero
        for degree, grades in self.grades.items():
            for q_a, q_b in grades:
                value += (-1) ** degree * a ** q_a * b ** q_b
        return sp.expand(value)

    def homology_signature(self, filtration: int) \
            -> tuple[tuple[int, int, tuple[int, int], int], ...]:
        return tuple(
            (filtration, 0, grade, coefficient)
            for grade, coefficient in sorted(self.coefficient_table.items())
            if coefficient > 0
        )

    def verifies(self) -> bool:
        try:
            if set(self.grades) != set(self.complex.ranks):
                return False
            for degree in self.complex.degrees:
                grades = self.grades[degree]
                if len(grades) != self.complex.rank(degree):
                    return False
                if any(
                    type(grade) is not tuple or len(grade) != 2
                    or any(type(value) is not int or value < 0 for value in grade)
                    for grade in grades
                ):
                    return False
                differential = self.complex.differential(degree)
                for row, column in _matrix_nonzero_positions(differential):
                    if self.grades[degree][column] != self.grades[degree - 1][row]:
                        return False
            if any(
                type(grade) is not tuple or len(grade) != 2
                or any(type(value) is not int or value < 0 for value in grade)
                or type(coefficient) is not int or coefficient <= 0
                for grade, coefficient in self.coefficient_table.items()
            ):
                return False
            if self.inserted_pair_grade is not None and (
                    type(self.inserted_pair_grade) is not tuple
                    or len(self.inserted_pair_grade) != 2
                    or any(type(value) is not int or value < 0
                           for value in self.inserted_pair_grade)):
                return False
            return (
                self.complex.is_chain_complex()
                and self.euler_polynomial() == sp.expand(self.phi)
                and self.complex.free_homology_ranks()
                == ({0: sum(self.coefficient_table.values())}
                    if self.coefficient_table else {})
            )
        except Exception:
            return False


def _coefficient_data(
    obj: HexagonObject,
    pair_grade: tuple[int, int] | None = None,
) -> CoefficientData:
    counts: Counter[tuple[int, int]] = Counter()
    for triangle in obj.triangles:
        counts[_triangle_grade(triangle)] += 1
    basis0 = tuple(
        ("coefficient-face", tuple(triangle), _triangle_grade(triangle))
        for triangle in sorted(
            obj.triangles, key=lambda face: (_triangle_grade(face), tuple(face))
        )
    )
    base = IntegralChainComplex({0: len(basis0)}, {}, {0: basis0})
    grades: dict[int, tuple[tuple[int, int], ...]] = {
        0: tuple(label[2] for label in basis0)
    }
    complex_ = base
    if pair_grade is not None:
        if (type(pair_grade) is not tuple or len(pair_grade) != 2
                or any(type(value) is not int or value < 0 for value in pair_grade)):
            raise ValueError("coefficient-pair grade must be a nonnegative pair")
        certificate = stabilize_canceling_pair(
            base, low_degree=0, grade=pair_grade
        )
        complex_ = certificate.stabilized
        grades[0] = grades[0] + (pair_grade,)
        grades[1] = (pair_grade,)
    data = CoefficientData(
        complex_, grades, dict(sorted(counts.items())), obj.phi, pair_grade
    )
    if not data.verifies():
        raise AssertionError("the coefficientwise cancellation row failed")
    return data


def _direct_sum_filtered(
    parts: Sequence[tuple[str, FilteredComplex]],
) -> tuple[FilteredComplex, Mapping[str, Mapping[int, int]]]:
    if not parts:
        raise ValueError("a filtered direct sum needs at least one part")
    direction = parts[0][1].direction
    if any(part.direction != direction for _, part in parts):
        raise ValueError("direct-sum filtrations use different directions")
    degrees = sorted({degree for _, part in parts for degree in part.chain.ranks})
    ranks: dict[int, int] = {}
    basis: dict[int, tuple[Hashable, ...]] = {}
    filtration: dict[int, tuple[int, ...]] = {}
    offsets: dict[str, dict[int, int]] = {name: {} for name, _ in parts}
    for degree in degrees:
        cursor = 0
        degree_basis: list[Hashable] = []
        degree_filtration: list[int] = []
        for name, part in parts:
            offsets[name][degree] = cursor
            degree_basis.extend(
                (name, label) for label in part.chain.basis.get(degree, ())
            )
            degree_filtration.extend(part.filtration.get(degree, ()))
            cursor += part.chain.rank(degree)
        if cursor:
            ranks[degree] = cursor
            basis[degree] = tuple(degree_basis)
            filtration[degree] = tuple(degree_filtration)
    boundaries: dict[int, sp.ImmutableMatrix] = {}
    for degree in degrees:
        target_rank = ranks.get(degree - 1, 0)
        source_rank = ranks.get(degree, 0)
        matrix = sp.zeros(target_rank, source_rank)
        for name, part in parts:
            _copy_block(
                matrix,
                part.chain.differential(degree),
                offsets[name].get(degree - 1, 0),
                offsets[name].get(degree, 0),
            )
        if matrix != sp.zeros(target_rank, source_rank):
            boundaries[degree] = _immutable(matrix)
    chain = IntegralChainComplex(ranks, boundaries, basis)
    return FilteredComplex(chain, filtration, direction), offsets


@dataclass(frozen=True)
class BicomplexCertificate:
    total: FilteredComplex
    horizontal: Mapping[int, sp.ImmutableMatrix]
    vertical: Mapping[int, sp.ImmutableMatrix]
    bidegrees: Mapping[int, tuple[tuple[int, int], ...]]

    def _component(self, values, degree: int) -> sp.ImmutableMatrix:
        return values.get(
            degree,
            _zero(self.total.chain.rank(degree - 1), self.total.chain.rank(degree)),
        )

    def verifies(self) -> bool:
        try:
            if (set(self.horizontal) - set(self.total.chain.degrees)
                    or set(self.vertical) - set(self.total.chain.degrees)
                    or set(self.bidegrees) != set(self.total.chain.degrees)):
                return False
            for degree in self.total.chain.degrees:
                values = self.bidegrees[degree]
                if (len(values) != self.total.chain.rank(degree)
                        or any(type(value) is not tuple or len(value) != 2
                               or any(type(entry) is not int or entry < 0
                                      for entry in value)
                               or sum(value) != degree
                               for value in values)):
                    return False
            degrees = range(-1, max(self.total.chain.degrees, default=0) + 2)
            for degree in degrees:
                horizontal = self._component(self.horizontal, degree)
                vertical = self._component(self.vertical, degree)
                expected_shape = (
                    self.total.chain.rank(degree - 1),
                    self.total.chain.rank(degree),
                )
                if horizontal.shape != expected_shape or vertical.shape != expected_shape:
                    return False
                if any(not entry.is_Integer for entry in horizontal):
                    return False
                if any(not entry.is_Integer for entry in vertical):
                    return False
                for row, column in _matrix_nonzero_positions(horizontal):
                    source_bidegree = self.bidegrees[degree][column]
                    target_bidegree = self.bidegrees[degree - 1][row]
                    if target_bidegree != (
                            source_bidegree[0] - 1, source_bidegree[1]):
                        return False
                for row, column in _matrix_nonzero_positions(vertical):
                    source_bidegree = self.bidegrees[degree][column]
                    target_bidegree = self.bidegrees[degree - 1][row]
                    if target_bidegree != (
                            source_bidegree[0], source_bidegree[1] - 1):
                        return False
                if horizontal + vertical != self.total.chain.differential(degree):
                    return False
                if (self._component(self.horizontal, degree - 1) * horizontal
                        != _zero(
                            self.total.chain.rank(degree - 2),
                            self.total.chain.rank(degree),
                        )):
                    return False
                if (self._component(self.vertical, degree - 1) * vertical
                        != _zero(
                            self.total.chain.rank(degree - 2),
                            self.total.chain.rank(degree),
                        )):
                    return False
                anti = (
                    self._component(self.horizontal, degree - 1) * vertical
                    + self._component(self.vertical, degree - 1) * horizontal
                )
                if anti != _zero(
                        self.total.chain.rank(degree - 2),
                        self.total.chain.rank(degree)):
                    return False
            return True
        except Exception:
            return False


@dataclass(frozen=True)
class SpectralPage:
    name: str
    free_ranks: Mapping[tuple[int, int], int]
    torsion: Mapping[tuple[int, int], tuple[int, ...]] = field(default_factory=dict)

    @property
    def total_free_rank(self) -> int:
        return sum(self.free_ranks.values())

    def verifies(self) -> bool:
        try:
            return (
                type(self.name) is str
                and all(
                    type(key) is tuple and len(key) == 2
                    and all(type(value) is int for value in key)
                    and key[1] >= 0
                    and type(rank) is int and rank > 0
                    for key, rank in self.free_ranks.items()
                )
                and all(
                    type(key) is tuple and len(key) == 2
                    and all(type(value) is int for value in key)
                    and type(invariants) is tuple
                    and all(type(value) is int and value > 1
                            for value in invariants)
                    for key, invariants in self.torsion.items()
                )
            )
        except Exception:
            return False


@dataclass(frozen=True)
class SpectralSequenceReport:
    e0: SpectralPage
    e1: SpectralPage
    e2: SpectralPage
    collapse_page: int
    integral: bool

    def verifies(self) -> bool:
        return (
            self.collapse_page == 2
            and type(self.integral) is bool and self.integral
            and self.e0.name == "E0"
            and self.e1.name == "E1"
            and self.e2.name == "E2=Einf"
            and self.e0.verifies()
            and self.e1.verifies()
            and self.e2.verifies()
            and self.e0.total_free_rank >= self.e1.total_free_rank
            and self.e1.total_free_rank >= self.e2.total_free_rank
            and not self.e0.torsion
            and not self.e1.torsion
            and not self.e2.torsion
        )


def _add_page_rank(
    target: Counter[tuple[int, int]], key: tuple[int, int], value: int
) -> None:
    if value:
        target[key] += int(value)
        if target[key] == 0:
            del target[key]


def _spectral_pages(
    height: int,
    coefficient: CoefficientData,
    rewrite: OccurrenceSource,
    defect: OccurrenceSource,
) -> SpectralSequenceReport:
    e0: Counter[tuple[int, int]] = Counter()
    for degree in coefficient.complex.degrees:
        _add_page_rank(e0, (height, degree), coefficient.complex.rank(degree))
    for source in (rewrite, defect):
        for degree, rank in enumerate(source.profile.ranks):
            _add_page_rank(e0, (height + _SOURCE_FILTRATION[degree], degree), rank)

    # d^0 consists of the coefficient cancellation at filtration height and
    # the q=3 -> q=2 coherence differentials (both have filtration drop zero).
    e1: Counter[tuple[int, int]] = Counter()
    for degree, rank in coefficient.complex.free_homology_ranks().items():
        _add_page_rank(e1, (height, degree), rank)
    for source in (rewrite, defect):
        r0, r1, r2, r3 = source.profile.ranks
        d3_rank = source.profile.boundary_ranks[2]
        _add_page_rank(e1, (height, 0), r0)
        _add_page_rank(e1, (height + 1, 1), r1)
        _add_page_rank(e1, (height + 2, 2), r2 - d3_rank)
        _add_page_rank(e1, (height + 2, 3), r3 - d3_rank)

    # d^1 is the remaining occurrence differential.  The source profiles
    # have unit Smith factors, so this calculation is integral, not only a
    # rank calculation over QQ.
    e2: Counter[tuple[int, int]] = Counter()
    for degree, rank in coefficient.complex.free_homology_ranks().items():
        _add_page_rank(e2, (height, degree), rank)
    for source in (rewrite, defect):
        for degree, rank in enumerate(source.profile.homology_free_ranks):
            _add_page_rank(
                e2, (height + _SOURCE_FILTRATION[degree], degree), rank
            )
    report = SpectralSequenceReport(
        SpectralPage("E0", dict(sorted(e0.items()))),
        SpectralPage("E1", dict(sorted(e1.items()))),
        SpectralPage("E2=Einf", dict(sorted(e2.items()))),
        2,
        True,
    )
    if not report.verifies():
        raise AssertionError("integral spectral-page construction failed")
    return report


@dataclass(frozen=True)
class SourceEmbedding:
    source_name: str
    source: FilteredComplex
    target: FilteredComplex
    map: FilteredChainMap
    basis_image: Mapping[int, tuple[int, ...]]

    def verifies(self) -> bool:
        try:
            if (
                self.source_name not in ("rewrite", "defect")
                or self.map.source != self.source
                or self.map.target != self.target
                or not self.map.verifies()
                or set(self.basis_image) != set(self.source.chain.degrees)
            ):
                return False
            for degree, images in self.basis_image.items():
                if (type(images) is not tuple
                        or len(images) != self.source.chain.rank(degree)
                        or any(type(index) is not int
                               or index < 0
                               or index >= self.target.chain.rank(degree)
                               for index in images)
                        or len(set(images)) != len(images)):
                    return False
                component = self.map.chain_map.component(degree)
                for source_index, target_index in enumerate(images):
                    column = tuple(int(component[row, source_index])
                                   for row in range(component.rows))
                    expected = tuple(1 if row == target_index else 0
                                     for row in range(component.rows))
                    if column != expected:
                        return False
                    target_label = self.target.chain.basis[degree][target_index]
                    if target_label != (
                            self.source_name,
                            self.source.chain.basis[degree][source_index],
                    ):
                        return False
            return True
        except Exception:
            return False


@dataclass(frozen=True)
class FilteredObject:
    presentation: HexagonObject
    coefficient: CoefficientData
    rewrite_source: OccurrenceSource
    defect_source: OccurrenceSource
    complex: FilteredComplex
    bicomplex: BicomplexCertificate
    spectral_sequence: SpectralSequenceReport
    offsets: Mapping[str, Mapping[int, int]] = field(repr=False, compare=False)

    @property
    def index(self) -> int:
        return self.presentation.index

    @property
    def filtered_homology_signature(self):
        signature = list(self.coefficient.homology_signature(
            self.presentation.semantic_height
        ))
        # The only supported nonexact perturbation is deletion of one Work-50
        # natural cell; record its integral H2 class explicitly.
        for degree, rank in enumerate(
                self.rewrite_source.profile.homology_free_ranks):
            if rank:
                signature.append((
                    self.presentation.semantic_height + _SOURCE_FILTRATION[degree],
                    degree,
                    ("rewrite", "deleted-coherence"),
                    rank,
                ))
        return tuple(sorted(signature, key=repr))

    def verifies(self) -> bool:
        try:
            category = build_named_move_category()
            if (type(self.index) is not int or self.index < 0 or self.index >= 14
                    or self.presentation != category.objects[self.index]):
                return False
            expected_coefficient = _coefficient_data(
                self.presentation, self.coefficient.inserted_pair_grade
            )
            if self.coefficient != expected_coefficient:
                return False
            if (not self.coefficient.verifies()
                    or not self.rewrite_source.verifies()
                    or not self.defect_source.verifies()):
                return False
            height = self.presentation.semantic_height
            coefficient_filtered = FilteredComplex(
                self.coefficient.complex,
                {
                    degree: (height,) * self.coefficient.complex.rank(degree)
                    for degree in self.coefficient.complex.degrees
                },
            )
            expected_complex, expected_bicomplex, expected_offsets = (
                _assemble_bicomplex(
                    coefficient_filtered,
                    self.rewrite_source.filtered.shifted(height),
                    self.defect_source.filtered.shifted(height),
                )
            )
            expected_spectral = _spectral_pages(
                height,
                self.coefficient,
                self.rewrite_source,
                self.defect_source,
            )
            expected_homology = dict(
                self.coefficient.complex.free_homology_ranks()
            )
            expected_euler = self.coefficient.complex.euler_characteristic()
            for source in (self.rewrite_source, self.defect_source):
                for degree, rank in enumerate(source.profile.homology_free_ranks):
                    if rank:
                        expected_homology[degree] = (
                            expected_homology.get(degree, 0) + rank
                        )
                        expected_euler += (-1) ** degree * rank
            return (
                self.complex == expected_complex
                and self.bicomplex.total == self.complex
                and self.bicomplex == expected_bicomplex
                and dict(self.offsets) == dict(expected_offsets)
                and self.spectral_sequence == expected_spectral
                and self.complex.verifies()
                and self.bicomplex.verifies()
                and self.spectral_sequence.verifies()
                and self.complex.chain.euler_characteristic() == expected_euler
                and self.complex.chain.free_homology_ranks() == expected_homology
            )
        except Exception:
            return False


def _assemble_bicomplex(
    coefficient: FilteredComplex,
    rewrite: FilteredComplex,
    defect: FilteredComplex,
) -> tuple[FilteredComplex, BicomplexCertificate, Mapping[str, Mapping[int, int]]]:
    parts = (("coefficient", coefficient), ("rewrite", rewrite), ("defect", defect))
    total, offsets = _direct_sum_filtered(parts)
    horizontal: dict[int, sp.ImmutableMatrix] = {}
    vertical: dict[int, sp.ImmutableMatrix] = {}
    bidegrees: dict[int, tuple[tuple[int, int], ...]] = {}
    for degree in total.chain.degrees:
        bidegrees[degree] = (
            ((degree, 0),) * coefficient.chain.rank(degree)
            + ((0, degree),) * rewrite.chain.rank(degree)
            + ((0, degree),) * defect.chain.rank(degree)
        )
        rows = total.chain.rank(degree - 1)
        columns = total.chain.rank(degree)
        h = sp.zeros(rows, columns)
        v = sp.zeros(rows, columns)
        _copy_block(
            h,
            coefficient.chain.differential(degree),
            offsets["coefficient"].get(degree - 1, 0),
            offsets["coefficient"].get(degree, 0),
        )
        for name, source in (("rewrite", rewrite), ("defect", defect)):
            _copy_block(
                v,
                source.chain.differential(degree),
                offsets[name].get(degree - 1, 0),
                offsets[name].get(degree, 0),
            )
        if h != sp.zeros(rows, columns):
            horizontal[degree] = _immutable(h)
        if v != sp.zeros(rows, columns):
            vertical[degree] = _immutable(v)
    certificate = BicomplexCertificate(total, horizontal, vertical, bidegrees)
    if not certificate.verifies():
        raise AssertionError("horizontal/vertical bicomplex identities failed")
    return total, certificate, offsets


@lru_cache(maxsize=256)
def build_filtered_object(
    index: int,
    defect_presentation: str = "full",
    delete_rewrite_coherence: int | None = None,
    coefficient_pair_grade: tuple[int, int] | None = None,
) -> FilteredObject:
    """Construct ``C(T_index)`` before any move map is requested."""

    category = build_named_move_category()
    index = _validate_index(index, size=14, field_name="object index")
    presentation = category.objects[index]
    coefficient = _coefficient_data(presentation, coefficient_pair_grade)
    rewrite = rewrite_coherence_source(delete_rewrite_coherence)
    defect = defect_coherence_source(defect_presentation)
    height = presentation.semantic_height
    coefficient_filtered = FilteredComplex(
        coefficient.complex,
        {
            degree: (height,) * coefficient.complex.rank(degree)
            for degree in coefficient.complex.degrees
        },
    )
    rewrite_filtered = rewrite.filtered.shifted(height)
    defect_filtered = defect.filtered.shifted(height)
    total, bicomplex, offsets = _assemble_bicomplex(
        coefficient_filtered, rewrite_filtered, defect_filtered
    )
    result = FilteredObject(
        presentation,
        coefficient,
        rewrite,
        defect,
        total,
        bicomplex,
        _spectral_pages(height, coefficient, rewrite, defect),
        offsets,
    )
    if not result.verifies():
        raise AssertionError("objectwise filtered assignment failed")
    return result


def source_embedding(obj: FilteredObject, source_name: str) -> SourceEmbedding:
    """Literal occurrence-coordinate inclusion of a predecessor source."""

    if source_name == "rewrite":
        source = obj.rewrite_source
    elif source_name == "defect":
        source = obj.defect_source
    else:
        raise ValueError("source_name must be 'rewrite' or 'defect'")
    shifted = source.filtered.shifted(obj.presentation.semantic_height)
    components: dict[int, sp.ImmutableMatrix] = {}
    basis_image: dict[int, tuple[int, ...]] = {}
    for degree in set(shifted.chain.ranks) | set(obj.complex.chain.ranks):
        matrix = sp.zeros(obj.complex.chain.rank(degree), shifted.chain.rank(degree))
        offset = obj.offsets[source_name].get(degree, 0)
        images = tuple(offset + index for index in range(shifted.chain.rank(degree)))
        for source_index, target_index in enumerate(images):
            matrix[target_index, source_index] = 1
        components[degree] = _immutable(matrix)
        if degree in shifted.chain.ranks:
            basis_image[degree] = images
    filtered_map = FilteredChainMap(
        shifted,
        obj.complex,
        ChainMap(shifted.chain, obj.complex.chain, components),
    )
    result = SourceEmbedding(
        source_name, shifted, obj.complex, filtered_map, basis_image
    )
    if not result.verifies():
        raise AssertionError("occurrence source embedding failed")
    return result


# ---------------------------------------------------------------------------
# Functor maps, naturality, separators, and controls
# ---------------------------------------------------------------------------


def _move_filtered_isomorphism(
    generator: MoveGenerator,
    source: FilteredObject,
    target: FilteredObject,
) -> tuple[FilteredChainMap, FilteredChainMap]:
    """Build the occurrence-level face permutation and fixed auxiliary maps."""

    if generator.source != source.index or generator.target != target.index:
        raise ValueError("a move generator has the wrong object endpoints")
    if source.presentation.semantic_height != target.presentation.semantic_height:
        raise ValueError("a named move does not preserve semantic height")
    face_map = dict(generator.face_bijection)
    if (len(face_map) != len(generator.face_bijection)
            or set(face_map) != set(source.presentation.triangles)
            or set(face_map.values()) != set(target.presentation.triangles)):
        raise ValueError("the generator face correspondence is not bijective")
    components: dict[int, sp.ImmutableMatrix] = {}
    for degree in set(source.complex.chain.ranks) | set(target.complex.chain.ranks):
        if source.complex.chain.rank(degree) != target.complex.chain.rank(degree):
            raise ValueError("a named move changed the objectwise chain rank")
        target_labels = target.complex.chain.basis.get(degree, ())
        target_index = {label: index for index, label in enumerate(target_labels)}
        if len(target_index) != len(target_labels):
            raise ValueError("the target move basis has duplicate provenance labels")
        matrix = sp.zeros(
            target.complex.chain.rank(degree), source.complex.chain.rank(degree)
        )
        for column, label in enumerate(source.complex.chain.basis.get(degree, ())):
            part_name, part_label = label
            mapped_label = label
            if part_name == "coefficient":
                if (type(part_label) is not tuple or len(part_label) != 3
                        or part_label[0] != "coefficient-face"):
                    raise ValueError("the coefficient basis lost face provenance")
                _, face, grade = part_label
                if face not in face_map or _triangle_grade(face_map[face]) != grade:
                    raise ValueError("the flip does not preserve a face multigrade")
                mapped_label = (
                    "coefficient",
                    ("coefficient-face", face_map[face], grade),
                )
            if mapped_label not in target_index:
                raise ValueError("a source basis label has no target occurrence")
            matrix[target_index[mapped_label], column] = 1
        if matrix.rows != matrix.cols or matrix.T * matrix != sp.eye(matrix.cols):
            raise ValueError("the move basis correspondence is not a permutation")
        components[degree] = _immutable(matrix)
    forward_chain = ChainMap(
        source.complex.chain, target.complex.chain, components
    )
    inverse_chain = ChainMap(
        target.complex.chain,
        source.complex.chain,
        {degree: matrix.T for degree, matrix in components.items()},
    )
    return (
        FilteredChainMap(source.complex, target.complex, forward_chain),
        FilteredChainMap(target.complex, source.complex, inverse_chain),
    )


def _chain_maps_equal(left: FilteredChainMap, right: FilteredChainMap) -> bool:
    if left.source != right.source or left.target != right.target:
        return False
    degrees = set(left.source.chain.ranks) | set(left.target.chain.ranks)
    return all(
        left.chain_map.component(degree) == right.chain_map.component(degree)
        for degree in degrees
    )


@dataclass(frozen=True)
class FilteredMoveCertificate:
    generator: MoveGenerator
    source: FilteredObject
    target: FilteredObject
    forward: FilteredChainMap
    inverse: FilteredChainMap
    source_homotopy: Mapping[int, sp.ImmutableMatrix]
    target_homotopy: Mapping[int, sp.ImmutableMatrix]
    rewrite_naturality: bool
    defect_naturality: bool

    def verifies(self) -> bool:
        try:
            category = build_named_move_category()
            canonical = {
                generator.name: generator for generator in category.generators
            }.get(self.generator.name)
            if canonical is None or self.generator != canonical:
                return False
            if (self.source.presentation != category.objects[self.generator.source]
                    or self.target.presentation
                    != category.objects[self.generator.target]):
                return False
            expected_forward, expected_inverse = _move_filtered_isomorphism(
                self.generator, self.source, self.target
            )
            if (not _chain_maps_equal(self.forward, expected_forward)
                    or not _chain_maps_equal(self.inverse, expected_inverse)):
                return False
            inverse_forward = compose_chain_maps(
                self.inverse.chain_map, self.forward.chain_map
            )
            forward_inverse = compose_chain_maps(
                self.forward.chain_map, self.inverse.chain_map
            )
            source_identity = identity_chain_map(self.source.complex.chain)
            target_identity = identity_chain_map(self.target.complex.chain)
            rewrite_naturality = _strict_naturality(
                self.forward, self.source, self.target, "rewrite"
            )
            defect_naturality = _strict_naturality(
                self.forward, self.source, self.target, "defect"
            )
            return (
                self.forward.source == self.source.complex
                and self.forward.target == self.target.complex
                and self.inverse.source == self.target.complex
                and self.inverse.target == self.source.complex
                and self.forward.verifies()
                and self.inverse.verifies()
                and all(
                    inverse_forward.component(degree)
                    == source_identity.component(degree)
                    for degree in self.source.complex.chain.degrees
                )
                and all(
                    forward_inverse.component(degree)
                    == target_identity.component(degree)
                    for degree in self.target.complex.chain.degrees
                )
                and self.source_homotopy == {}
                and self.target_homotopy == {}
                and verify_chain_homotopy(
                    source_identity, inverse_forward, self.source_homotopy
                )
                and verify_chain_homotopy(
                    target_identity, forward_inverse, self.target_homotopy
                )
                and _filtered_homotopy(
                    self.source.complex, self.source_homotopy
                )
                and _filtered_homotopy(
                    self.target.complex, self.target_homotopy
                )
                and type(self.rewrite_naturality) is bool
                and self.rewrite_naturality == rewrite_naturality is True
                and type(self.defect_naturality) is bool
                and self.defect_naturality == defect_naturality is True
            )
        except Exception:
            return False


@dataclass(frozen=True)
class EqualPhiSeparator:
    left: int
    right: int
    phi: sp.Expr
    left_component: int
    right_component: int
    left_height: int
    right_height: int
    left_signature: tuple
    right_signature: tuple

    def verifies(self) -> bool:
        try:
            category = build_named_move_category()
            left = _validate_index(self.left, size=14, field_name="left object")
            right = _validate_index(self.right, size=14, field_name="right object")
            if left >= right:
                return False
            left_object = build_filtered_object(left)
            right_object = build_filtered_object(right)
            return (
                self.left_component == category.objects[left].component
                and self.right_component == category.objects[right].component
                and self.left_component != self.right_component
                and sp.expand(category.objects[left].phi - self.phi) == 0
                and sp.expand(category.objects[right].phi - self.phi) == 0
                and self.left_height == category.objects[left].semantic_height
                and self.right_height == category.objects[right].semantic_height
                and self.left_signature
                == left_object.filtered_homology_signature
                and self.right_signature
                == right_object.filtered_homology_signature
                and self.left_signature != self.right_signature
                and self.left_height != self.right_height
            )
        except Exception:
            return False


@dataclass(frozen=True)
class FilteredFunctor:
    category: NamedMoveCategory
    objects: tuple[FilteredObject, ...]
    generator_maps: Mapping[str, FilteredMoveCertificate]
    separators: tuple[EqualPhiSeparator, ...]

    def map_morphism(self, source: int, target: int) -> FilteredChainMap:
        morphism = self.category.morphism(source, target)
        if not morphism.generator_word:
            return _identity_filtered_between(
                self.objects[source].complex, self.objects[target].complex
            )
        return self.generator_maps[morphism.generator_word[0]].forward

    def verifies(self) -> bool:
        try:
            canonical_category = build_named_move_category()
            if (not self.category.verifies()
                    or self.category.objects != canonical_category.objects
                    or self.category.occurrences != canonical_category.occurrences
                    or self.category.generators != canonical_category.generators
                    or self.category.morphisms != canonical_category.morphisms
                    or len(self.objects) != 14
                    or tuple(obj.presentation for obj in self.objects)
                    != self.category.objects):
                return False
            expected_names = {
                generator.name for generator in self.category.generators
            }
            if set(self.generator_maps) != expected_names:
                return False
            for name, certificate in self.generator_maps.items():
                if certificate.generator.name != name:
                    return False
            expected_separators: list[EqualPhiSeparator] = []
            for left in range(14):
                for right in range(left + 1, 14):
                    left_presentation = self.category.objects[left]
                    right_presentation = self.category.objects[right]
                    if (sp.expand(
                            left_presentation.phi - right_presentation.phi) == 0
                            and left_presentation.component
                            != right_presentation.component
                            and self.objects[left].filtered_homology_signature
                            != self.objects[right].filtered_homology_signature):
                        expected_separators.append(EqualPhiSeparator(
                            left,
                            right,
                            left_presentation.phi,
                            left_presentation.component,
                            right_presentation.component,
                            left_presentation.semantic_height,
                            right_presentation.semantic_height,
                            self.objects[left].filtered_homology_signature,
                            self.objects[right].filtered_homology_signature,
                        ))
            if self.separators != tuple(expected_separators):
                return False
            if not all(obj.verifies() for obj in self.objects):
                return False
            for certificate in self.generator_maps.values():
                if not certificate.verifies():
                    return False
            if not all(separator.verifies() for separator in self.separators):
                return False
            mapped: dict[tuple[int, int], FilteredChainMap] = {}
            for morphism in self.category.morphisms:
                move = self.map_morphism(morphism.source, morphism.target)
                if (move.source != self.objects[morphism.source].complex
                        or move.target != self.objects[morphism.target].complex
                        or not move.verifies()):
                    return False
                mapped[(morphism.source, morphism.target)] = move
                if morphism.source == morphism.target:
                    expected_identity = _identity_filtered_between(
                        self.objects[morphism.source].complex,
                        self.objects[morphism.target].complex,
                    )
                    if not _chain_maps_equal(move, expected_identity):
                        return False
            # Exhaust all 26 composable pairs and enforce the functor law,
            # including each generator/inverse composite.
            for before in self.category.morphisms:
                for after in self.category.morphisms:
                    if before.target != after.source:
                        continue
                    composite = self.category.compose(after, before)
                    composed_map = FilteredChainMap(
                        mapped[(before.source, before.target)].source,
                        mapped[(after.source, after.target)].target,
                        compose_chain_maps(
                            mapped[(after.source, after.target)].chain_map,
                            mapped[(before.source, before.target)].chain_map,
                        ),
                    )
                    if not _chain_maps_equal(
                            composed_map,
                            mapped[(composite.source, composite.target)]):
                        return False
            return True
        except Exception:
            return False


def _strict_naturality(
    move: FilteredChainMap,
    source_object: FilteredObject,
    target_object: FilteredObject,
    source_name: str,
) -> bool:
    left_embedding = source_embedding(source_object, source_name)
    right_embedding = source_embedding(target_object, source_name)
    left = compose_chain_maps(move.chain_map, left_embedding.map.chain_map)
    right = right_embedding.map.chain_map
    return all(
        left.component(degree) == right.component(degree)
        for degree in set(left.source.ranks) | set(left.target.ranks)
    )


@lru_cache(maxsize=8)
def build_filtered_functor(
    defect_presentation: str = "full",
) -> FilteredFunctor:
    """Build all fourteen objects first, then all four generator maps."""

    category = build_named_move_category()
    objects = tuple(
        build_filtered_object(index, defect_presentation)
        for index in range(14)
    )
    generator_maps: dict[str, FilteredMoveCertificate] = {}
    for generator in category.generators:
        source = objects[generator.source]
        target = objects[generator.target]
        forward, inverse = _move_filtered_isomorphism(
            generator, source, target
        )
        certificate = FilteredMoveCertificate(
            generator,
            source,
            target,
            forward,
            inverse,
            {},
            {},
            _strict_naturality(forward, source, target, "rewrite"),
            _strict_naturality(forward, source, target, "defect"),
        )
        if not certificate.verifies():
            raise AssertionError(f"filtered move certificate {generator.name} failed")
        generator_maps[generator.name] = certificate

    separators: list[EqualPhiSeparator] = []
    for left in range(14):
        for right in range(left + 1, 14):
            left_presentation = category.objects[left]
            right_presentation = category.objects[right]
            if (sp.expand(left_presentation.phi - right_presentation.phi) == 0
                    and left_presentation.component != right_presentation.component):
                separator = EqualPhiSeparator(
                    left,
                    right,
                    left_presentation.phi,
                    left_presentation.component,
                    right_presentation.component,
                    left_presentation.semantic_height,
                    right_presentation.semantic_height,
                    objects[left].filtered_homology_signature,
                    objects[right].filtered_homology_signature,
                )
                if separator.verifies():
                    separators.append(separator)
    result = FilteredFunctor(
        category, objects, generator_maps, tuple(separators)
    )
    if not result.verifies():
        raise AssertionError("the named objectwise filtered functor failed")
    return result


def _lift_retraction_to_objects(
    small: FilteredObject,
    large: FilteredObject,
    part_name: str,
    part_retraction: FilteredRetraction,
) -> FilteredRetraction:
    inclusion_components: dict[int, sp.ImmutableMatrix] = {}
    projection_components: dict[int, sp.ImmutableMatrix] = {}
    part_names = ("coefficient", "rewrite", "defect")
    for degree in set(small.complex.chain.ranks) | set(large.complex.chain.ranks):
        inclusion = sp.zeros(
            large.complex.chain.rank(degree), small.complex.chain.rank(degree)
        )
        projection = sp.zeros(
            small.complex.chain.rank(degree), large.complex.chain.rank(degree)
        )
        for name in part_names:
            small_rank = (
                small.coefficient.complex.rank(degree) if name == "coefficient"
                else (small.rewrite_source.filtered.chain.rank(degree)
                      if name == "rewrite"
                      else small.defect_source.filtered.chain.rank(degree))
            )
            large_rank = (
                large.coefficient.complex.rank(degree) if name == "coefficient"
                else (large.rewrite_source.filtered.chain.rank(degree)
                      if name == "rewrite"
                      else large.defect_source.filtered.chain.rank(degree))
            )
            row_large = large.offsets[name].get(degree, 0)
            column_small = small.offsets[name].get(degree, 0)
            row_small = small.offsets[name].get(degree, 0)
            column_large = large.offsets[name].get(degree, 0)
            if name == part_name:
                inc_block = part_retraction.inclusion.chain_map.component(degree)
                proj_block = part_retraction.projection.chain_map.component(degree)
            else:
                if small_rank != large_rank:
                    raise ValueError("an unchanged direct-sum part changed rank")
                inc_block = proj_block = _eye(small_rank)
            _copy_block(inclusion, inc_block, row_large, column_small)
            _copy_block(projection, proj_block, row_small, column_large)
        inclusion_components[degree] = _immutable(inclusion)
        projection_components[degree] = _immutable(projection)
    inclusion = FilteredChainMap(
        small.complex,
        large.complex,
        ChainMap(small.complex.chain, large.complex.chain, inclusion_components),
    )
    projection = FilteredChainMap(
        large.complex,
        small.complex,
        ChainMap(large.complex.chain, small.complex.chain, projection_components),
    )
    homotopy: dict[int, sp.ImmutableMatrix] = {}
    for degree, part_homotopy in part_retraction.homotopy.items():
        matrix = sp.zeros(
            large.complex.chain.rank(degree + 1),
            large.complex.chain.rank(degree),
        )
        _copy_block(
            matrix,
            part_homotopy,
            large.offsets[part_name].get(degree + 1, 0),
            large.offsets[part_name].get(degree, 0),
        )
        homotopy[degree] = _immutable(matrix)
    result = FilteredRetraction(
        small.complex, large.complex, inclusion, projection, homotopy
    )
    if not result.verifies():
        raise AssertionError("direct-sum filtered retraction failed")
    return result


def coefficient_pair_retraction(
    index: int, grade: tuple[int, int] = (0, 0)
) -> tuple[FilteredObject, FilteredObject, FilteredRetraction]:
    """Insert one coefficient pair and lift Work-46's homotopy objectwise."""

    small = build_filtered_object(index)
    large = build_filtered_object(index, coefficient_pair_grade=grade)
    coefficient_certificate = stabilize_canceling_pair(
        small.coefficient.complex, low_degree=0, grade=grade
    )
    height = small.presentation.semantic_height
    small_filtered = FilteredComplex(
        coefficient_certificate.original,
        {
            degree: (height,) * coefficient_certificate.original.rank(degree)
            for degree in coefficient_certificate.original.degrees
        },
    )
    large_filtered = FilteredComplex(
        coefficient_certificate.stabilized,
        {
            degree: (height,) * coefficient_certificate.stabilized.rank(degree)
            for degree in coefficient_certificate.stabilized.degrees
        },
    )
    part_retraction = FilteredRetraction(
        small_filtered,
        large_filtered,
        FilteredChainMap(
            small_filtered, large_filtered, coefficient_certificate.inclusion
        ),
        FilteredChainMap(
            large_filtered, small_filtered, coefficient_certificate.projection
        ),
        coefficient_certificate.homotopy,
    )
    if not part_retraction.verifies():
        raise AssertionError("coefficient-pair filtered contraction failed")
    return small, large, _lift_retraction_to_objects(
        small, large, "coefficient", part_retraction
    )


def tietze_object_retraction(
    index: int,
) -> tuple[FilteredObject, FilteredObject, FilteredRetraction]:
    """Compare the two Work-53 occurrence-equivalent object presentations."""

    small = build_filtered_object(index, "compressed")
    large = build_filtered_object(index, "full")
    height = small.presentation.semantic_height
    part = defect_tietze_retraction()
    shifted_part = FilteredRetraction(
        part.small.shifted(height),
        part.large.shifted(height),
        FilteredChainMap(
            part.small.shifted(height),
            part.large.shifted(height),
            part.inclusion.chain_map,
        ),
        FilteredChainMap(
            part.large.shifted(height),
            part.small.shifted(height),
            part.projection.chain_map,
        ),
        part.homotopy,
    )
    if not shifted_part.verifies():
        raise AssertionError("shifted Tietze retraction failed")
    return small, large, _lift_retraction_to_objects(
        small, large, "defect", shifted_part
    )


def permutation_covariance(
    complex_: FilteredComplex,
    permutations: Mapping[int, Sequence[int]],
) -> FilteredIsomorphism:
    """Transport filtration labels through an arbitrary degreewise basis order."""

    if any(type(degree) is not int for degree in permutations):
        raise TypeError("permutation degrees must be literal integers")
    for degree, order in permutations.items():
        if isinstance(order, (str, bytes)):
            raise TypeError("a basis permutation must be an index sequence")
        if any(type(index) is not int for index in tuple(order)):
            raise TypeError("permutation indices must be literal integers")
    certificate = permute_chain_basis(complex_.chain, permutations)
    target_filtration: dict[int, tuple[int, ...]] = {}
    for degree in complex_.chain.degrees:
        order = tuple(permutations.get(
            degree, tuple(range(complex_.chain.rank(degree)))
        ))
        target_filtration[degree] = tuple(
            complex_.filtration[degree][old_index] for old_index in order
        )
    target = FilteredComplex(
        certificate.permuted, target_filtration, complex_.direction
    )
    result = FilteredIsomorphism(
        complex_,
        target,
        FilteredChainMap(complex_, target, certificate.forward),
        FilteredChainMap(target, complex_, certificate.inverse),
    )
    if not result.verifies():
        raise AssertionError("filtered basis covariance failed")
    return result


def sign_gauge_covariance(
    complex_: FilteredComplex,
    signs: Mapping[int, Sequence[int]],
) -> FilteredIsomorphism:
    """Conjugate every differential by a diagonal integral sign gauge."""

    if any(type(degree) is not int for degree in signs):
        raise TypeError("sign-gauge degrees must be literal integers")
    if set(signs) - set(complex_.chain.ranks):
        raise ValueError("sign gauge supplied in an absent degree")
    gauges: dict[int, sp.ImmutableMatrix] = {}
    for degree in complex_.chain.degrees:
        values = tuple(signs.get(
            degree, (1,) * complex_.chain.rank(degree)
        ))
        if len(values) != complex_.chain.rank(degree) or any(
                type(value) is not int or value not in (-1, 1) for value in values):
            raise ValueError("every gauge entry must be a literal sign")
        gauges[degree] = _immutable(sp.diag(*values)) if values else _zero(0, 0)
    boundaries: dict[int, sp.ImmutableMatrix] = {}
    for degree in complex_.chain.degrees:
        value = (
            gauges.get(degree - 1, _eye(complex_.chain.rank(degree - 1)))
            * complex_.chain.differential(degree)
            * gauges[degree]
        )
        if value != _zero(value.rows, value.cols):
            boundaries[degree] = _immutable(value)
    target_chain = IntegralChainComplex(
        dict(complex_.chain.ranks),
        boundaries,
        dict(complex_.chain.basis),
    )
    target = FilteredComplex(
        target_chain, dict(complex_.filtration), complex_.direction
    )
    forward_chain = ChainMap(complex_.chain, target_chain, gauges)
    inverse_chain = ChainMap(target_chain, complex_.chain, gauges)
    result = FilteredIsomorphism(
        complex_,
        target,
        FilteredChainMap(complex_, target, forward_chain),
        FilteredChainMap(target, complex_, inverse_chain),
    )
    if not result.verifies():
        raise AssertionError("integral sign-gauge covariance failed")
    return result


def field_rank_comparison(
    source: OccurrenceSource,
    primes: Sequence[int] = (2, 3, 5),
) -> Mapping[str, tuple[int, int, int]]:
    """Compare Smith ranks over ``ZZ`` with ``QQ`` and selected prime fields."""

    from sage.all import GF, QQ, ZZ, is_prime, matrix

    if not isinstance(source, OccurrenceSource) or not source.verifies():
        raise ValueError("field comparison requires a replayed occurrence source")
    if isinstance(primes, (str, bytes)):
        raise TypeError("primes must be a sequence of prime integers")
    frozen_primes = tuple(primes)
    if any(type(prime) is not int or not is_prime(prime)
           for prime in frozen_primes):
        raise ValueError("characteristics must be literal prime integers")
    integral_matrices = []
    for degree in (1, 2, 3):
        value = source.filtered.chain.differential(degree)
        integral_matrices.append(matrix(
            ZZ, value.rows, value.cols, [int(entry) for entry in value]
        ))
    report: dict[str, tuple[int, int, int]] = {
        "ZZ (Smith)": tuple(len(diagonal)
                            for diagonal in source.profile.smith_diagonals),
        "QQ": tuple(int(value.change_ring(QQ).rank())
                    for value in integral_matrices),
    }
    for prime in frozen_primes:
        field = GF(prime)
        report[f"GF({prime})"] = tuple(
            int(value.change_ring(field).rank()) for value in integral_matrices
        )
    expected = source.profile.boundary_ranks
    if any(ranks != expected for ranks in report.values()):
        raise ArithmeticError("a source boundary loses rank after base change")
    return report
