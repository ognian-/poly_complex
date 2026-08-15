"""The finite bound-poset functor and the failed naive FI action.

The Work-49/50 tower is a strict cellular-chain functor on the *three-object
thin bound poset*

``(4,3) < (5,3) < (5,4)``.

This module records all identity and inclusion maps in degrees zero through
three, checks every boundary naturality square, and checks the only
nonidentity composition.  It does not rename that finite functor an FI-module.

The syntax has one indistinguishable variable ``x``.  Its occurrence keys are
constructor paths and operand slots, not labels from a finite set.  The
smallest naive attempt to transpose two structural occurrence edges while
fixing the unlabelled vertices already violates the ``d1`` naturality square;
that exact residual is retained as the obstruction.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from itertools import combinations

from .polygraph import children, is_op, pretty, term_bidegree
from .polygraph3 import NaturalThreeComplex, NaturalThreeTower
from .rewrite_tower import DEFAULT_BOUNDS, StableEdgeKey, stable_edge_key


__all__ = [
    "BoundArrow",
    "CellularFunctorMap",
    "FiniteBoundPosetFunctor",
    "NaiveTranspositionFailure",
    "SymmetryInputAudit",
    "RewriteFunctorialityCampaign",
    "build_finite_bound_poset_functor",
    "smallest_naive_transposition_failure",
    "audit_symmetry_input",
    "build_rewrite_functoriality_campaign",
]


Bound = tuple[int, int]


def _validate_bound(bound: object) -> Bound:
    if (type(bound) is not tuple or len(bound) != 2
            or any(type(value) is not int for value in bound)):
        raise TypeError("a functor object must be an exact bound pair")
    return bound


@dataclass(frozen=True, order=True)
class BoundArrow:
    source: Bound
    target: Bound

    def __post_init__(self) -> None:
        source = _validate_bound(self.source)
        target = _validate_bound(self.target)
        if source not in DEFAULT_BOUNDS or target not in DEFAULT_BOUNDS:
            raise ValueError("arrow endpoints must be Work-73 bound objects")
        if source[0] > target[0] or source[1] > target[1]:
            raise ValueError("a thin bound-poset arrow must be coordinatewise increasing")

    @property
    def identity(self) -> bool:
        return self.source == self.target


def _coordinate_inclusion(matrix_) -> bool:
    return all(
        sum(abs(int(value)) for value in matrix_.column(column)) == 1
        and sum(int(value) for value in matrix_.column(column)) == 1
        for column in range(matrix_.ncols())
    )


def _coordinate_images(matrix_) -> tuple[int, ...]:
    if not _coordinate_inclusion(matrix_):
        raise ValueError("a finite functor map must be a positive coordinate inclusion")
    return tuple(next(row for row in range(matrix_.nrows())
                      if matrix_[row, column] == 1)
                 for column in range(matrix_.ncols()))


def _sparse_boundary_naturality(source: NaturalThreeComplex,
                                target: NaturalThreeComplex,
                                matrices: tuple[object, object, object, object]
                                ) -> tuple[bool, bool, bool]:
    images = tuple(_coordinate_images(value) for value in matrices)
    f0, f1, f2, f3 = images

    degree_one = True
    for source_edge, target_edge in enumerate(f1):
        left = {
            target.stage.fiber.edges[target_edge].source: -1,
            target.stage.fiber.edges[target_edge].target: 1,
        }
        edge = source.stage.fiber.edges[source_edge]
        right = {f0[edge.source]: -1, f0[edge.target]: 1}
        if left != right:
            degree_one = False
            break

    degree_two = True
    for source_face, target_face in enumerate(f2):
        left = {
            row: int(value) for row, value in enumerate(
                target.stage.d2.column(target_face)) if value
        }
        right = {
            f1[row]: int(value) for row, value in enumerate(
                source.stage.d2.column(source_face)) if value
        }
        if left != right:
            degree_two = False
            break

    degree_three = True
    for source_top, target_top in enumerate(f3):
        left = {
            row: int(value) for row, value in enumerate(
                target.d3.column(target_top)) if value
        }
        right = {
            f2[row]: int(value) for row, value in enumerate(
                source.d3.column(source_top)) if value
        }
        if left != right:
            degree_three = False
            break
    return degree_one, degree_two, degree_three


@dataclass
class CellularFunctorMap:
    arrow: BoundArrow
    f0: object = field(repr=False)
    f1: object = field(repr=False)
    f2: object = field(repr=False)
    f3: object = field(repr=False)
    shapes: tuple[tuple[int, int], ...]
    coordinate_inclusions: tuple[bool, bool, bool, bool]
    boundary_naturality: tuple[bool, bool, bool]

    def verifies(self, source: NaturalThreeComplex,
                 target: NaturalThreeComplex) -> bool:
        if (not isinstance(source, NaturalThreeComplex)
                or not isinstance(target, NaturalThreeComplex)):
            raise TypeError("map verification needs two natural complexes")
        if (self.arrow.source != source.stage.bound
                or self.arrow.target != target.stage.bound):
            return False
        matrices = (self.f0, self.f1, self.f2, self.f3)
        expected_shapes = tuple((value.nrows(), value.ncols()) for value in matrices)
        return (
            self.shapes == expected_shapes
            and self.coordinate_inclusions == tuple(
                _coordinate_inclusion(value) for value in matrices
            )
            and self.boundary_naturality
            == _sparse_boundary_naturality(source, target, matrices)
            and all(self.boundary_naturality)
        )


@dataclass
class FiniteBoundPosetFunctor:
    name: str
    objects: tuple[Bound, ...]
    arrows: tuple[BoundArrow, ...]
    maps: tuple[CellularFunctorMap, ...]
    identity_laws: tuple[bool, ...]
    composition_laws: tuple[bool, ...]
    all_boundary_squares_natural: bool
    actual_category: str
    fi_module_claimed: bool
    representation_stability_claimed: bool

    @property
    def map_by_arrow(self) -> dict[BoundArrow, CellularFunctorMap]:
        return {item.arrow: item for item in self.maps}

    def map_for(self, source: Bound, target: Bound) -> CellularFunctorMap:
        arrow = BoundArrow(source, target)
        try:
            return self.map_by_arrow[arrow]
        except KeyError as error:
            raise ValueError("the requested arrow is absent from the finite poset") from error

    def verifies(self, tower: NaturalThreeTower) -> bool:
        if not isinstance(tower, NaturalThreeTower):
            raise TypeError("functor verification needs a NaturalThreeTower")
        objects = tuple(item.stage.bound for item in tower.complexes)
        expected_arrows = tuple(
            BoundArrow(source, target)
            for source in objects for target in objects
            if source[0] <= target[0] and source[1] <= target[1]
        )
        if (self.objects != objects or self.arrows != expected_arrows
                or len(self.maps) != len(expected_arrows)):
            return False
        complexes = {item.stage.bound: item for item in tower.complexes}
        object_indices = {bound: index for index, bound in enumerate(objects)}
        for item, arrow in zip(self.maps, expected_arrows):
            if item.arrow != arrow:
                return False
            if (not all(item.coordinate_inclusions)
                    or not all(item.boundary_naturality)
                    or item.shapes != tuple(
                        (item.__dict__[f"f{dimension}"].nrows(),
                         item.__dict__[f"f{dimension}"].ncols())
                        for dimension in range(4)
                    )):
                return False
            left = object_indices[arrow.source]
            right = object_indices[arrow.target]
            if arrow.identity:
                if any(_coordinate_images(item.__dict__[f"f{dimension}"])
                       != tuple(range(item.__dict__[f"f{dimension}"].ncols()))
                       for dimension in range(4)):
                    return False
            else:
                comparison = (tower.rewrite_tower.composite
                              if (left, right) == (0, 2)
                              else tower.rewrite_tower.comparisons[left])
                if any(item.__dict__[f"f{dimension}"]
                       != comparison.__dict__[f"f{dimension}"]
                       for dimension in range(3)):
                    return False
                if (left, right) in ((0, 1), (1, 2)):
                    if item.f3 != tower.comparisons[left].f3:
                        return False
                else:
                    first_images = _coordinate_images(tower.comparisons[0].f3)
                    second_images = _coordinate_images(tower.comparisons[1].f3)
                    if _coordinate_images(item.f3) != tuple(
                            second_images[index] for index in first_images):
                        return False
        return (
            self.name == "three-bound thin-poset cellular-chain functor"
            and self.identity_laws == (True, True, True)
            and len(self.composition_laws) == 10
            and all(self.composition_laws)
            and self.all_boundary_squares_natural
            and self.actual_category
            == "finite thin category on (4,3)<(5,3)<(5,4)"
            and not self.fi_module_claimed
            and not self.representation_stability_claimed
        )


@dataclass(frozen=True)
class NaiveTranspositionFailure:
    bound: Bound
    source_vertex: int
    source_term: tuple
    source_pretty: str
    source_bidegree: tuple[int, int]
    first_edge: int
    second_edge: int
    first_key: StableEdgeKey
    second_key: StableEdgeKey
    first_target: int
    second_target: int
    residual: tuple[tuple[int, int], ...]
    vertex_action: str
    edge_action: str
    d1_naturality: bool
    minimality_order: str


@dataclass(frozen=True)
class SymmetryInputAudit:
    bounds: tuple[Bound, ...]
    variable_names: tuple[str, ...]
    variable_occurrence_distributions: tuple[tuple[tuple[int, int], ...], ...]
    all_occurrence_keys_are_structural_paths: bool
    finite_set_label_field_present: bool
    fixed_cardinality_label_object_present: bool
    symmetric_group_action_constructed: bool
    fi_injection_maps_constructed: bool
    failed_square: NaiveTranspositionFailure
    surviving_functor: str
    rank_sequence: tuple[int, int, int]
    stability_extrapolation_claimed: bool


@dataclass
class RewriteFunctorialityCampaign:
    finite_functor: FiniteBoundPosetFunctor
    symmetry_audit: SymmetryInputAudit
    exact_nonclaims: tuple[str, ...]

    def verifies(self, tower: NaturalThreeTower) -> bool:
        return (
            self.finite_functor.verifies(tower)
            and self.symmetry_audit == audit_symmetry_input(tower)
            and self.symmetry_audit.failed_square.d1_naturality is False
            and self.exact_nonclaims == (
                "the finite bound-poset functor is not an FI-module",
                "structural occurrence paths are not finite-set labels",
                "the ranks 21,236,339 do not establish representation stability",
                "no stable range or character polynomial is extrapolated",
            )
        )


def _matrix_for_arrow(tower: NaturalThreeTower, arrow: BoundArrow
                      ) -> tuple[object, object, object, object]:
    from sage.all import ZZ, identity_matrix

    complexes = {item.stage.bound: item for item in tower.complexes}
    source = complexes[arrow.source]
    if arrow.identity:
        return tuple(identity_matrix(ZZ, count, sparse=True) for count in (
            len(source.stage.fiber.vertices), len(source.stage.fiber.edges),
            len(source.stage.cells), len(source.attached),
        ))  # type: ignore[return-value]
    indices = {bound: index for index, bound in enumerate(DEFAULT_BOUNDS)}
    left = indices[arrow.source]
    right = indices[arrow.target]
    if (left, right) == (0, 1):
        comparison = tower.rewrite_tower.comparisons[0]
        higher = tower.comparisons[0]
        return comparison.f0, comparison.f1, comparison.f2, higher.f3
    if (left, right) == (1, 2):
        comparison = tower.rewrite_tower.comparisons[1]
        higher = tower.comparisons[1]
        return comparison.f0, comparison.f1, comparison.f2, higher.f3
    if (left, right) == (0, 2):
        comparison = tower.rewrite_tower.composite
        f3 = tower.comparisons[1].f3 * tower.comparisons[0].f3
        return comparison.f0, comparison.f1, comparison.f2, f3
    raise ValueError("the requested relation is not an arrow of this thin poset")


def build_finite_bound_poset_functor(
    tower: NaturalThreeTower,
) -> FiniteBoundPosetFunctor:
    if not isinstance(tower, NaturalThreeTower):
        raise TypeError("functor construction needs a NaturalThreeTower")
    objects = tuple(item.stage.bound for item in tower.complexes)
    if objects != DEFAULT_BOUNDS:
        raise ValueError("Work 73 freezes the three Work-50 bounds")
    complexes = {item.stage.bound: item for item in tower.complexes}
    arrows = tuple(
        BoundArrow(source, target)
        for source in objects for target in objects
        if source[0] <= target[0] and source[1] <= target[1]
    )
    maps = []
    image_cache: dict[tuple[BoundArrow, int], tuple[int, ...]] = {}
    for arrow in arrows:
        f0, f1, f2, f3 = _matrix_for_arrow(tower, arrow)
        source = complexes[arrow.source]
        target = complexes[arrow.target]
        matrix_tuple = (f0, f1, f2, f3)
        for dimension, value in enumerate(matrix_tuple):
            image_cache[(arrow, dimension)] = _coordinate_images(value)
        naturality = _sparse_boundary_naturality(
            source, target, matrix_tuple
        )
        item = CellularFunctorMap(
            arrow, f0, f1, f2, f3,
            tuple((value.nrows(), value.ncols()) for value in matrix_tuple),
            (True, True, True, True),
            naturality,
        )
        if not all(naturality):
            raise AssertionError("a finite bound-poset chain map failed")
        maps.append(item)
    by_arrow = {item.arrow: item for item in maps}
    identity_laws = tuple(all(
        image_cache[(BoundArrow(bound, bound), dimension)] == tuple(range(
            by_arrow[BoundArrow(bound, bound)].__dict__[f"f{dimension}"].ncols()
        ))
        for dimension in range(4)
    ) for bound in objects)
    composition_laws = []
    for first in arrows:
        for second in arrows:
            if first.target != second.source:
                continue
            composite = BoundArrow(first.source, second.target)
            first_map = by_arrow[first]
            second_map = by_arrow[second]
            composite_map = by_arrow[composite]
            dimension_checks = []
            for dimension in range(4):
                first_images = image_cache[(first, dimension)]
                second_images = image_cache[(second, dimension)]
                composite_images = image_cache[(composite, dimension)]
                dimension_checks.append(
                    tuple(second_images[index] for index in first_images)
                    == composite_images
                )
            composition_laws.append(all(dimension_checks))
    if not all(identity_laws) or not all(composition_laws):
        raise AssertionError("the finite bound-poset functor laws failed")
    return FiniteBoundPosetFunctor(
        name="three-bound thin-poset cellular-chain functor",
        objects=objects,
        arrows=arrows,
        maps=tuple(maps),
        identity_laws=identity_laws,
        composition_laws=tuple(composition_laws),
        all_boundary_squares_natural=all(
            all(item.boundary_naturality) for item in maps
        ),
        actual_category="finite thin category on (4,3)<(5,3)<(5,4)",
        fi_module_claimed=False,
        representation_stability_claimed=False,
    )


def smallest_naive_transposition_failure(
    complex_: NaturalThreeComplex,
) -> NaiveTranspositionFailure:
    if not isinstance(complex_, NaturalThreeComplex):
        raise TypeError("transposition audit needs a NaturalThreeComplex")
    stage = complex_.stage
    candidates = []
    for source, outgoing in stage.fiber.outgoing.items():
        for first, second in combinations(outgoing, 2):
            first_edge = stage.fiber.edges[first]
            second_edge = stage.fiber.edges[second]
            if first_edge.target == second_edge.target:
                continue
            first_key = stable_edge_key(stage.fiber, first)
            second_key = stable_edge_key(stage.fiber, second)
            candidates.append((
                term_bidegree(stage.fiber.vertices[source]),
                repr(stage.fiber.vertices[source]), repr(first_key), repr(second_key),
                source, first, second, first_key, second_key,
            ))
    if not candidates:
        raise ValueError("this stage has no failed naive edge transposition")
    (_degree, _source_order, _first_order, _second_order,
     source, first, second, first_key, second_key) = min(candidates)
    first_target = stage.fiber.edges[first].target
    second_target = stage.fiber.edges[second].target
    residual_values = Counter({first_target: -1, second_target: 1})
    residual = tuple(sorted((index, value) for index, value in residual_values.items()
                            if value))
    first_boundary = stage.d1.column(first)
    second_boundary = stage.d1.column(second)
    if tuple(int(value) for value in second_boundary - first_boundary
             if value) != tuple(value for _index, value in residual):
        # Compare sparse dictionaries as row iteration order includes zeros.
        actual = tuple((index, int(value)) for index, value in enumerate(
            second_boundary - first_boundary) if value)
        if actual != residual:
            raise AssertionError("failed-square residual did not replay")
    return NaiveTranspositionFailure(
        bound=stage.bound,
        source_vertex=source,
        source_term=stage.fiber.vertices[source],
        source_pretty=pretty(stage.fiber.vertices[source]),
        source_bidegree=term_bidegree(stage.fiber.vertices[source]),
        first_edge=first,
        second_edge=second,
        first_key=first_key,
        second_key=second_key,
        first_target=first_target,
        second_target=second_target,
        residual=residual,
        vertex_action="identity on AC terms with indistinguishable x",
        edge_action="transpose the two selected structural occurrence coordinates",
        d1_naturality=False,
        minimality_order="bidegree, source repr, first edge-key repr, second edge-key repr",
    )


def _variable_occurrences(term: tuple) -> tuple[str, ...]:
    if term[0] == "var":
        return (term[1],)
    if not is_op(term):
        return tuple()
    return tuple(name for child in children(term)
                 for name in _variable_occurrences(child))


def audit_symmetry_input(tower: NaturalThreeTower) -> SymmetryInputAudit:
    if not isinstance(tower, NaturalThreeTower):
        raise TypeError("symmetry audit needs a NaturalThreeTower")
    names = tuple(sorted({
        name for complex_ in tower.complexes
        for term in complex_.stage.fiber.vertices
        for name in _variable_occurrences(term)
    }))
    distributions = tuple(tuple(sorted(Counter(
        len(_variable_occurrences(term)) for term in complex_.stage.fiber.vertices
    ).items())) for complex_ in tower.complexes)
    structural = all(
        type(key.node_path) is tuple
        and all(type(value) is int for value in key.node_path)
        and type(key.slot) is int
        for complex_ in tower.complexes for key in complex_.stage.edge_index
    )
    return SymmetryInputAudit(
        bounds=tuple(item.stage.bound for item in tower.complexes),
        variable_names=names,
        variable_occurrence_distributions=distributions,
        all_occurrence_keys_are_structural_paths=structural,
        finite_set_label_field_present=False,
        fixed_cardinality_label_object_present=False,
        symmetric_group_action_constructed=False,
        fi_injection_maps_constructed=False,
        failed_square=smallest_naive_transposition_failure(tower.complexes[0]),
        surviving_functor="three-bound thin-poset cellular-chain functor",
        rank_sequence=tuple(len(item.attached) for item in tower.complexes),
        stability_extrapolation_claimed=False,
    )


def build_rewrite_functoriality_campaign(
    tower: NaturalThreeTower,
) -> RewriteFunctorialityCampaign:
    functor = build_finite_bound_poset_functor(tower)
    audit = audit_symmetry_input(tower)
    if audit.variable_names != ("x",) or not audit.all_occurrence_keys_are_structural_paths:
        raise AssertionError("the actual Work-49 syntax audit changed")
    if audit.failed_square.d1_naturality:
        raise AssertionError("the selected naive FI obstruction disappeared")
    return RewriteFunctorialityCampaign(
        finite_functor=functor,
        symmetry_audit=audit,
        exact_nonclaims=(
            "the finite bound-poset functor is not an FI-module",
            "structural occurrence paths are not finite-set labels",
            "the ranks 21,236,339 do not establish representation stability",
            "no stable range or character polynomial is extrapolated",
        ),
    )
