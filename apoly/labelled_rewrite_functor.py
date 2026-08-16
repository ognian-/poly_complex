"""Work 95 -- an honest bounded pointed-injection rewrite-chain functor.

The Work-73 rewrite tower has structural occurrence paths but no finite-set
labels, so its three bound inclusions are not renamed an ``FI`` action here.
Instead this module rebuilds the repaired Work-72 ground square over a finite
pointed label set.  Every non-basepoint label carries one independent copy of
the exact three-term, three-edge, one-filler chain; the basepoint is inert.

A basepoint-preserving injection relabels the active copies.  Python's exact
domain is the concrete category ``FI_*^str`` of finite pointed string sets;
no skeleton or equivalence with all finite pointed sets is asserted.  The resulting
coordinate inclusions are genuine maps in degrees zero, one, and two.  Their
identity, composition, and boundary-naturality laws are exposed as generic
methods accepting arbitrary validated finite pointed sets and injections.
The exhaustive sets of cardinality at most three are retained only as a
regression panel, never as the proof of those generic laws.

This bounded functor is not claimed finitely generated and no representation
stability statement is made.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
import inspect
from itertools import permutations
from pathlib import Path
from typing import Iterable, Sequence

from .polygraphic_resolution import IntegerMatrix, SourcePin


__all__ = [
    "FROZEN_WORK72_SOURCE_SHA256", "FROZEN_WORK73_SOURCE_SHA256",
    "FROZEN_WORK49_SOURCE_SHA256", "FROZEN_WORK50_SOURCE_SHA256",
    "FinitePointedSet", "PointedInjection", "LabelledCoordinate",
    "LabelledRewriteComplex", "LabelledChainMap", "GenericFIStarLaws",
    "SmallFIStarRegression", "UnlabelledWork73Obstruction",
    "RepresentationStabilityDisposition", "LabelledFIStarFunctor",
    "LabelledRewriteCampaign", "finite_pointed_set", "pointed_injection",
    "identity_injection", "compose_injections", "all_pointed_injections",
    "build_labelled_complex", "build_labelled_chain_map",
    "replay_unlabelled_work73", "build_labelled_fi_star_campaign",
]


FROZEN_WORK72_SOURCE_SHA256 = (
    "e2a52a0af86a18f346b555e3a0ad4b3ddbcbf2164abe7effa2dce6eed6c606e5"
)
FROZEN_WORK73_SOURCE_SHA256 = (
    "46feefdb5f7c227efcc419db5e15a752c19789736fe4461d66278b95cbcb90b6"
)
FROZEN_WORK49_SOURCE_SHA256 = (
    "32afb8cf0ff71cff4dcc70286ed655b8c5f539ff6dd864e848c9b9a86c9413f2"
)
FROZEN_WORK50_SOURCE_SHA256 = (
    "99e4817c14502620daee25ac1fc51711a1b0fa5e1195e537248581e16b2a6d60"
)


def _work72_source_pin() -> SourcePin:
    return SourcePin(
        "apoly.coherence_modulo", "apoly/coherence_modulo.py",
        FROZEN_WORK72_SOURCE_SHA256,
        "repaired bounded ground-square template",
    )


def _work73_source_pin() -> SourcePin:
    return SourcePin(
        "apoly.rewrite_functoriality", "apoly/rewrite_functoriality.py",
        FROZEN_WORK73_SOURCE_SHA256,
        "unlabelled three-bound obstruction",
    )


def _work73_tower_source_pins() -> tuple[SourcePin, ...]:
    return (
        SourcePin(
            "apoly.rewrite_tower", "apoly/rewrite_tower.py",
            FROZEN_WORK49_SOURCE_SHA256, "three exact bounded chain objects",
        ),
        SourcePin(
            "apoly.polygraph3", "apoly/polygraph3.py",
            FROZEN_WORK50_SOURCE_SHA256, "natural three-cell tower",
        ),
    )


def _digest(payload: object) -> str:
    return sha256(repr(payload).encode("utf-8")).hexdigest()


def _module_digest(module: object) -> str:
    path = inspect.getsourcefile(module)
    if path is None:
        raise ValueError("a source pin needs one filesystem-backed module")
    return sha256(Path(path).read_bytes()).hexdigest()


@dataclass(frozen=True, order=True)
class FinitePointedSet:
    """An object of the concrete category of finite pointed string sets.

    Point strings are the literal carrier so morphisms can be replayed.  The
    basepoint is required to be the first coordinate and active strings are in
    canonical lexical order.
    """

    points: tuple[str, ...]
    basepoint: str

    def __post_init__(self) -> None:
        if (
            type(self.points) is not tuple or not self.points
            or any(type(point) is not str or not point for point in self.points)
            or len(set(self.points)) != len(self.points)
        ):
            raise ValueError("a finite pointed set needs unique nonempty names")
        if self.basepoint != self.points[0]:
            raise ValueError("the basepoint must be the first coordinate")
        if tuple(sorted(self.points[1:])) != self.points[1:]:
            raise ValueError("active point names must be canonical")

    @property
    def active_points(self) -> tuple[str, ...]:
        return self.points[1:]


def finite_pointed_set(
    active_points: Iterable[str], *, basepoint: str = "*",
) -> FinitePointedSet:
    if isinstance(active_points, (str, bytes)):
        raise TypeError("active points must be a finite collection, not one string")
    active = tuple(sorted(tuple(active_points)))
    if basepoint in active:
        raise ValueError("the inert basepoint cannot also be active")
    return FinitePointedSet((basepoint,) + active, basepoint)


@dataclass(frozen=True, order=True)
class PointedInjection:
    source: FinitePointedSet
    target: FinitePointedSet
    images: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.source) is not FinitePointedSet \
                or type(self.target) is not FinitePointedSet:
            raise TypeError("an FI_*^str arrow needs two finite pointed string sets")
        if type(self.images) is not tuple or len(self.images) != len(self.source.points):
            raise ValueError("an FI_*^str arrow needs one image per source point")
        if any(type(value) is not str or value not in self.target.points
               for value in self.images):
            raise ValueError("an FI_*^str image lies outside its target")
        if self.images[0] != self.target.basepoint:
            raise ValueError("an FI_*^str arrow must preserve the basepoint")
        if len(set(self.images)) != len(self.images):
            raise ValueError("an FI_*^str arrow must be injective")

    def apply(self, point: str) -> str:
        try:
            return self.images[self.source.points.index(point)]
        except ValueError as error:
            raise KeyError(point) from error


def pointed_injection(
    source: FinitePointedSet, target: FinitePointedSet,
    active_images: Sequence[str],
) -> PointedInjection:
    if isinstance(active_images, (str, bytes)):
        raise TypeError("active images must be a finite sequence, not one string")
    return PointedInjection(
        source, target, (target.basepoint,) + tuple(active_images)
    )


def identity_injection(object_: FinitePointedSet) -> PointedInjection:
    return PointedInjection(object_, object_, object_.points)


def compose_injections(
    after: PointedInjection, before: PointedInjection,
) -> PointedInjection:
    """Return ``after o before`` with exact endpoint checks."""

    if before.target != after.source:
        raise ValueError("FI_*^str arrows do not compose at unequal objects")
    return PointedInjection(
        before.source, after.target,
        tuple(after.apply(before.apply(point)) for point in before.source.points),
    )


def all_pointed_injections(
    source: FinitePointedSet, target: FinitePointedSet,
) -> tuple[PointedInjection, ...]:
    if len(source.active_points) > len(target.active_points):
        return ()
    return tuple(
        pointed_injection(source, target, images)
        for images in permutations(target.active_points, len(source.active_points))
    )


@dataclass(frozen=True, order=True)
class LabelledCoordinate:
    label: str
    local_identifier: str

    def __post_init__(self) -> None:
        if not self.label or not self.local_identifier:
            raise ValueError("a labelled coordinate needs label and local id")


@dataclass(frozen=True)
class LabelledRewriteComplex:
    labels: FinitePointedSet
    coefficient_ring: str
    vertex_basis: tuple[LabelledCoordinate, ...]
    edge_basis: tuple[LabelledCoordinate, ...]
    filler_basis: tuple[LabelledCoordinate, ...]
    d1: IntegerMatrix
    d2: IntegerMatrix
    basepoint_inert: bool
    template_digest: str
    complex_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-labelled-work72-complex-v1", self.labels,
            self.coefficient_ring, self.vertex_basis, self.edge_basis,
            self.filler_basis, self.d1, self.d2, self.basepoint_inert,
            self.template_digest,
        )

    def verifies(self) -> bool:
        from . import coherence_modulo as work72

        template = work72.candidate_fixture(attach_missing_cell=True)
        td1, td2 = work72.boundary_matrices(template)
        vertices = tuple(
            LabelledCoordinate(label, row.identifier)
            for label in self.labels.active_points for row in template.vertices
        )
        edges = tuple(
            LabelledCoordinate(label, row.identifier)
            for label in self.labels.active_points for row in template.edges
        )
        fillers = tuple(
            LabelledCoordinate(label, row.identifier)
            for label in self.labels.active_points for row in template.cells
        )
        return (
            self.coefficient_ring == "ZZ"
            and self.vertex_basis == vertices
            and self.edge_basis == edges
            and self.filler_basis == fillers
            and self.d1 == _block_repeat(_integer_matrix(td1), len(self.labels.active_points))
            and self.d2 == _block_repeat(_integer_matrix(td2), len(self.labels.active_points))
            and self.d1.multiply(self.d2)
            == IntegerMatrix.zero(len(vertices), len(fillers))
            and self.basepoint_inert is True
            and all(row.label != self.labels.basepoint
                    for row in vertices + edges + fillers)
            and self.template_digest == FROZEN_WORK72_SOURCE_SHA256
            and _module_digest(work72) == FROZEN_WORK72_SOURCE_SHA256
            and self.complex_digest == _digest(self.canonical_payload)
        )


def _integer_matrix(matrix: object) -> IntegerMatrix:
    rows = int(matrix.rows)
    columns = int(matrix.cols)
    return IntegerMatrix(
        rows, columns,
        tuple(tuple(int(matrix[row, column]) for column in range(columns))
              for row in range(rows)),
    )


def _block_repeat(block: IntegerMatrix, count: int) -> IntegerMatrix:
    if type(count) is not int or count < 0:
        raise ValueError("a block multiplicity is a nonnegative integer")
    rows, columns = block.nrows * count, block.ncols * count
    return IntegerMatrix(
        rows, columns,
        tuple(tuple(
            block.entries[row % block.nrows][column % block.ncols]
            if block.nrows and block.ncols and row // block.nrows == column // block.ncols
            else 0
            for column in range(columns)
        ) for row in range(rows)),
    )


@lru_cache(maxsize=None)
def build_labelled_complex(labels: FinitePointedSet) -> LabelledRewriteComplex:
    from . import coherence_modulo as work72

    template = work72.candidate_fixture(attach_missing_cell=True)
    d1, d2 = work72.boundary_matrices(template)
    vertex_basis = tuple(
        LabelledCoordinate(label, row.identifier)
        for label in labels.active_points for row in template.vertices
    )
    edge_basis = tuple(
        LabelledCoordinate(label, row.identifier)
        for label in labels.active_points for row in template.edges
    )
    filler_basis = tuple(
        LabelledCoordinate(label, row.identifier)
        for label in labels.active_points for row in template.cells
    )
    provisional = LabelledRewriteComplex(
        labels, "ZZ", vertex_basis, edge_basis, filler_basis,
        _block_repeat(_integer_matrix(d1), len(labels.active_points)),
        _block_repeat(_integer_matrix(d2), len(labels.active_points)),
        True, FROZEN_WORK72_SOURCE_SHA256, "",
    )
    result = LabelledRewriteComplex(
        provisional.labels, provisional.coefficient_ring,
        provisional.vertex_basis, provisional.edge_basis,
        provisional.filler_basis, provisional.d1, provisional.d2,
        provisional.basepoint_inert, provisional.template_digest,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the labelled Work-72 complex failed replay")
    return result


def _coordinate_inclusion(
    source: tuple[LabelledCoordinate, ...],
    target: tuple[LabelledCoordinate, ...], arrow: PointedInjection,
) -> IntegerMatrix:
    target_index = {row: index for index, row in enumerate(target)}
    columns = []
    for coordinate in source:
        image = LabelledCoordinate(
            arrow.apply(coordinate.label), coordinate.local_identifier
        )
        column = [0] * len(target)
        column[target_index[image]] = 1
        columns.append(tuple(column))
    return IntegerMatrix.from_columns(len(target), tuple(columns))


@dataclass(frozen=True)
class LabelledChainMap:
    arrow: PointedInjection
    f0: IntegerMatrix
    f1: IntegerMatrix
    f2: IntegerMatrix
    d1_naturality: bool
    d2_naturality: bool
    positive_coordinate_inclusions: bool
    map_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-labelled-chain-map-v1", self.arrow, self.f0, self.f1,
            self.f2, self.d1_naturality, self.d2_naturality,
            self.positive_coordinate_inclusions,
        )

    def verifies(self) -> bool:
        source = build_labelled_complex(self.arrow.source)
        target = build_labelled_complex(self.arrow.target)
        expected = (
            _coordinate_inclusion(source.vertex_basis, target.vertex_basis, self.arrow),
            _coordinate_inclusion(source.edge_basis, target.edge_basis, self.arrow),
            _coordinate_inclusion(source.filler_basis, target.filler_basis, self.arrow),
        )
        natural1 = target.d1.multiply(self.f1) == self.f0.multiply(source.d1)
        natural2 = target.d2.multiply(self.f2) == self.f1.multiply(source.d2)
        return (
            (self.f0, self.f1, self.f2) == expected
            and self.d1_naturality is natural1 is True
            and self.d2_naturality is natural2 is True
            and self.positive_coordinate_inclusions is True
            and all(_is_positive_coordinate_inclusion(matrix)
                    for matrix in (self.f0, self.f1, self.f2))
            and self.map_digest == _digest(self.canonical_payload)
        )


def _is_positive_coordinate_inclusion(matrix: IntegerMatrix) -> bool:
    images = []
    for column in range(matrix.ncols):
        support = tuple(row for row in range(matrix.nrows)
                        if matrix.entries[row][column])
        if len(support) != 1 or matrix.entries[support[0]][column] != 1:
            return False
        images.append(support[0])
    return len(set(images)) == len(images)


@lru_cache(maxsize=None)
def build_labelled_chain_map(arrow: PointedInjection) -> LabelledChainMap:
    source, target = build_labelled_complex(arrow.source), build_labelled_complex(arrow.target)
    f0 = _coordinate_inclusion(source.vertex_basis, target.vertex_basis, arrow)
    f1 = _coordinate_inclusion(source.edge_basis, target.edge_basis, arrow)
    f2 = _coordinate_inclusion(source.filler_basis, target.filler_basis, arrow)
    provisional = LabelledChainMap(
        arrow, f0, f1, f2,
        target.d1.multiply(f1) == f0.multiply(source.d1),
        target.d2.multiply(f2) == f1.multiply(source.d2),
        True, "",
    )
    result = LabelledChainMap(
        provisional.arrow, provisional.f0, provisional.f1, provisional.f2,
        provisional.d1_naturality, provisional.d2_naturality,
        provisional.positive_coordinate_inclusions,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("an FI_*^str relabelling failed a chain square")
    return result


def _matrix_composite(
    after: LabelledChainMap, before: LabelledChainMap, degree: int,
) -> IntegerMatrix:
    return getattr(after, f"f{degree}").multiply(getattr(before, f"f{degree}"))


@dataclass(frozen=True)
class GenericFIStarLaws:
    quantified_objects: str
    quantified_morphisms: str
    coordinate_formula: str
    identity_law_executable: bool
    composition_law_executable: bool
    chain_naturality_executable: bool
    lean_theorems: tuple[str, ...]
    finite_regression_used_as_proof: bool

    def verifies(self) -> bool:
        return (
            type(self.lean_theorems) is tuple
            and all(type(value) is str for value in self.lean_theorems)
            and self.quantified_objects
            == "all validated finite pointed string sets in the concrete category FI_*^str"
            and self.quantified_morphisms
            == "all validated basepoint-preserving injections"
            and self.coordinate_formula == "(label,slot) maps to (f(label),slot)"
            and self.identity_law_executable is True
            and self.composition_law_executable is True
            and self.chain_naturality_executable is True
            and self.lean_theorems == (
                "relabel_id", "relabel_comp", "d1_relabel_natural",
                "d2_relabel_natural", "fiStar_relabel_id",
                "fiStar_relabel_comp", "fiStar_d1_relabel_natural",
                "fiStar_d2_relabel_natural", "work72_d1d2",
            )
            and self.finite_regression_used_as_proof is False
        )


class LabelledFIStarFunctor:
    """Executable functor on arbitrary constructor-validated ``FI_*^str`` data."""

    @staticmethod
    def object(object_: FinitePointedSet) -> LabelledRewriteComplex:
        return build_labelled_complex(object_)

    @staticmethod
    def morphism(arrow: PointedInjection) -> LabelledChainMap:
        return build_labelled_chain_map(arrow)

    @classmethod
    def identity_law(cls, object_: FinitePointedSet) -> bool:
        map_ = cls.morphism(identity_injection(object_))
        return all(
            getattr(map_, f"f{degree}")
            == IntegerMatrix.identity(len(getattr(cls.object(object_), basis)))
            for degree, basis in (
                (0, "vertex_basis"), (1, "edge_basis"), (2, "filler_basis")
            )
        )

    @classmethod
    def composition_law(
        cls, after: PointedInjection, before: PointedInjection,
    ) -> bool:
        composite = cls.morphism(compose_injections(after, before))
        after_map, before_map = cls.morphism(after), cls.morphism(before)
        return all(
            getattr(composite, f"f{degree}")
            == _matrix_composite(after_map, before_map, degree)
            for degree in range(3)
        )

    @classmethod
    def naturality_law(cls, arrow: PointedInjection) -> bool:
        return cls.morphism(arrow).verifies()


@dataclass(frozen=True)
class SmallFIStarRegression:
    objects: tuple[FinitePointedSet, ...]
    arrows: tuple[PointedInjection, ...]
    object_count: int
    arrow_count: int
    transposition_count: int
    composable_pair_count: int
    all_identities: bool
    all_compositions: bool
    all_chain_squares: bool
    regression_only: bool
    regression_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-small-fi-star-regression-v1", self.objects, self.arrows,
            self.object_count, self.arrow_count, self.transposition_count,
            self.composable_pair_count, self.all_identities,
            self.all_compositions, self.all_chain_squares,
            self.regression_only,
        )

    def verifies(self) -> bool:
        if not (
            type(self.objects) is tuple
            and all(type(row) is FinitePointedSet for row in self.objects)
            and type(self.arrows) is tuple
            and all(type(row) is PointedInjection for row in self.arrows)
        ):
            return False
        expected_arrows = tuple(
            arrow for source in self.objects for target in self.objects
            for arrow in all_pointed_injections(source, target)
        )
        pairs = tuple(
            (after, before) for before in self.arrows for after in self.arrows
            if before.target == after.source
        )
        transpositions = tuple(
            arrow for arrow in self.arrows
            if arrow.source == arrow.target
            and arrow.images[1:] != arrow.source.active_points
        )
        return (
            self.arrows == expected_arrows
            and self.object_count == len(self.objects) == 3
            and self.arrow_count == len(self.arrows) == 8
            and self.transposition_count == len(transpositions) == 1
            and self.composable_pair_count == len(pairs)
            and self.all_identities
            is all(LabelledFIStarFunctor.identity_law(row) for row in self.objects)
            is True
            and self.all_compositions
            is all(LabelledFIStarFunctor.composition_law(after, before)
                   for after, before in pairs)
            is True
            and self.all_chain_squares
            is all(LabelledFIStarFunctor.naturality_law(row) for row in self.arrows)
            is True
            and self.regression_only is True
            and self.regression_digest == _digest(self.canonical_payload)
        )


def _small_regression() -> SmallFIStarRegression:
    objects = (
        finite_pointed_set(()),
        finite_pointed_set(("a",)),
        finite_pointed_set(("a", "b")),
    )
    arrows = tuple(
        arrow for source in objects for target in objects
        for arrow in all_pointed_injections(source, target)
    )
    pairs = tuple(
        (after, before) for before in arrows for after in arrows
        if before.target == after.source
    )
    provisional = SmallFIStarRegression(
        objects, arrows, len(objects), len(arrows),
        sum(arrow.source == arrow.target
            and arrow.images[1:] != arrow.source.active_points for arrow in arrows),
        len(pairs),
        all(LabelledFIStarFunctor.identity_law(row) for row in objects),
        all(LabelledFIStarFunctor.composition_law(after, before)
            for after, before in pairs),
        all(LabelledFIStarFunctor.naturality_law(row) for row in arrows),
        True, "",
    )
    result = SmallFIStarRegression(
        provisional.objects, provisional.arrows, provisional.object_count,
        provisional.arrow_count, provisional.transposition_count,
        provisional.composable_pair_count, provisional.all_identities,
        provisional.all_compositions, provisional.all_chain_squares,
        provisional.regression_only, _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the small FI_*^str regression panel failed")
    return result


@lru_cache(maxsize=1)
def replay_unlabelled_work73() -> tuple[object, object]:
    """Rebuild the exact Work-73 functor and its natural three-cell tower."""

    from . import polygraph3 as work50
    from . import rewrite_functoriality as work73
    from . import rewrite_tower as work49

    pins = (
        (_module_digest(work49), FROZEN_WORK49_SOURCE_SHA256),
        (_module_digest(work50), FROZEN_WORK50_SOURCE_SHA256),
        (_module_digest(work73), FROZEN_WORK73_SOURCE_SHA256),
    )
    if any(actual != expected for actual, expected in pins):
        raise ValueError("the frozen Work-49/50/73 replay sources changed")
    rewrite_tower = work49.build_rewrite_tower(retain_h2_representatives=False)
    natural_tower = work50.build_natural_three_tower(rewrite_tower)
    campaign = work73.build_rewrite_functoriality_campaign(natural_tower)
    if not campaign.verifies(natural_tower):
        raise AssertionError("the exact Work-73 obstruction failed replay")
    return campaign, natural_tower


@dataclass(frozen=True)
class UnlabelledWork73Obstruction:
    source_pin: SourcePin
    tower_source_pins: tuple[SourcePin, ...]
    actual_category: str
    missing_label_field: bool
    naive_vertex_action: str
    naive_edge_action: str
    first_failed_square: str
    failure_bound: tuple[int, int]
    source_vertex: int
    first_edge: int
    second_edge: int
    first_target: int
    second_target: int
    residual: tuple[tuple[int, int], ...]
    rank_sequence: tuple[int, int, int]
    failure_digest: str
    surviving_functor_verified: bool
    fi_upgrade_rejected: bool
    obstruction_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-unlabelled-work73-obstruction-v1", self.source_pin,
            self.tower_source_pins, self.actual_category,
            self.missing_label_field,
            self.naive_vertex_action, self.naive_edge_action,
            self.first_failed_square, self.failure_bound, self.source_vertex,
            self.first_edge, self.second_edge, self.first_target,
            self.second_target, self.residual, self.rank_sequence,
            self.failure_digest, self.surviving_functor_verified,
            self.fi_upgrade_rejected,
        )

    def verifies(self) -> bool:
        if not (
            type(self.source_pin) is SourcePin
            and type(self.tower_source_pins) is tuple
            and all(type(pin) is SourcePin for pin in self.tower_source_pins)
        ):
            return False
        try:
            campaign, tower = replay_unlabelled_work73()
        except (ImportError, ArithmeticError, TypeError, ValueError, AssertionError):
            return False
        failure = campaign.symmetry_audit.failed_square
        return (
            self.source_pin == _work73_source_pin()
            and self.source_pin.verifies()
            and self.tower_source_pins == _work73_tower_source_pins()
            and all(pin.verifies() for pin in self.tower_source_pins)
            and campaign.verifies(tower)
            and self.actual_category
            == campaign.finite_functor.actual_category
            == "finite thin category on (4,3)<(5,3)<(5,4)"
            and self.missing_label_field is True
            and campaign.symmetry_audit.finite_set_label_field_present is False
            and self.naive_vertex_action == failure.vertex_action
            and self.naive_edge_action == failure.edge_action
            and self.first_failed_square == "d1 naturality"
            and self.failure_bound == failure.bound == (4, 3)
            and self.source_vertex == failure.source_vertex
            and self.first_edge == failure.first_edge
            and self.second_edge == failure.second_edge
            and self.first_target == failure.first_target
            and self.second_target == failure.second_target
            and self.residual == failure.residual
            and self.rank_sequence == campaign.symmetry_audit.rank_sequence
            == (21, 236, 339)
            and self.failure_digest == _digest(failure)
            and failure.d1_naturality is False
            and self.surviving_functor_verified is True
            and campaign.finite_functor.verifies(tower)
            and self.fi_upgrade_rejected is True
            and self.obstruction_digest == _digest(self.canonical_payload)
        )


@dataclass(frozen=True)
class RepresentationStabilityDisposition:
    constructed_category: str
    coefficient_category: str
    finite_generation_proved: bool
    stable_range_proved: bool
    character_polynomial_proved: bool
    representation_stability_claimed: bool
    exact_scope: str

    def verifies(self) -> bool:
        return (
            self.constructed_category
            == "FI_*^str: finite pointed string sets and basepoint-preserving injections"
            and self.coefficient_category == "chain complexes of free finite-rank ZZ-modules"
            and self.finite_generation_proved is False
            and self.stable_range_proved is False
            and self.character_polynomial_proved is False
            and self.representation_stability_claimed is False
            and self.exact_scope
            == "independent labelled copies of the repaired bounded Work-72 ground square"
        )


@dataclass(frozen=True)
class LabelledRewriteCampaign:
    work72_pin: SourcePin
    generic_laws: GenericFIStarLaws
    small_regression: SmallFIStarRegression
    work73_obstruction: UnlabelledWork73Obstruction
    stability: RepresentationStabilityDisposition
    exact_nonclaims: tuple[str, ...]
    aggregate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work95-labelled-rewrite-campaign-v1", self.work72_pin,
            self.generic_laws, self.small_regression.regression_digest,
            self.work73_obstruction.obstruction_digest, self.stability,
            self.exact_nonclaims,
        )

    def verifies(self) -> bool:
        return (
            type(self.work72_pin) is SourcePin
            and type(self.generic_laws) is GenericFIStarLaws
            and type(self.small_regression) is SmallFIStarRegression
            and type(self.work73_obstruction) is UnlabelledWork73Obstruction
            and type(self.stability) is RepresentationStabilityDisposition
            and type(self.exact_nonclaims) is tuple
            and all(type(value) is str for value in self.exact_nonclaims)
            and self.work72_pin == _work72_source_pin()
            and self.work72_pin.verifies()
            and self.generic_laws.verifies()
            and self.small_regression.verifies()
            and self.work73_obstruction.verifies()
            and self.stability.verifies()
            and self.exact_nonclaims == (
                "the inert-basepoint direct-sum construction is a bounded test family, not the unrestricted rewrite tower",
                "the Work-73 structural occurrence tower remains only its three-object bound-poset functor",
                "small cardinality character and rank data are regressions, not stability",
                "no finite generation, stable range, or character polynomial is asserted",
            )
            and self.aggregate_digest == _digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_labelled_fi_star_campaign() -> LabelledRewriteCampaign:
    from . import coherence_modulo as work72
    from . import rewrite_functoriality as work73

    pin72 = _work72_source_pin()
    pin73 = _work73_source_pin()
    laws = GenericFIStarLaws(
        "all validated finite pointed string sets in the concrete category FI_*^str",
        "all validated basepoint-preserving injections",
        "(label,slot) maps to (f(label),slot)",
        True, True, True,
        ("relabel_id", "relabel_comp", "d1_relabel_natural",
         "d2_relabel_natural", "fiStar_relabel_id",
         "fiStar_relabel_comp", "fiStar_d1_relabel_natural",
         "fiStar_d2_relabel_natural", "work72_d1d2"),
        False,
    )
    old_campaign, old_tower = replay_unlabelled_work73()
    failure = old_campaign.symmetry_audit.failed_square
    tower_pins = _work73_tower_source_pins()
    obstruction_provisional = UnlabelledWork73Obstruction(
        source_pin=pin73,
        tower_source_pins=tower_pins,
        actual_category=old_campaign.finite_functor.actual_category,
        missing_label_field=
            not old_campaign.symmetry_audit.finite_set_label_field_present,
        naive_vertex_action=failure.vertex_action,
        naive_edge_action=failure.edge_action,
        first_failed_square="d1 naturality",
        failure_bound=failure.bound,
        source_vertex=failure.source_vertex,
        first_edge=failure.first_edge,
        second_edge=failure.second_edge,
        first_target=failure.first_target,
        second_target=failure.second_target,
        residual=failure.residual,
        rank_sequence=old_campaign.symmetry_audit.rank_sequence,
        failure_digest=_digest(failure),
        surviving_functor_verified=old_campaign.finite_functor.verifies(old_tower),
        fi_upgrade_rejected=True,
        obstruction_digest="",
    )
    obstruction = replace(
        obstruction_provisional,
        obstruction_digest=_digest(obstruction_provisional.canonical_payload),
    )
    stability = RepresentationStabilityDisposition(
        "FI_*^str: finite pointed string sets and basepoint-preserving injections",
        "chain complexes of free finite-rank ZZ-modules",
        False, False, False, False,
        "independent labelled copies of the repaired bounded Work-72 ground square",
    )
    nonclaims = (
        "the inert-basepoint direct-sum construction is a bounded test family, not the unrestricted rewrite tower",
        "the Work-73 structural occurrence tower remains only its three-object bound-poset functor",
        "small cardinality character and rank data are regressions, not stability",
        "no finite generation, stable range, or character polynomial is asserted",
    )
    provisional = LabelledRewriteCampaign(
        pin72, laws, _small_regression(), obstruction, stability, nonclaims, "",
    )
    result = LabelledRewriteCampaign(
        provisional.work72_pin, provisional.generic_laws,
        provisional.small_regression, provisional.work73_obstruction,
        provisional.stability, provisional.exact_nonclaims,
        _digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the labelled FI_*^str campaign failed exact replay")
    return result
