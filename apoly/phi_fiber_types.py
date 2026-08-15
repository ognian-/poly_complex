"""Typed ``Phi`` fibres used by Detour 1, Work 75.

The three inputs compared here are deliberately not identified.  The finite
Work-59 move groupoid, the based Work-65 realization loop groupoid, and the
Work-58 boundary solution scheme have different objects and different scalar
rings.  This module supplies a common *type* for scalar values and honest
forgetful functors; it does not manufacture arrows between the sources.

For the finite groupoid we compute the normalized nerve through degree three.
For the infinitely generated nerve of the finitely presented realization
groupoid we instead use its displayed presentation 2-complex, and say so in
the certificate.  The Work-65 rank-two local system remains part of that
certificate rather than being confused with a rank-one scalar fibre.

The final screen records exactly which Lipshitz--Sarkar inputs Work 59 does
and does not contain.  Its retained control is only a chain-rank/homology
profile: no Eilenberg--Mac Lane/HZ realization, framed flow category, or
``Phi`` spectrum is constructed here.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Iterable

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
from sympy.polys.polyerrors import CoercionFailed, PolynomialError

from . import detour_dictionary as _dictionary
from .filtered_cat import build_filtered_functor, build_named_move_category
from .realization_monodromy import (
    PrimitiveSlope,
    RefinedState,
    infinity_loop,
    monodromy_action_certificate,
    one_loop,
    zero_loop,
)
from .realization_scheme import ordered_fundamental_group


__all__ = [
    "ScalarPoint",
    "ScalarRingMap",
    "ScalarForgetfulFunctor",
    "FiniteGroupoidFunctorLaws",
    "PresentedGroupFunctorLaws",
    "IntegralHomologyProfile",
    "FiniteNerveCertificate",
    "FilteredSeparatorRecord",
    "M0FiberCertificate",
    "RealizationFiberCertificate",
    "ChainRankHomologyProfile",
    "SpatialRefinementScreen",
    "build_m0_fiber_certificate",
    "build_realization_fiber_certificate",
    "build_spatial_refinement_screen",
    "normalized_m0_nerve",
]


def _strict_text(value: object, label: str) -> str:
    if type(value) is not str or not value.strip():
        raise TypeError(f"{label} must be nonempty text")
    return value


def _strict_names(value: object, label: str, *, allow_empty: bool = False
                  ) -> tuple[str, ...]:
    if type(value) is not tuple or any(
        type(item) is not str or not item.isidentifier() for item in value
    ):
        raise TypeError(f"{label} must be a tuple of identifier names")
    if not allow_empty and not value:
        raise ValueError(f"{label} must be nonempty")
    if len(value) != len(set(value)):
        raise ValueError(f"{label} must not contain duplicates")
    return value


def _strict_variable_names(value: object, label: str, *, allow_empty: bool = False
                           ) -> tuple[str, ...]:
    names = _strict_names(value, label, allow_empty=allow_empty)
    for name in names:
        symbol = sp.Symbol(name)
        try:
            parsed = sp.sympify(name)
        except (TypeError, ValueError, SyntaxError) as exc:
            raise ValueError(
                f"{label} contains a SymPy parser collision: {name!r}"
            ) from exc
        # ``beta`` is a deliberate source coordinate below.  Expressions are
        # never parsed from text, so it cannot be confused with SymPy's beta
        # function; the exception records that explicit design choice.  Other
        # built-in parser collisions remain forbidden.
        if parsed != symbol and name != "beta":
            raise ValueError(
                f"{label} contains a SymPy parser collision: {name!r}"
            )
    return names


def _coefficient_domain(value: object):
    if type(value) is not str:
        raise TypeError(
            "coefficient domain must be a supported literal domain name"
        )
    if value == "ZZ":
        return sp.ZZ
    if value == "QQ":
        return sp.QQ
    if value == "QQ(sqrt(5))":
        return sp.QQ.algebraic_field(sp.sqrt(5))
    raise ValueError(
        "coefficient domain must be exactly ZZ, QQ, or QQ(sqrt(5))"
    )


def _exact_expression(value: object, label: str) -> sp.Expr:
    if isinstance(value, (bool, float, complex, str)):
        raise TypeError(f"{label} must be exact")
    try:
        result = sp.sympify(value)
    except (TypeError, ValueError, AttributeError, sp.SympifyError) as exc:
        raise TypeError(f"{label} must be an exact symbolic expression") from exc
    if result in (sp.true, sp.false) or result.has(sp.Float):
        raise TypeError(f"{label} must be exact")
    return sp.expand(result)


@dataclass(frozen=True)
class ScalarPoint:
    """One scalar semantic value with its coefficient ring kept explicit."""

    coefficient_domain: str
    variables: tuple[str, ...]
    expression: sp.Expr

    def __post_init__(self) -> None:
        domain = _coefficient_domain(self.coefficient_domain)
        names = _strict_variable_names(
            self.variables, "scalar variables", allow_empty=True
        )
        expression = _exact_expression(self.expression, "scalar expression")
        allowed = {sp.Symbol(name) for name in names}
        if not expression.free_symbols <= allowed:
            raise ValueError("the scalar expression uses undeclared variables")
        generators = tuple(sp.Symbol(name) for name in names)
        try:
            if generators:
                normalized = sp.Poly(
                    expression, *generators, domain=domain
                ).as_expr()
            else:
                normalized = domain.to_sympy(domain.convert(expression))
        except (CoercionFailed, PolynomialError, ValueError) as exc:
            raise ValueError(
                f"the scalar expression is not an element of "
                f"{self.coefficient_domain}[{','.join(names)}]"
            ) from exc
        object.__setattr__(self, "variables", names)
        object.__setattr__(self, "expression", sp.expand(normalized))

    def same_point(self, other: object) -> bool:
        return (
            isinstance(other, ScalarPoint)
            and self.coefficient_domain == other.coefficient_domain
            and self.variables == other.variables
            and sp.expand(self.expression - other.expression) == 0
        )


@dataclass(frozen=True)
class ScalarRingMap:
    """An explicit polynomial-ring map, stored by ordered generator images."""

    name: str
    source_domain: str
    source_variables: tuple[str, ...]
    target_domain: str
    target_variables: tuple[str, ...]
    generator_images: tuple[sp.Expr, ...]

    def __post_init__(self) -> None:
        _strict_text(self.name, "ring-map name")
        _coefficient_domain(self.source_domain)
        _coefficient_domain(self.target_domain)
        source = _strict_variable_names(
            self.source_variables, "source variables", allow_empty=True
        )
        target = _strict_variable_names(
            self.target_variables, "target variables", allow_empty=True
        )
        domain_rank = {"ZZ": 0, "QQ": 1, "QQ(sqrt(5))": 2}
        if domain_rank[self.source_domain] > domain_rank[self.target_domain]:
            raise ValueError("there is no declared reverse coefficient inclusion")
        if type(self.generator_images) is not tuple \
                or len(self.generator_images) != len(source):
            raise TypeError("a ring map needs one image per ordered source generator")
        images = tuple(
            ScalarPoint(self.target_domain, target, image).expression
            for image in self.generator_images
        )
        object.__setattr__(self, "source_variables", source)
        object.__setattr__(self, "target_variables", target)
        object.__setattr__(self, "generator_images", images)
        if not self.verifies():
            raise ValueError("the structural polynomial-ring map failed replay")

    def apply(self, point: ScalarPoint) -> ScalarPoint:
        if not isinstance(point, ScalarPoint):
            raise TypeError("a ring map applies only to a ScalarPoint")
        if point.coefficient_domain != self.source_domain \
                or point.variables != self.source_variables:
            raise ValueError("the ScalarPoint does not lie in the map source ring")
        substitution = dict(zip(
            (sp.Symbol(name) for name in self.source_variables),
            self.generator_images,
        ))
        image = sp.expand(point.expression.subs(substitution, simultaneous=True))
        return ScalarPoint(self.target_domain, self.target_variables, image)

    def verifies(self) -> bool:
        try:
            for index, name in enumerate(self.source_variables):
                generator = ScalarPoint(
                    self.source_domain,
                    self.source_variables,
                    sp.Symbol(name),
                )
                expected = ScalarPoint(
                    self.target_domain,
                    self.target_variables,
                    self.generator_images[index],
                )
                if not self.apply(generator).same_point(expected):
                    return False
            one = ScalarPoint(self.source_domain, self.source_variables, 1)
            return self.apply(one).same_point(
                ScalarPoint(self.target_domain, self.target_variables, 1)
            )
        except Exception:
            return False


ArrowRecord = tuple[str, str, str]
ObjectImage = tuple[str, ScalarPoint]


@dataclass(frozen=True)
class ScalarForgetfulFunctor:
    """Object images and declared source arrows in the discrete scalar target.

    Source-specific identity, inverse, composition, or presentation laws are
    certified separately below; this record alone does not pretend to
    enumerate an infinite presented source group.
    """

    source_kind: str
    object_images: tuple[ObjectImage, ...]
    arrows: tuple[ArrowRecord, ...]

    def __post_init__(self) -> None:
        _strict_text(self.source_kind, "source kind")
        if type(self.object_images) is not tuple or not self.object_images:
            raise TypeError("object images must be a nonempty tuple")
        object_ids: list[str] = []
        for item in self.object_images:
            if type(item) is not tuple or len(item) != 2:
                raise TypeError("an object image is a (name, ScalarPoint) pair")
            name, point = item
            _strict_text(name, "source object name")
            if not isinstance(point, ScalarPoint):
                raise TypeError("every object image must be a ScalarPoint")
            object_ids.append(name)
        if len(object_ids) != len(set(object_ids)):
            raise ValueError("source object names must be distinct")
        if type(self.arrows) is not tuple:
            raise TypeError("source arrows must be a tuple")
        arrow_names: list[str] = []
        object_set = set(object_ids)
        for item in self.arrows:
            if type(item) is not tuple or len(item) != 3:
                raise TypeError("an arrow is a (name, source, target) triple")
            name, source, target = item
            _strict_text(name, "arrow name")
            if source not in object_set or target not in object_set:
                raise ValueError("an arrow endpoint is not a source object")
            arrow_names.append(name)
        if len(arrow_names) != len(set(arrow_names)):
            raise ValueError("source arrow names must be distinct")
        if not self.verifies():
            raise ValueError("a source arrow changes its scalar value")

    @property
    def image_map(self) -> dict[str, ScalarPoint]:
        return dict(self.object_images)

    def verifies(self) -> bool:
        try:
            images = self.image_map
            return all(images[source].same_point(images[target])
                       for _, source, target in self.arrows)
        except Exception:
            return False

    def base_change(self, ring_map: ScalarRingMap) -> "ScalarForgetfulFunctor":
        """Apply one explicit structural ring map to every object image."""

        if not isinstance(ring_map, ScalarRingMap):
            raise TypeError("base change requires a ScalarRingMap")
        result = ScalarForgetfulFunctor(
            f"{self.source_kind} after {ring_map.name}",
            tuple((name, ring_map.apply(point))
                  for name, point in self.object_images),
            self.arrows,
        )
        if not result.verifies():
            raise AssertionError("base change did not preserve scalar arrows")
        return result


@dataclass(frozen=True)
class FiniteGroupoidFunctorLaws:
    """Exhaustive functor-law table for the finite Work-59 groupoid."""

    identity_records: tuple[tuple[str, str], ...]
    inverse_records: tuple[tuple[str, str, str, str], ...]
    composition_records: tuple[tuple[str, str, str], ...]
    arrow_identity_images: tuple[tuple[str, ScalarPoint], ...]

    def verifies_for(self, functor: ScalarForgetfulFunctor) -> bool:
        try:
            category = build_named_move_category()
            identities = tuple(
                (f"T{item.index}", category.morphism(item.index, item.index).name)
                for item in category.objects
            )
            inverses = tuple(
                (
                    morphism.name,
                    category.morphism(morphism.target, morphism.source).name,
                    category.compose(
                        category.morphism(morphism.target, morphism.source),
                        morphism,
                    ).name,
                    category.compose(
                        morphism,
                        category.morphism(morphism.target, morphism.source),
                    ).name,
                )
                for morphism in category.morphisms
            )
            compositions = tuple(
                (
                    after.name,
                    before.name,
                    category.compose(after, before).name,
                )
                for before in category.morphisms
                for after in category.morphisms
                if before.target == after.source
            )
            images = functor.image_map
            arrow_images = tuple(
                (morphism.name, images[f"T{morphism.source}"])
                for morphism in category.morphisms
            )
            return bool(
                tuple(name for name, _, _ in functor.arrows)
                == tuple(item.name for item in category.morphisms)
                and self.identity_records == identities
                and self.inverse_records == inverses
                and self.composition_records == compositions
                and len(compositions) == 26
                and self.arrow_identity_images == arrow_images
                and all(
                    point.same_point(images[f"T{morphism.target}"])
                    for (name, point), morphism
                    in zip(self.arrow_identity_images, category.morphisms)
                    if name == morphism.name
                )
            )
        except Exception:
            return False


@dataclass(frozen=True)
class PresentedGroupFunctorLaws:
    """Generator and relator images for the one-object Work-65 source."""

    identity_image: ScalarPoint
    generator_images: tuple[tuple[str, ScalarPoint], ...]
    relator: tuple[tuple[str, int], ...]
    relator_image: ScalarPoint

    def verifies_for(self, functor: ScalarForgetfulFunctor) -> bool:
        try:
            presentation = ordered_fundamental_group()
            if len(functor.object_images) != 1:
                return False
            point = functor.object_images[0][1]
            expected_generators = tuple(
                (name, point) for name in presentation.generators
            )
            return bool(
                self.identity_image.same_point(point)
                and self.generator_images == expected_generators
                and self.relator == presentation.relators[0]
                and self.relator_image.same_point(self.identity_image)
                and tuple(name for name, _, _ in functor.arrows)
                == ("id",) + presentation.generators
                and all(image.same_point(self.identity_image)
                        for _, image in self.generator_images)
            )
        except Exception:
            return False


@dataclass(frozen=True)
class IntegralHomologyProfile:
    """Free ranks and torsion in degrees zero through two."""

    free_ranks: tuple[int, int, int]
    torsion: tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]

    def __post_init__(self) -> None:
        if type(self.free_ranks) is not tuple or len(self.free_ranks) != 3 \
                or any(type(value) is not int or value < 0
                       for value in self.free_ranks):
            raise TypeError("homology ranks must be three nonnegative integers")
        if type(self.torsion) is not tuple or len(self.torsion) != 3:
            raise TypeError("torsion must be recorded in degrees zero through two")
        if any(type(row) is not tuple or any(
                type(value) is not int or value <= 1 for value in row)
               for row in self.torsion):
            raise TypeError("torsion invariants must be integers greater than one")


def _immutable_matrix(value: object) -> sp.ImmutableMatrix:
    matrix = sp.ImmutableMatrix(value)
    if any(entry.has(sp.Float) for entry in matrix):
        raise TypeError("nerve matrices must be exact")
    return matrix


def _smith_nonzero(matrix: sp.MatrixBase) -> tuple[int, ...]:
    diagonal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(diagonal[index, index]))
        for index in range(min(diagonal.rows, diagonal.cols))
        if diagonal[index, index] != 0
    )


@dataclass(frozen=True)
class FiniteNerveCertificate:
    """Normalized nerve data through dimension three."""

    simplex_labels: tuple[tuple[str, ...], ...]
    boundaries: tuple[sp.ImmutableMatrix, sp.ImmutableMatrix,
                      sp.ImmutableMatrix]
    smith_nonzero: tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]
    homology: IntegralHomologyProfile

    def __post_init__(self) -> None:
        if type(self.simplex_labels) is not tuple or len(self.simplex_labels) != 4:
            raise TypeError("nerve labels are required in degrees zero through three")
        if any(type(row) is not tuple or any(type(item) is not str for item in row)
               for row in self.simplex_labels):
            raise TypeError("nerve simplex labels must be tuples of text")
        if type(self.boundaries) is not tuple or len(self.boundaries) != 3:
            raise TypeError("three nerve boundary matrices are required")
        frozen = tuple(_immutable_matrix(value) for value in self.boundaries)
        ranks = tuple(len(row) for row in self.simplex_labels)
        if any(frozen[degree - 1].shape != (ranks[degree - 1], ranks[degree])
               for degree in (1, 2, 3)):
            raise ValueError("a nerve boundary has the wrong shape")
        if frozen[0] * frozen[1] != sp.zeros(ranks[0], ranks[2]) \
                or frozen[1] * frozen[2] != sp.zeros(ranks[1], ranks[3]):
            raise ValueError("normalized nerve boundaries do not square to zero")
        object.__setattr__(self, "boundaries", frozen)

    def verifies(self) -> bool:
        try:
            actual_smith = tuple(_smith_nonzero(matrix)
                                 for matrix in self.boundaries)
            ranks = tuple(len(row) for row in self.simplex_labels)
            boundary_ranks = tuple(int(matrix.rank()) for matrix in self.boundaries)
            free = (
                ranks[0] - boundary_ranks[0],
                ranks[1] - boundary_ranks[0] - boundary_ranks[1],
                ranks[2] - boundary_ranks[1] - boundary_ranks[2],
            )
            return (
                actual_smith == self.smith_nonzero
                and all(all(value == 1 for value in row)
                        for row in actual_smith)
                and self.homology == IntegralHomologyProfile(
                    free, ((), (), ())
                )
            )
        except Exception:
            return False


def _alternating_vertices(source: int, target: int, degree: int) -> tuple[int, ...]:
    return tuple(source if index % 2 == 0 else target
                 for index in range(degree + 1))


def _simplex_text(vertices: Iterable[int]) -> str:
    return ">".join(f"T{index}" for index in vertices)


def normalized_m0_nerve() -> FiniteNerveCertificate:
    """Independently form the normalized nerve through degree three."""

    category = build_named_move_category()
    nonidentity = tuple(sorted(
        (morphism.source, morphism.target)
        for morphism in category.morphisms
        if morphism.source != morphism.target
    ))
    labels: list[tuple[str, ...]] = [
        tuple(f"T{index}" for index in range(len(category.objects)))
    ]
    for degree in range(1, 4):
        labels.append(tuple(
            _simplex_text(_alternating_vertices(source, target, degree))
            for source, target in nonidentity
        ))

    d1 = sp.zeros(len(labels[0]), len(nonidentity))
    for column, (source, target) in enumerate(nonidentity):
        d1[target, column] += 1
        d1[source, column] -= 1

    higher: list[sp.ImmutableMatrix] = []
    starts = tuple(source for source, _ in nonidentity)
    endpoint = {source: target for source, target in nonidentity}
    row_of_start = {source: index for index, source in enumerate(starts)}
    for degree in (2, 3):
        matrix = sp.zeros(len(nonidentity), len(nonidentity))
        for column, source in enumerate(starts):
            matrix[row_of_start[endpoint[source]], column] += 1
            matrix[row_of_start[source], column] += (-1) ** degree
        higher.append(sp.ImmutableMatrix(matrix))

    boundaries = (sp.ImmutableMatrix(d1), higher[0], higher[1])
    smith = tuple(_smith_nonzero(matrix) for matrix in boundaries)
    profile = FiniteNerveCertificate(
        tuple(labels), boundaries, smith,
        IntegralHomologyProfile((12, 0, 0), ((), (), ())),
    )
    if not profile.verifies():
        raise AssertionError("the normalized Work-59 nerve did not verify")
    return profile


@dataclass(frozen=True)
class FilteredSeparatorRecord:
    left: int
    right: int
    scalar: ScalarPoint
    left_component: int
    right_component: int
    left_height: int
    right_height: int

    def __post_init__(self) -> None:
        if any(type(value) is not int for value in (
            self.left, self.right, self.left_component, self.right_component,
            self.left_height, self.right_height,
        )):
            raise TypeError("separator indices, components, and heights are integers")
        if not isinstance(self.scalar, ScalarPoint):
            raise TypeError("a separator needs a typed scalar point")
        if self.left >= self.right or self.left_component == self.right_component:
            raise ValueError("a separator must cross two distinct components")


@dataclass(frozen=True)
class M0FiberCertificate:
    scalar_functor: ScalarForgetfulFunctor
    functor_laws: FiniteGroupoidFunctorLaws
    components: tuple[tuple[int, ...], ...]
    nerve: FiniteNerveCertificate
    stabilizers: tuple[str, ...]
    separators: tuple[FilteredSeparatorRecord, ...]
    larger_move_family_supplied: bool

    def __post_init__(self) -> None:
        if type(self.larger_move_family_supplied) is not bool:
            raise TypeError("the larger-move flag must be Boolean")

    def verifies(self) -> bool:
        try:
            category = build_named_move_category()
            filtered = build_filtered_functor()
            expected_functor = ScalarForgetfulFunctor(
                "Work-59 finite zero-defect thin groupoid M0",
                tuple(
                    (f"T{item.index}", ScalarPoint(
                        "QQ", ("a", "b"), item.phi
                    ))
                    for item in category.objects
                ),
                tuple(
                    (item.name, f"T{item.source}", f"T{item.target}")
                    for item in category.morphisms
                ),
            )
            expected_separators = tuple(
                FilteredSeparatorRecord(
                    item.left,
                    item.right,
                    ScalarPoint("QQ", ("a", "b"), item.phi),
                    item.left_component,
                    item.right_component,
                    item.left_height,
                    item.right_height,
                )
                for item in filtered.separators
            )
            expected_laws = _m0_functor_laws(expected_functor)
            return (
                self.scalar_functor == expected_functor
                and self.scalar_functor.verifies()
                and self.functor_laws == expected_laws
                and self.functor_laws.verifies_for(self.scalar_functor)
                and self.components == category.components
                and self.nerve == normalized_m0_nerve()
                and self.nerve.verifies()
                and self.stabilizers == ("trivial",) * 14
                and self.separators == expected_separators
                and tuple((item.left, item.right) for item in self.separators)
                == ((0, 9), (2, 10), (5, 11))
                and not self.larger_move_family_supplied
                and all(
                    category.objects[item.left].component
                    != category.objects[item.right].component
                    for item in self.separators
                )
            )
        except Exception:
            return False


def _m0_functor_laws(
    functor: ScalarForgetfulFunctor,
) -> FiniteGroupoidFunctorLaws:
    category = build_named_move_category()
    images = functor.image_map
    return FiniteGroupoidFunctorLaws(
        tuple(
            (f"T{item.index}", category.morphism(item.index, item.index).name)
            for item in category.objects
        ),
        tuple(
            (
                morphism.name,
                category.morphism(morphism.target, morphism.source).name,
                category.compose(
                    category.morphism(morphism.target, morphism.source), morphism
                ).name,
                category.compose(
                    morphism, category.morphism(morphism.target, morphism.source)
                ).name,
            )
            for morphism in category.morphisms
        ),
        tuple(
            (after.name, before.name, category.compose(after, before).name)
            for before in category.morphisms
            for after in category.morphisms
            if before.target == after.source
        ),
        tuple(
            (morphism.name, images[f"T{morphism.source}"])
            for morphism in category.morphisms
        ),
    )


@lru_cache(maxsize=1)
def build_m0_fiber_certificate() -> M0FiberCertificate:
    category = build_named_move_category()
    filtered = build_filtered_functor()
    scalar_functor = ScalarForgetfulFunctor(
        "Work-59 finite zero-defect thin groupoid M0",
        tuple(
            (f"T{item.index}", ScalarPoint("QQ", ("a", "b"), item.phi))
            for item in category.objects
        ),
        tuple(
            (item.name, f"T{item.source}", f"T{item.target}")
            for item in category.morphisms
        ),
    )
    separators = tuple(
        FilteredSeparatorRecord(
            item.left,
            item.right,
            ScalarPoint("QQ", ("a", "b"), item.phi),
            item.left_component,
            item.right_component,
            item.left_height,
            item.right_height,
        )
        for item in filtered.separators
    )
    result = M0FiberCertificate(
        scalar_functor,
        _m0_functor_laws(scalar_functor),
        category.components,
        normalized_m0_nerve(),
        ("trivial",) * 14,
        separators,
        False,
    )
    if not result.verifies():
        raise AssertionError("the Work-59 typed-fibre certificate failed")
    return result


Matrix2 = tuple[tuple[int, int], tuple[int, int]]


def _matrix_product(left: Matrix2, right: Matrix2) -> Matrix2:
    return (
        (
            left[0][0] * right[0][0] + left[0][1] * right[1][0],
            left[0][0] * right[0][1] + left[0][1] * right[1][1],
        ),
        (
            left[1][0] * right[0][0] + left[1][1] * right[1][0],
            left[1][0] * right[0][1] + left[1][1] * right[1][1],
        ),
    )


@dataclass(frozen=True)
class RealizationFiberCertificate:
    """Based ``M_(0,4)`` loop groupoid and its rank-two local system."""

    scalar_functor: ScalarForgetfulFunctor
    functor_laws: PresentedGroupFunctorLaws
    object_description: str
    group_generators: tuple[str, ...]
    relator_exponent_boundary: sp.ImmutableMatrix
    presentation_homology: IntegralHomologyProfile
    stabilizer_presentation: str
    local_system_rank: int
    monodromy: tuple[tuple[str, Matrix2], ...]
    initial_slope: tuple[int, int]
    moved_slopes: tuple[tuple[str, tuple[int, int]], ...]
    nerve_is_infinite: bool

    def __post_init__(self) -> None:
        _strict_text(self.object_description, "realization object")
        _strict_names(self.group_generators, "realization group generators")
        boundary = _immutable_matrix(self.relator_exponent_boundary)
        if boundary.shape != (3, 1):
            raise ValueError("the puncture-relator exponent boundary is 3 by 1")
        object.__setattr__(self, "relator_exponent_boundary", boundary)
        if type(self.local_system_rank) is not int or self.local_system_rank <= 0:
            raise TypeError("local-system rank must be positive")
        if type(self.nerve_is_infinite) is not bool:
            raise TypeError("the nerve-size flag must be Boolean")

    def verifies(self) -> bool:
        try:
            presentation = ordered_fundamental_group()
            state = RefinedState(("a", "b", "c", "d"), PrimitiveSlope(0, 1))
            loops = (
                ("gamma_0", zero_loop()),
                ("gamma_1", one_loop()),
                ("gamma_infinity", infinity_loop()),
            )
            actions = tuple(
                (name, monodromy_action_certificate(loop, state))
                for name, loop in loops
            )
            expected_monodromy = tuple(
                (name, certificate.projective_matrix)
                for name, certificate in actions
            )
            expected_moved = tuple(
                (name, certificate.after.slope.vector)
                for name, certificate in actions
            )
            relation_product = _matrix_product(
                _matrix_product(expected_monodromy[0][1], expected_monodromy[1][1]),
                expected_monodromy[2][1],
            )
            expected_functor = ScalarForgetfulFunctor(
                "Work-65 based ordered realization loop groupoid",
                (("lambda_star=2", ScalarPoint(
                    "QQ", ("a", "b", "c", "d"),
                    sp.Symbol("a") * sp.Symbol("b")
                    * sp.Symbol("c") * sp.Symbol("d"),
                )),),
                (
                    ("id", "lambda_star=2", "lambda_star=2"),
                    ("gamma_0", "lambda_star=2", "lambda_star=2"),
                    ("gamma_1", "lambda_star=2", "lambda_star=2"),
                    ("gamma_infinity", "lambda_star=2", "lambda_star=2"),
                ),
            )
            return (
                presentation.generators
                == ("gamma_0", "gamma_1", "gamma_infinity")
                and len(presentation.relators) == 1
                and self.scalar_functor == expected_functor
                and self.functor_laws == _presented_functor_laws(expected_functor)
                and self.functor_laws.verifies_for(self.scalar_functor)
                and self.group_generators == presentation.generators
                and self.relator_exponent_boundary == sp.ImmutableMatrix([[1], [1], [1]])
                and _smith_nonzero(self.relator_exponent_boundary) == (1,)
                and self.presentation_homology
                == IntegralHomologyProfile((1, 2, 0), ((), (), ()))
                and self.stabilizer_presentation
                == "<gamma_0,gamma_1 | > = F2 (gamma_infinity eliminated)"
                and self.local_system_rank == 2
                and self.monodromy == expected_monodromy
                and self.initial_slope == (0, 1)
                and self.moved_slopes == expected_moved
                and actions[0][1].refinement_changed
                and all(item[1].colors_fixed and item[1].scalar_fixed
                        for item in actions)
                and relation_product in (
                    ((1, 0), (0, 1)), ((-1, 0), (0, -1))
                )
                and self.nerve_is_infinite
            )
        except Exception:
            return False


def _presented_functor_laws(
    functor: ScalarForgetfulFunctor,
) -> PresentedGroupFunctorLaws:
    presentation = ordered_fundamental_group()
    point = functor.object_images[0][1]
    return PresentedGroupFunctorLaws(
        point,
        tuple((name, point) for name in presentation.generators),
        presentation.relators[0],
        point,
    )


@lru_cache(maxsize=1)
def build_realization_fiber_certificate() -> RealizationFiberCertificate:
    a, b, c, d = sp.symbols("a b c d")
    point = ScalarPoint("QQ", ("a", "b", "c", "d"), a * b * c * d)
    scalar_functor = ScalarForgetfulFunctor(
        "Work-65 based ordered realization loop groupoid",
        (("lambda_star=2", point),),
        (
            ("id", "lambda_star=2", "lambda_star=2"),
            ("gamma_0", "lambda_star=2", "lambda_star=2"),
            ("gamma_1", "lambda_star=2", "lambda_star=2"),
            ("gamma_infinity", "lambda_star=2", "lambda_star=2"),
        ),
    )
    state = RefinedState(("a", "b", "c", "d"), PrimitiveSlope(0, 1))
    loops = (
        ("gamma_0", zero_loop()),
        ("gamma_1", one_loop()),
        ("gamma_infinity", infinity_loop()),
    )
    actions = tuple(
        (name, monodromy_action_certificate(loop, state))
        for name, loop in loops
    )
    result = RealizationFiberCertificate(
        scalar_functor,
        _presented_functor_laws(scalar_functor),
        "ordered realization lambda*=2 in M_(0,4), with fixed colors",
        ("gamma_0", "gamma_1", "gamma_infinity"),
        sp.ImmutableMatrix([[1], [1], [1]]),
        IntegralHomologyProfile((1, 2, 0), ((), (), ())),
        "<gamma_0,gamma_1 | > = F2 (gamma_infinity eliminated)",
        2,
        tuple((name, certificate.projective_matrix)
              for name, certificate in actions),
        state.slope.vector,
        tuple((name, certificate.after.slope.vector)
              for name, certificate in actions),
        True,
    )
    if not result.verifies():
        raise AssertionError("the Work-65 typed realization certificate failed")
    return result


@dataclass(frozen=True)
class ChainRankHomologyProfile:
    """Ranks and homology only; no differential or spectrum realization."""

    object_index: int
    chain_ranks: tuple[tuple[int, int], ...]
    homology_free_ranks: tuple[tuple[int, int], ...]
    homology_torsion: tuple[tuple[int, tuple[int, ...]], ...]
    differential_matrices_serialized: bool
    filtration_serialized: bool
    hz_realization_constructed: bool
    claimed_lipshitz_sarkar_spectrum: bool

    def __post_init__(self) -> None:
        if type(self.object_index) is not int or self.object_index < 0:
            raise TypeError("the chain profile needs a nonnegative object index")
        if any(type(flag) is not bool for flag in (
                self.differential_matrices_serialized,
                self.filtration_serialized,
                self.hz_realization_constructed,
                self.claimed_lipshitz_sarkar_spectrum)):
            raise TypeError("chain-profile flags must be Boolean")


@dataclass(frozen=True)
class SpatialRefinementScreen:
    source_pin: str
    available_data: tuple[str, ...]
    required_flow_data: tuple[str, ...]
    required_burnside_data: tuple[str, ...]
    missing_data: tuple[str, ...]
    minimal_missing_structure: str
    spectrum_constructed: bool
    chain_profile: ChainRankHomologyProfile

    def __post_init__(self) -> None:
        for field_name in (
            "available_data", "required_flow_data", "required_burnside_data",
            "missing_data",
        ):
            value = getattr(self, field_name)
            if type(value) is not tuple or not value \
                    or any(type(item) is not str or not item for item in value):
                raise TypeError(f"{field_name} must be nonempty text entries")
        _strict_text(self.source_pin, "spatial-refinement source pin")
        _strict_text(self.minimal_missing_structure, "minimal missing structure")
        if type(self.spectrum_constructed) is not bool:
            raise TypeError("the spectrum flag must be Boolean")
        if not isinstance(self.chain_profile, ChainRankHomologyProfile):
            raise TypeError("the spatial screen needs a chain-rank profile")

    def verifies(self) -> bool:
        try:
            pin = next(item for item in _dictionary.source_manifest()
                       if item.identifier == self.source_pin)
            obj = build_filtered_functor().objects[self.chain_profile.object_index]
            expected_profile = ChainRankHomologyProfile(
                self.chain_profile.object_index,
                tuple(sorted(obj.complex.chain.ranks.items())),
                tuple(sorted(obj.complex.chain.free_homology_ranks().items())),
                (),
                False,
                False,
                False,
                False,
            )
            return (
                pin.identifier == "lipshitz-sarkar-khovanov-spectrum-v6"
                and "framed Khovanov flow-category" in pin.hypotheses[0]
                and self.available_data == (
                    "finite based integral chain generators and differentials",
                    "integer grading and exhaustive filtration",
                    "filtered chain maps, inverses, and selected chain homotopies",
                    "integral spectral pages through E2=Einf",
                )
                and self.required_flow_data == (
                    "graded flow-category objects",
                    "compact manifold-with-corners morphism moduli spaces",
                    "boundary-stratum composition identifications",
                    "coherent neat embeddings and stable normal framings",
                )
                and self.required_burnside_data == (
                    "a cube or other indexing category",
                    "finite correspondences lifting every differential entry",
                    "coherent 2-isomorphisms for all composable faces",
                    "a realization theorem applicable to the supplied lift",
                )
                and self.missing_data
                == self.required_flow_data[1:] + self.required_burnside_data
                and len(self.missing_data) == len(set(self.missing_data))
                and self.minimal_missing_structure
                == ("a lift of each signed differential entry to signed "
                    "zero-dimensional moduli points, together with compatible "
                    "higher moduli spaces, boundary compositions, embeddings, "
                    "and framings")
                and not self.spectrum_constructed
                and self.chain_profile == expected_profile
                and not self.chain_profile.differential_matrices_serialized
                and not self.chain_profile.filtration_serialized
                and not self.chain_profile.hz_realization_constructed
                and not self.chain_profile.claimed_lipshitz_sarkar_spectrum
            )
        except Exception:
            return False


@lru_cache(maxsize=1)
def build_spatial_refinement_screen() -> SpatialRefinementScreen:
    obj = build_filtered_functor().objects[0]
    profile = ChainRankHomologyProfile(
        0,
        tuple(sorted(obj.complex.chain.ranks.items())),
        tuple(sorted(obj.complex.chain.free_homology_ranks().items())),
        (),
        False,
        False,
        False,
        False,
    )
    flow = (
        "graded flow-category objects",
        "compact manifold-with-corners morphism moduli spaces",
        "boundary-stratum composition identifications",
        "coherent neat embeddings and stable normal framings",
    )
    burnside = (
        "a cube or other indexing category",
        "finite correspondences lifting every differential entry",
        "coherent 2-isomorphisms for all composable faces",
        "a realization theorem applicable to the supplied lift",
    )
    result = SpatialRefinementScreen(
        "lipshitz-sarkar-khovanov-spectrum-v6",
        (
            "finite based integral chain generators and differentials",
            "integer grading and exhaustive filtration",
            "filtered chain maps, inverses, and selected chain homotopies",
            "integral spectral pages through E2=Einf",
        ),
        flow,
        burnside,
        flow[1:] + burnside,
        ("a lift of each signed differential entry to signed zero-dimensional "
         "moduli points, together with compatible higher moduli spaces, "
         "boundary compositions, embeddings, and framings"),
        False,
        profile,
    )
    if not result.verifies():
        raise AssertionError("the Work-59 spatial-refinement screen failed")
    return result
