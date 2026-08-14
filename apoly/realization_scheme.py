"""The saturated represented ``U_(2,4)`` realization quotient.

This module is the algebraic half of Work 65.  Four labelled points of
``P^1`` are represented by the columns of a ``2 x 4`` matrix.  Their six
brackets ``p_ij`` satisfy

``p12*p34 - p13*p24 + p14*p23 = 0``.

The uniform matroid locus is the principal open set on which every bracket is
nonzero.  We form it exactly by saturating the homogeneous Pluecker ideal by
the product of all six brackets.  Saturation by each homogeneous coordinate
also checks the projective irrelevant component.  No numerical tolerance or
floating-point sample is used.

After fixing the labelled frame

``v1=infinity, v2=0, v3=1, v4=[L:M]``,

the quotient is ordered ``M_(0,4) = P^1 - {0,1,infinity}``, with cross ratio
``lambda=L/M``.  The 24 label permutations induce only six anharmonic
transforms; their ineffective kernel is the Klein four group.  The effective
unlabelled quotient is the ``(2,3,infinity)`` orbifold, not the ordered space
and not its coarse affine line.
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass
from typing import Iterable, Sequence

import sympy as sp


PLUCKER_NAMES = ("p12", "p13", "p14", "p23", "p24", "p34")
POINT_NAMES = tuple(f"{axis}{i}" for i in range(1, 5)
                    for axis in ("x", "y"))
LABELS = (1, 2, 3, 4)


__all__ = [
    "PLUCKER_NAMES", "POINT_NAMES", "LABELS",
    "PresentationWord", "GroupPresentation",
    "RealizationSchemeCertificate", "ModuliQuotientCertificate",
    "plucker_symbols", "point_coordinate_symbols", "plucker_relation",
    "incidence_equations", "incidence_multidegrees",
    "forbidden_minor_product", "principal_saturation_basis",
    "realization_scheme_certificate", "verify_scheme_certificate",
    "projective_frame_columns", "projective_frame_minors",
    "frame_puncture_divisor", "cross_ratio_from_minors",
    "validate_label_order", "cross_ratio_transform",
    "anharmonic_transforms", "anharmonic_partition",
    "homogeneous_mobius_pair", "coarse_j_invariant",
    "ordered_fundamental_group", "effective_orbifold_fundamental_group",
    "coarse_quotient_fundamental_group", "moduli_quotient_certificate",
    "verify_moduli_certificate",
]


# ---------------------------------------------------------------------------
# Strict exact input and small polynomial helpers
# ---------------------------------------------------------------------------


def _exact_expr(value: object, label: str = "value") -> sp.Expr:
    if isinstance(value, (bool, float, complex)):
        raise TypeError(f"{label} must be exact (no booleans/floats)")
    try:
        expression = sp.sympify(value)
    except (TypeError, ValueError) as error:
        raise TypeError(f"{label} is not an exact symbolic expression") from error
    if expression.atoms(sp.Float):
        raise TypeError(f"{label} must contain no floating-point atoms")
    return expression


def _strict_symbol_tuple(variables: Sequence[sp.Symbol]
                         ) -> tuple[sp.Symbol, ...]:
    if not isinstance(variables, (tuple, list)):
        raise TypeError("polynomial variables must be an ordered tuple/list")
    result = tuple(variables)
    if any(not isinstance(variable, sp.Symbol) for variable in result):
        raise TypeError("every polynomial variable must be a SymPy Symbol")
    if len(set(result)) != len(result):
        raise ValueError("polynomial variables must be distinct")
    return result


def _checked_polynomial(value: object, variables: tuple[sp.Symbol, ...],
                        label: str) -> sp.Expr:
    expression = sp.expand(_exact_expr(value, label))
    if not expression.free_symbols <= set(variables):
        raise ValueError(f"{label} contains an undeclared polynomial variable")
    try:
        sp.Poly(expression, *variables, domain=sp.QQ)
    except (sp.PolynomialError, ValueError) as error:
        raise ValueError(f"{label} is not a polynomial over QQ") from error
    return expression


def _groebner_basis(generators: Iterable[object],
                    variables: tuple[sp.Symbol, ...]) -> tuple[sp.Expr, ...]:
    checked = tuple(_checked_polynomial(generator, variables, "ideal generator")
                    for generator in generators)
    checked = tuple(generator for generator in checked if generator != 0)
    if not checked:
        return ()
    basis = sp.groebner(checked, *variables, order="lex", domain=sp.QQ)
    return tuple(sp.expand(polynomial.as_expr()) for polynomial in basis.polys)


def principal_saturation_basis(generators: Iterable[object], factor: object,
                               variables: Sequence[sp.Symbol]
                               ) -> tuple[sp.Expr, ...]:
    """Return the reduced basis of ``I : factor^infinity`` over ``QQ``.

    The exact elimination identity is

    ``I:f^infinity = (I + <1-t*f>) intersect QQ[variables]``.

    Putting the auxiliary variable first in lexicographic order makes the
    elimination step literal.  This routine deliberately rejects inexact
    coefficients and undeclared variables.
    """

    variables_tuple = _strict_symbol_tuple(variables)
    ideal_generators = tuple(
        _checked_polynomial(generator, variables_tuple, "ideal generator")
        for generator in generators
    )
    divisor = _checked_polynomial(factor, variables_tuple, "saturation factor")
    if divisor == 0:
        raise ValueError("the saturation factor must be nonzero")
    auxiliary = sp.Dummy("saturation")
    elimination = sp.groebner(
        ideal_generators + (1 - auxiliary * divisor,),
        auxiliary, *variables_tuple, order="lex", domain=sp.QQ,
    )
    eliminated = tuple(
        sp.expand(polynomial.as_expr())
        for polynomial in elimination.polys
        if not polynomial.as_expr().has(auxiliary)
    )
    return _groebner_basis(eliminated, variables_tuple)


# ---------------------------------------------------------------------------
# Homogeneous brackets, incidence equations, and exact saturation
# ---------------------------------------------------------------------------


def plucker_symbols() -> tuple[sp.Symbol, ...]:
    return sp.symbols(" ".join(PLUCKER_NAMES))


def point_coordinate_symbols() -> tuple[sp.Symbol, ...]:
    return sp.symbols(" ".join(POINT_NAMES))


def _point_symbol_map() -> dict[int, tuple[sp.Symbol, sp.Symbol]]:
    coordinates = point_coordinate_symbols()
    return {i: (coordinates[2 * (i - 1)], coordinates[2 * (i - 1) + 1])
            for i in LABELS}


def _plucker_symbol_map() -> dict[tuple[int, int], sp.Symbol]:
    return {pair: symbol for pair, symbol in zip(
        itertools.combinations(LABELS, 2), plucker_symbols())}


def plucker_relation() -> sp.Expr:
    p12, p13, p14, p23, p24, p34 = plucker_symbols()
    return sp.expand(p12 * p34 - p13 * p24 + p14 * p23)


def incidence_equations() -> tuple[sp.Expr, ...]:
    """The six multihomogeneous equations ``p_ij=det(v_i,v_j)``."""

    points = _point_symbol_map()
    brackets = _plucker_symbol_map()
    equations: list[sp.Expr] = []
    for i, j in itertools.combinations(LABELS, 2):
        xi, yi = points[i]
        xj, yj = points[j]
        equations.append(sp.expand(brackets[(i, j)] - (xi * yj - xj * yi)))
    return tuple(equations)


def incidence_multidegrees() -> tuple[tuple[int, ...], ...]:
    """Column-scaling multidegrees of the six incidence equations.

    ``x_i,y_i`` have weight ``e_i`` and ``p_ij`` has weight ``e_i+e_j``.
    The Pluecker relation has weight ``(1,1,1,1)``.
    """

    return tuple(tuple(int(k in (i, j)) for k in LABELS)
                 for i, j in itertools.combinations(LABELS, 2))


def forbidden_minor_product() -> sp.Expr:
    return sp.prod(plucker_symbols())


def _weighted_degrees(expression: sp.Expr,
                      variables: tuple[sp.Symbol, ...],
                      weights: dict[sp.Symbol, tuple[int, ...]]
                      ) -> set[tuple[int, ...]]:
    polynomial = sp.Poly(expression, *variables, domain=sp.QQ)
    degrees: set[tuple[int, ...]] = set()
    for monomial, coefficient in polynomial.terms():
        if not coefficient:
            continue
        degree = [0, 0, 0, 0]
        for exponent, variable in zip(monomial, variables):
            weight = weights[variable]
            for index in range(4):
                degree[index] += exponent * weight[index]
        degrees.add(tuple(degree))
    return degrees


def _homogeneity_checks() -> tuple[bool, bool]:
    point_variables = point_coordinate_symbols()
    bracket_variables = plucker_symbols()
    all_variables = point_variables + bracket_variables
    weights: dict[sp.Symbol, tuple[int, ...]] = {}
    for label in LABELS:
        weight = tuple(int(index == label) for index in LABELS)
        weights[point_variables[2 * (label - 1)]] = weight
        weights[point_variables[2 * (label - 1) + 1]] = weight
    for (i, j), variable in zip(itertools.combinations(LABELS, 2),
                                bracket_variables):
        weights[variable] = tuple(int(index in (i, j)) for index in LABELS)
    incidence_ok = all(
        _weighted_degrees(equation, all_variables, weights) == {degree}
        for equation, degree in zip(incidence_equations(),
                                    incidence_multidegrees())
    )
    plucker_ok = (_weighted_degrees(plucker_relation(), all_variables, weights)
                  == {(1, 1, 1, 1)})
    return incidence_ok, plucker_ok


@dataclass(frozen=True)
class RealizationSchemeCertificate:
    """Replayable payload for the represented open Pluecker scheme."""

    forbidden_product: sp.Expr
    raw_basis: tuple[sp.Expr, ...]
    forbidden_saturated_basis: tuple[sp.Expr, ...]
    coordinate_saturated_bases: tuple[tuple[sp.Expr, ...], ...]
    contaminated_basis: tuple[sp.Expr, ...]
    contaminated_saturated_basis: tuple[sp.Expr, ...]
    missing_minor_saturated_basis: tuple[sp.Expr, ...]
    all_contaminated_bases: tuple[tuple[sp.Expr, ...], ...]
    all_contaminated_saturated_bases: tuple[tuple[sp.Expr, ...], ...]
    all_omitted_minor_saturated_bases: tuple[tuple[sp.Expr, ...], ...]
    incidence_raw_basis: tuple[sp.Expr, ...]
    incidence_forbidden_saturated_basis: tuple[sp.Expr, ...]
    incidence_elimination_basis: tuple[sp.Expr, ...]
    incidence_saturated_elimination_basis: tuple[sp.Expr, ...]
    incidence_plucker_residual: sp.Expr
    incidence_homogeneous: bool
    plucker_homogeneous: bool

    def __post_init__(self) -> None:
        bases = (
            self.raw_basis, self.forbidden_saturated_basis,
            self.contaminated_basis, self.contaminated_saturated_basis,
            self.missing_minor_saturated_basis,
            self.incidence_raw_basis,
            self.incidence_forbidden_saturated_basis,
        )
        if any(not isinstance(field, tuple) for field in bases):
            raise TypeError("scheme-certificate basis fields must be tuples")
        if (not isinstance(self.coordinate_saturated_bases, tuple)
                or any(not isinstance(basis, tuple)
                       for basis in self.coordinate_saturated_bases)):
            raise TypeError("coordinate saturation bases must be nested tuples")
        all_six_panels = (
            self.all_contaminated_bases,
            self.all_contaminated_saturated_bases,
            self.all_omitted_minor_saturated_bases,
        )
        if any(not isinstance(panel, tuple) or len(panel) != 6
               or any(not isinstance(basis, tuple) for basis in panel)
               for panel in all_six_panels):
            raise TypeError("all-minor saturation panels need six tuple bases")
        elimination_bases = (
            self.incidence_elimination_basis,
            self.incidence_saturated_elimination_basis,
        )
        if any(not isinstance(basis, tuple) for basis in elimination_bases):
            raise TypeError("incidence elimination bases must be tuples")
        for basis in (bases + self.coordinate_saturated_bases
                      + tuple(basis for panel in all_six_panels
                              for basis in panel)
                      + elimination_bases):
            for expression in basis:
                _exact_expr(expression, "scheme-certificate basis element")
        if type(self.incidence_homogeneous) is not bool or type(
                self.plucker_homogeneous) is not bool:
            raise TypeError("scheme-certificate flags must be exact booleans")
        _exact_expr(self.forbidden_product, "forbidden-minor product")
        _exact_expr(self.incidence_plucker_residual, "incidence residual")

    def verifies(self) -> bool:
        return verify_scheme_certificate(self)


def _build_scheme_certificate() -> RealizationSchemeCertificate:
    variables = plucker_symbols()
    relation = plucker_relation()
    product = forbidden_minor_product()
    raw = _groebner_basis((relation,), variables)
    saturated = principal_saturation_basis((relation,), product, variables)
    coordinate_saturations = tuple(
        principal_saturation_basis((relation,), variable, variables)
        for variable in variables
    )

    # A deliberately contaminated homogeneous ideal has an extra component
    # on p12=0.  Inverting all forbidden brackets removes exactly that factor.
    contaminated = _groebner_basis((variables[0] * relation,), variables)
    contaminated_saturated = principal_saturation_basis(
        (variables[0] * relation,), product, variables)
    product_missing_p12 = sp.prod(variables[1:])
    missing_saturated = principal_saturation_basis(
        (variables[0] * relation,), product_missing_p12, variables)

    # Repeat the planted-component control in every forbidden coordinate.
    # This distinguishes "the product happens to contain p12" from the
    # all-six-minors localization asserted by the theorem boundary.
    all_contaminated = tuple(
        _groebner_basis((variable * relation,), variables)
        for variable in variables
    )
    all_contaminated_saturated = tuple(
        principal_saturation_basis((variable * relation,), product, variables)
        for variable in variables
    )
    all_omitted_saturated = tuple(
        principal_saturation_basis(
            (variable * relation,),
            sp.prod(other for other in variables if other != variable),
            variables,
        )
        for variable in variables
    )

    point_map = _point_symbol_map()
    substitutions: dict[sp.Symbol, sp.Expr] = {}
    for i, j in itertools.combinations(LABELS, 2):
        xi, yi = point_map[i]
        xj, yj = point_map[j]
        substitutions[_plucker_symbol_map()[(i, j)]] = xi * yj - xj * yi
    residual = sp.expand(relation.subs(substitutions))
    incidence_variables = point_coordinate_symbols() + variables
    incidence_generators = incidence_equations() + (relation,)
    incidence_raw = _groebner_basis(incidence_generators,
                                    incidence_variables)
    incidence_saturated = principal_saturation_basis(
        incidence_generators, product, incidence_variables)
    point_variable_set = set(point_coordinate_symbols())
    incidence_elimination = _groebner_basis(
        (polynomial for polynomial in incidence_raw
         if not polynomial.free_symbols & point_variable_set),
        variables,
    )
    incidence_saturated_elimination = _groebner_basis(
        (polynomial for polynomial in incidence_saturated
         if not polynomial.free_symbols & point_variable_set),
        variables,
    )
    incidence_homogeneous, plucker_homogeneous = _homogeneity_checks()
    return RealizationSchemeCertificate(
        forbidden_product=product,
        raw_basis=raw,
        forbidden_saturated_basis=saturated,
        coordinate_saturated_bases=coordinate_saturations,
        contaminated_basis=contaminated,
        contaminated_saturated_basis=contaminated_saturated,
        missing_minor_saturated_basis=missing_saturated,
        all_contaminated_bases=all_contaminated,
        all_contaminated_saturated_bases=all_contaminated_saturated,
        all_omitted_minor_saturated_bases=all_omitted_saturated,
        incidence_raw_basis=incidence_raw,
        incidence_forbidden_saturated_basis=incidence_saturated,
        incidence_elimination_basis=incidence_elimination,
        incidence_saturated_elimination_basis=(
            incidence_saturated_elimination),
        incidence_plucker_residual=residual,
        incidence_homogeneous=incidence_homogeneous,
        plucker_homogeneous=plucker_homogeneous,
    )


def realization_scheme_certificate() -> RealizationSchemeCertificate:
    return _build_scheme_certificate()


def verify_scheme_certificate(certificate: RealizationSchemeCertificate) -> bool:
    if not isinstance(certificate, RealizationSchemeCertificate):
        raise TypeError("expected a RealizationSchemeCertificate")
    expected = _build_scheme_certificate()
    return (
        certificate == expected
        and certificate.forbidden_product == forbidden_minor_product()
        and certificate.raw_basis == (plucker_relation(),)
        and certificate.forbidden_saturated_basis == certificate.raw_basis
        and all(basis == certificate.raw_basis
                for basis in certificate.coordinate_saturated_bases)
        and certificate.contaminated_basis != certificate.raw_basis
        and certificate.contaminated_saturated_basis == certificate.raw_basis
        and certificate.missing_minor_saturated_basis
        == certificate.contaminated_basis
        and all(basis != certificate.raw_basis
                for basis in certificate.all_contaminated_bases)
        and all(basis == certificate.raw_basis
                for basis in certificate.all_contaminated_saturated_bases)
        and certificate.all_omitted_minor_saturated_bases
        == certificate.all_contaminated_bases
        and certificate.incidence_forbidden_saturated_basis
        == certificate.incidence_raw_basis
        and certificate.incidence_elimination_basis
        == certificate.raw_basis
        and certificate.incidence_saturated_elimination_basis
        == certificate.raw_basis
        and certificate.incidence_plucker_residual == 0
        and certificate.incidence_homogeneous
        and certificate.plucker_homogeneous
    )


# ---------------------------------------------------------------------------
# The framed ordered quotient and all six cross-ratio transforms
# ---------------------------------------------------------------------------


def projective_frame_columns(L: object | None = None,
                             M: object | None = None
                             ) -> tuple[tuple[sp.Expr, sp.Expr], ...]:
    if L is None:
        L = sp.Symbol("L")
    if M is None:
        M = sp.Symbol("M")
    l_value = _exact_expr(L, "L")
    m_value = _exact_expr(M, "M")
    return ((sp.Integer(1), sp.Integer(0)),
            (sp.Integer(0), sp.Integer(1)),
            (sp.Integer(1), sp.Integer(1)),
            (l_value, m_value))


def projective_frame_minors(L: object | None = None,
                            M: object | None = None
                            ) -> tuple[tuple[str, sp.Expr], ...]:
    columns = projective_frame_columns(L, M)
    values: list[tuple[str, sp.Expr]] = []
    for (i, left), (j, right) in itertools.combinations(
            tuple(zip(LABELS, columns)), 2):
        determinant = sp.expand(left[0] * right[1] - right[0] * left[1])
        values.append((f"p{i}{j}", determinant))
    return tuple(values)


def frame_puncture_divisor(L: object | None = None,
                           M: object | None = None) -> sp.Expr:
    if L is None:
        L = sp.Symbol("L")
    if M is None:
        M = sp.Symbol("M")
    l_value = _exact_expr(L, "L")
    m_value = _exact_expr(M, "M")
    # A harmless global sign is chosen so the three named factors read
    # lambda=0, infinity, and lambda=1 in that order.
    return sp.expand(l_value * m_value * (l_value - m_value))


def _signed_minor(minors: dict[tuple[int, int], sp.Expr],
                  i: int, j: int) -> sp.Expr:
    if i == j:
        return sp.Integer(0)
    if i < j:
        return minors[(i, j)]
    return -minors[(j, i)]


def cross_ratio_from_minors(order: Sequence[int],
                            minors: Sequence[tuple[str, object]]) -> sp.Expr:
    permutation = validate_label_order(order)
    if not isinstance(minors, (tuple, list)) or len(minors) != 6:
        raise ValueError("exactly six named U_(2,4) minors are required")
    values: dict[tuple[int, int], sp.Expr] = {}
    expected_names = tuple(f"p{i}{j}" for i, j in
                           itertools.combinations(LABELS, 2))
    names = tuple(item[0] for item in minors
                  if isinstance(item, tuple) and len(item) == 2)
    if names != expected_names:
        raise ValueError("minor names/order do not match p12,...,p34")
    for (i, j), (_name, value) in zip(itertools.combinations(LABELS, 2),
                                      minors):
        values[(i, j)] = _exact_expr(value, f"minor p{i}{j}")
    a, b, c, d = permutation
    numerator = _signed_minor(values, a, c) * _signed_minor(values, b, d)
    denominator = _signed_minor(values, a, d) * _signed_minor(values, b, c)
    if denominator == 0:
        raise ZeroDivisionError("cross ratio has a zero bracket denominator")
    return sp.cancel(numerator / denominator)


def validate_label_order(order: Sequence[int]) -> tuple[int, int, int, int]:
    if not isinstance(order, (tuple, list)) or len(order) != 4:
        raise ValueError("a label order must contain exactly four entries")
    if any(type(entry) is not int for entry in order):
        raise TypeError("label permutations use exact integer labels")
    result = tuple(order)
    if sorted(result) != list(LABELS):
        raise ValueError("a label order must be a permutation of (1,2,3,4)")
    return result  # type: ignore[return-value]


def cross_ratio_transform(order: Sequence[int],
                          coordinate: object | None = None) -> sp.Expr:
    if coordinate is None:
        coordinate = sp.Symbol("lambda")
    lam = _exact_expr(coordinate, "cross-ratio coordinate")
    affine_minors = projective_frame_minors(lam, sp.Integer(1))
    return sp.cancel(cross_ratio_from_minors(order, affine_minors))


def anharmonic_transforms(coordinate: object | None = None
                          ) -> tuple[sp.Expr, ...]:
    if coordinate is None:
        coordinate = sp.Symbol("lambda")
    lam = _exact_expr(coordinate, "cross-ratio coordinate")
    return (
        lam,
        sp.cancel(1 - lam),
        sp.cancel(1 / lam),
        sp.cancel(1 / (1 - lam)),
        sp.cancel(lam / (lam - 1)),
        sp.cancel((lam - 1) / lam),
    )


def anharmonic_partition(coordinate: object | None = None
                         ) -> tuple[tuple[sp.Expr,
                                          tuple[tuple[int, int, int, int], ...]], ...]:
    if coordinate is None:
        coordinate = sp.Symbol("lambda")
    lam = _exact_expr(coordinate, "cross-ratio coordinate")
    transforms = anharmonic_transforms(lam)
    buckets: list[list[tuple[int, int, int, int]]] = [
        [] for _ in transforms
    ]
    for permutation in itertools.permutations(LABELS):
        actual = cross_ratio_transform(permutation, lam)
        matches = [index for index, expected in enumerate(transforms)
                   if sp.cancel(actual - expected) == 0]
        if len(matches) != 1:
            raise AssertionError("an S4 permutation did not have one transform")
        buckets[matches[0]].append(permutation)
    return tuple((transform, tuple(bucket))
                 for transform, bucket in zip(transforms, buckets))


def homogeneous_mobius_pair(transform: object,
                            L: object | None = None,
                            M: object | None = None
                            ) -> tuple[sp.Expr, sp.Expr]:
    if L is None:
        L = sp.Symbol("L")
    if M is None:
        M = sp.Symbol("M")
    l_symbol = _exact_expr(L, "L")
    m_symbol = _exact_expr(M, "M")
    if not isinstance(l_symbol, sp.Symbol) or not isinstance(m_symbol, sp.Symbol):
        raise TypeError("homogeneous Mobius coordinates L,M must be symbols")
    if l_symbol == m_symbol:
        raise ValueError("homogeneous Mobius coordinates must be distinct")
    lam = sp.Symbol("lambda")
    expression = _exact_expr(transform, "Mobius transform")
    unexpected = expression.free_symbols - {lam}
    if unexpected:
        raise ValueError("Mobius transform may depend only on lambda")
    substituted = sp.cancel(expression.subs({lam: l_symbol / m_symbol}))
    numerator, denominator = (sp.expand(part) for part in
                              sp.fraction(sp.together(substituted)))
    if numerator == 0 or denominator == 0:
        raise ValueError("Mobius transform must be nonconstant and defined generically")
    numerator_poly = sp.Poly(numerator, l_symbol, m_symbol, domain=sp.QQ)
    denominator_poly = sp.Poly(denominator, l_symbol, m_symbol, domain=sp.QQ)
    if numerator_poly.total_degree() != 1 or denominator_poly.total_degree() != 1:
        raise ValueError("expected a homogeneous linear Mobius pair")
    # Normalize the common rational content/sign for deterministic payloads.
    coefficients = numerator_poly.coeffs() + denominator_poly.coeffs()
    denominator_lcm = math.lcm(*(int(value.q) for value in coefficients))
    integer_coefficients = [int(value * denominator_lcm)
                            for value in coefficients]
    common_gcd = math.gcd(*[abs(value) for value in integer_coefficients
                            if value])
    scale = sp.Rational(denominator_lcm, common_gcd)
    normalized_numerator = sp.expand(scale * numerator)
    normalized_denominator = sp.expand(scale * denominator)
    ordered_coefficients = (
        sp.Poly(normalized_numerator, l_symbol, m_symbol).coeff_monomial(l_symbol),
        sp.Poly(normalized_numerator, l_symbol, m_symbol).coeff_monomial(m_symbol),
        sp.Poly(normalized_denominator, l_symbol, m_symbol).coeff_monomial(l_symbol),
        sp.Poly(normalized_denominator, l_symbol, m_symbol).coeff_monomial(m_symbol),
    )
    first = next(value for value in ordered_coefficients if value)
    if first < 0:
        normalized_numerator = -normalized_numerator
        normalized_denominator = -normalized_denominator
    return normalized_numerator, normalized_denominator


def coarse_j_invariant(coordinate: object | None = None) -> sp.Expr:
    if coordinate is None:
        coordinate = sp.Symbol("lambda")
    lam = _exact_expr(coordinate, "cross-ratio coordinate")
    return sp.cancel(256 * (1 - lam + lam ** 2) ** 3
                     / (lam ** 2 * (1 - lam) ** 2))


# ---------------------------------------------------------------------------
# Ordinary and orbifold fundamental groups
# ---------------------------------------------------------------------------


PresentationWord = tuple[tuple[str, int], ...]


@dataclass(frozen=True)
class GroupPresentation:
    """A small exact presentation; each stored relator is equal to one."""

    name: str
    generators: tuple[str, ...]
    relators: tuple[PresentationWord, ...]
    interpretation: str

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name:
            raise ValueError("a presentation needs a nonempty name")
        if (not isinstance(self.generators, tuple)
                or any(not isinstance(generator, str) or not generator
                       for generator in self.generators)):
            raise TypeError("presentation generators must be nonempty strings")
        if len(set(self.generators)) != len(self.generators):
            raise ValueError("presentation generators must be distinct")
        if not isinstance(self.relators, tuple):
            raise TypeError("presentation relators must be a tuple")
        for relator in self.relators:
            if not isinstance(relator, tuple):
                raise TypeError("each presentation relator must be a tuple")
            for generator, sign in relator:
                if generator not in self.generators or type(sign) is not int:
                    raise ValueError("malformed presentation letter")
                if sign not in (-1, 1):
                    raise ValueError("presentation words use unit exponents")
        if not isinstance(self.interpretation, str):
            raise TypeError("presentation interpretation must be text")


def ordered_fundamental_group() -> GroupPresentation:
    return GroupPresentation(
        name="pi1(M_0,4)",
        generators=("gamma_0", "gamma_1", "gamma_infinity"),
        relators=((('gamma_0', 1), ('gamma_1', 1),
                    ('gamma_infinity', 1)),),
        interpretation=("positively oriented puncture loops; eliminating "
                        "gamma_infinity gives the free group F2"),
    )


def effective_orbifold_fundamental_group() -> GroupPresentation:
    return GroupPresentation(
        name="pi1_orb(M_0,4/S3_effective)",
        generators=("s", "r"),
        relators=((('s', 1), ('s', 1)),
                   (('r', 1), ('r', 1), ('r', 1))),
        interpretation=("C2*C3 = PSL(2,Z), with orbifold orders 2,3 and "
                        "one cusp at j=infinity"),
    )


def coarse_quotient_fundamental_group() -> GroupPresentation:
    return GroupPresentation(
        name="pi1(A1_j)", generators=(), relators=(),
        interpretation=("ordinary fundamental group of the coarse complex "
                        "j-line; orbifold stabilizers have been forgotten"),
    )


@dataclass(frozen=True)
class ModuliQuotientCertificate:
    """Replayable separation of ordered, effective, and stacky quotients."""

    punctures: tuple[tuple[int, int], ...]
    puncture_divisor: sp.Expr
    transform_partition: tuple[
        tuple[sp.Expr, tuple[tuple[int, int, int, int], ...]], ...]
    ineffective_kernel: tuple[tuple[int, int, int, int], ...]
    coarse_j: sp.Expr
    order_two_divisor: sp.Expr
    order_three_divisor: sp.Expr
    ordered_pi1: GroupPresentation
    effective_orbifold_pi1: GroupPresentation
    coarse_pi1: GroupPresentation
    stack_exact_sequence: tuple[str, str, str]

    def __post_init__(self) -> None:
        if not isinstance(self.punctures, tuple) or len(self.punctures) != 3:
            raise ValueError("the ordered quotient needs exactly three punctures")
        for point in self.punctures:
            if (not isinstance(point, tuple) or len(point) != 2
                    or any(type(value) is not int for value in point)
                    or point == (0, 0)):
                raise ValueError("punctures must be exact projective integer pairs")
        for expression in (self.puncture_divisor, self.coarse_j,
                           self.order_two_divisor, self.order_three_divisor):
            _exact_expr(expression, "moduli-certificate expression")
        if (not isinstance(self.transform_partition, tuple)
                or len(self.transform_partition) != 6):
            raise ValueError("the transform partition needs six fibers")
        for transform, permutations in self.transform_partition:
            _exact_expr(transform, "anharmonic transform")
            if not isinstance(permutations, tuple) or len(permutations) != 4:
                raise ValueError("each anharmonic fiber needs four permutations")
            for permutation in permutations:
                validate_label_order(permutation)
        if (not isinstance(self.ineffective_kernel, tuple)
                or len(self.ineffective_kernel) != 4):
            raise ValueError("the ineffective kernel needs four permutations")
        for permutation in self.ineffective_kernel:
            validate_label_order(permutation)
        if any(not isinstance(presentation, GroupPresentation)
               for presentation in (self.ordered_pi1,
                                     self.effective_orbifold_pi1,
                                     self.coarse_pi1)):
            raise TypeError("quotient fundamental groups need exact presentations")
        if not isinstance(self.stack_exact_sequence, tuple) or len(
                self.stack_exact_sequence) != 3:
            raise ValueError("the stack exact sequence needs kernel,middle,quotient")
        if any(not isinstance(term, str) or not term
               for term in self.stack_exact_sequence):
            raise TypeError("stack exact-sequence terms must be nonempty text")

    def verifies(self) -> bool:
        return verify_moduli_certificate(self)


def _build_moduli_certificate() -> ModuliQuotientCertificate:
    lam = sp.Symbol("lambda")
    L, M = sp.symbols("L M")
    partition = anharmonic_partition(lam)
    ineffective = partition[0][1]
    return ModuliQuotientCertificate(
        punctures=((0, 1), (1, 1), (1, 0)),
        puncture_divisor=frame_puncture_divisor(L, M),
        transform_partition=partition,
        ineffective_kernel=ineffective,
        coarse_j=coarse_j_invariant(lam),
        order_two_divisor=sp.expand((lam + 1) * (2 * lam - 1) * (lam - 2)),
        order_three_divisor=sp.expand(lam ** 2 - lam + 1),
        ordered_pi1=ordered_fundamental_group(),
        effective_orbifold_pi1=effective_orbifold_fundamental_group(),
        coarse_pi1=coarse_quotient_fundamental_group(),
        stack_exact_sequence=("V4", "pi1_orb([M_0,4/S4])",
                              "PSL(2,Z)"),
    )


def moduli_quotient_certificate() -> ModuliQuotientCertificate:
    return _build_moduli_certificate()


def verify_moduli_certificate(certificate: ModuliQuotientCertificate) -> bool:
    if not isinstance(certificate, ModuliQuotientCertificate):
        raise TypeError("expected a ModuliQuotientCertificate")
    expected = _build_moduli_certificate()
    if certificate != expected:
        return False
    lam = sp.Symbol("lambda")
    transforms = tuple(item[0] for item in certificate.transform_partition)
    if len(transforms) != 6 or any(len(item[1]) != 4
                                   for item in certificate.transform_partition):
        return False
    if set(itertools.chain.from_iterable(
            item[1] for item in certificate.transform_partition)) != set(
                itertools.permutations(LABELS)):
        return False
    expected_kernel = {
        (1, 2, 3, 4), (2, 1, 4, 3),
        (3, 4, 1, 2), (4, 3, 2, 1),
    }
    if set(certificate.ineffective_kernel) != expected_kernel:
        return False
    if any(sp.cancel(coarse_j_invariant(transform) - certificate.coarse_j) != 0
           for transform in transforms):
        return False
    L, M = sp.symbols("L M")
    for transform in transforms:
        numerator, denominator = homogeneous_mobius_pair(transform, L, M)
        matrix = sp.Matrix([
            [sp.Poly(numerator, L, M).coeff_monomial(L),
             sp.Poly(numerator, L, M).coeff_monomial(M)],
            [sp.Poly(denominator, L, M).coeff_monomial(L),
             sp.Poly(denominator, L, M).coeff_monomial(M)],
        ])
        if matrix.det() == 0:
            return False
    return (
        certificate.puncture_divisor == sp.expand(L * M * (L - M))
        and certificate.ordered_pi1.generators
        == ("gamma_0", "gamma_1", "gamma_infinity")
        and len(certificate.ordered_pi1.relators) == 1
        and certificate.effective_orbifold_pi1.generators == ("s", "r")
        and tuple(len(relator) for relator
                  in certificate.effective_orbifold_pi1.relators) == (2, 3)
        and certificate.coarse_pi1.generators == ()
    )
