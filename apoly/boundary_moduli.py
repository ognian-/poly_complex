"""One controlled Work-58 boundary enlargement and its exact solution scheme.

Work 58 sends both formal variables to the same nontrivial simple object.  The
single enlargement chosen *before solving* in Work 75 is to attach independent
central insertion weights ``u`` and ``v`` to the two variable occurrences:

``a -> u X`` and ``b -> v X``.

No module object, boundary vector, associator, or cylinder is changed.  With
the categorical-dimension character ``d`` the scalar image is therefore
``f(u*d,v*d)``.  Requiring the formal image ``f(a,b)`` gives the universal
equations ``d*u=a`` and ``d*v=b``.  This is an honest algebraic enrichment,
but the formal weights themselves carry the two variables; it is not a
classification of TV boundary conditions and does not establish categorical
rigidity.

For the Fibonacci fusion rule the exact solution scheme is finite etale of
degree two over ``QQ[a,b]``.  Its two geometric dimension roots are Galois
conjugate, while only the positive root has the complete Work-58 boundary
datum.  For each fixed pointed Work-58 cocycle the scheme is one reduced
rational section.  The two cocycle choices are kept as external discrete
objects rather than inferred from the scalar equations.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import sympy as sp

from .boundary_state import (
    fibonacci_regular_boundary,
    pointed_z2_regular_boundary,
    regular_simple_ansatz_obstruction,
)
from .phi_fiber_types import (
    IntegralHomologyProfile,
    ScalarForgetfulFunctor,
    ScalarPoint,
    ScalarRingMap,
    build_m0_fiber_certificate,
    build_realization_fiber_certificate,
)


__all__ = [
    "BoundarySchemeCertificate",
    "QuadraticBaseChangeCertificate",
    "GeometricBoundarySection",
    "OriginalBoundaryProfile",
    "WeightedBoundaryRecord",
    "BoundaryIdentityFunctorLaws",
    "BoundarySolutionGroupoid",
    "BoundaryModuliCertificate",
    "CrossFiberComparison",
    "weighted_monomial_state",
    "weighted_monomial_pairing",
    "weighted_face_pairing",
    "fibonacci_weight_scheme",
    "pointed_weight_scheme",
    "build_boundary_moduli_certificate",
    "build_cross_fiber_comparison",
]


def _exact(value: object, label: str) -> sp.Expr:
    if isinstance(value, (bool, float, complex, str)):
        raise TypeError(f"{label} must be exact")
    try:
        result = sp.sympify(value)
    except (TypeError, ValueError, AttributeError, sp.SympifyError) as exc:
        raise TypeError(f"{label} must be exact symbolic data") from exc
    if result in (sp.true, sp.false) or result.has(sp.Float):
        raise TypeError(f"{label} must be exact")
    return sp.expand(result)


def _natural_pair(exponents: object) -> tuple[int, int]:
    if type(exponents) is not tuple or len(exponents) != 2 \
            or any(type(value) is not int for value in exponents):
        raise TypeError("exponents must be a pair of literal integers")
    if any(value < 0 for value in exponents):
        raise ValueError("weighted boundary exponents must be nonnegative")
    return exponents


def _fusion_parameter(value: object) -> int:
    if type(value) is not int or value not in (0, 1):
        raise ValueError("the bounded panel supports pointed n=0 or Fibonacci n=1")
    return value


def weighted_monomial_state(
    fusion_parameter: int,
    exponents: tuple[int, int],
    weight_a: object,
    weight_b: object,
) -> sp.ImmutableMatrix:
    """Return the Grothendieck state of ``(uX)^i (vX)^j`` exactly."""

    n = _fusion_parameter(fusion_parameter)
    i, j = _natural_pair(exponents)
    u = _exact(weight_a, "a insertion weight")
    v = _exact(weight_b, "b insertion weight")
    fusion_x = sp.ImmutableMatrix(((0, 1), (1, n)))
    unit = sp.ImmutableMatrix(((1,), (0,)))
    return sp.ImmutableMatrix(sp.expand(u ** i * v ** j)
                              * (fusion_x ** (i + j)) * unit)


def weighted_monomial_pairing(
    fusion_parameter: int,
    dimension: object,
    exponents: tuple[int, int],
    weight_a: object,
    weight_b: object,
) -> sp.Expr:
    """Pair one weighted monomial with the dimension character ``(1,d)``."""

    n = _fusion_parameter(fusion_parameter)
    d = _exact(dimension, "categorical dimension")
    state = weighted_monomial_state(n, exponents, weight_a, weight_b)
    return sp.expand((sp.ImmutableMatrix(((1, d),)) * state)[0, 0])


def weighted_face_pairing(
    fusion_parameter: int,
    dimension: object,
    terms: tuple[tuple[int, int, int], ...],
    weight_a: object,
    weight_b: object,
) -> sp.Expr:
    """Pair a finite signed polynomial term family with the weighted state."""

    if type(terms) is not tuple or not terms:
        raise ValueError("a weighted face family must be a nonempty tuple")
    total = sp.S.Zero
    for term in terms:
        if type(term) is not tuple or len(term) != 3:
            raise TypeError("a face term is (coefficient,a exponent,b exponent)")
        coefficient, i, j = term
        if type(coefficient) is not int or isinstance(coefficient, bool):
            raise TypeError("face coefficients must be literal integers")
        _natural_pair((i, j))
        total += coefficient * weighted_monomial_pairing(
            fusion_parameter, dimension, (i, j), weight_a, weight_b
        )
    return sp.expand(total)


U, V, D, A, B = sp.symbols("u v d a b")
SCHEME_VARIABLES = (U, V, D, A, B)


def _groebner_tuple(equations: tuple[sp.Expr, ...]) -> tuple[sp.Expr, ...]:
    basis = sp.groebner(equations, *SCHEME_VARIABLES, order="lex")
    return tuple(sp.expand(item.as_expr()) for item in basis.polys)


@dataclass(frozen=True)
class QuadraticBaseChangeCertificate:
    """The explicit scalar extension used to split the Fibonacci scheme."""

    name: str
    source_domain: str
    source_variables: tuple[str, ...]
    target_domain: str
    target_variables: tuple[str, ...]
    algebraic_generator: sp.Expr
    minimal_polynomial_coefficients: tuple[int, ...]
    generator_images: tuple[sp.Expr, ...]
    extension_degree: int

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise TypeError("a base change needs a name")
        if type(self.source_variables) is not tuple \
                or type(self.target_variables) is not tuple:
            raise TypeError("base-change variables must be ordered tuples")
        if any(type(item) is not str or not item.isidentifier()
               for item in self.source_variables + self.target_variables):
            raise TypeError("base-change variables must be identifier names")
        if type(self.minimal_polynomial_coefficients) is not tuple \
                or any(type(item) is not int
                       for item in self.minimal_polynomial_coefficients):
            raise TypeError("minimal-polynomial coefficients must be integers")
        if type(self.generator_images) is not tuple:
            raise TypeError("base-change generator images must be a tuple")
        object.__setattr__(self, "algebraic_generator", _exact(
            self.algebraic_generator, "algebraic generator"
        ))
        object.__setattr__(self, "generator_images", tuple(
            _exact(item, "base-change generator image")
            for item in self.generator_images
        ))
        if type(self.extension_degree) is not int or self.extension_degree <= 0:
            raise TypeError("the extension degree must be positive")

    def verifies(self) -> bool:
        try:
            a, b = sp.symbols("a b")
            field = sp.QQ.algebraic_field(sp.sqrt(5))
            polynomial = sum(
                coefficient * sp.Symbol("t") ** (
                    len(self.minimal_polynomial_coefficients) - index - 1
                )
                for index, coefficient
                in enumerate(self.minimal_polynomial_coefficients)
            )
            field.convert(self.algebraic_generator)
            for image in self.generator_images:
                sp.Poly(image, a, b, domain=field)
            return bool(
                self.name == "QQ[a,b] -> QQ(sqrt(5))[a,b]"
                and self.source_domain == "QQ"
                and self.source_variables == ("a", "b")
                and self.target_domain == "QQ(sqrt(5))"
                and self.target_variables == ("a", "b")
                and self.algebraic_generator == sp.sqrt(5)
                and self.minimal_polynomial_coefficients == (1, 0, -5)
                and sp.expand(polynomial.subs(
                    sp.Symbol("t"), self.algebraic_generator
                )) == 0
                and self.generator_images == (a, b)
                and self.extension_degree == 2
                and field.ext.minpoly.degree() == 2
            )
        except Exception:
            return False


def _fibonacci_base_change() -> QuadraticBaseChangeCertificate:
    result = QuadraticBaseChangeCertificate(
        "QQ[a,b] -> QQ(sqrt(5))[a,b]",
        "QQ",
        ("a", "b"),
        "QQ(sqrt(5))",
        ("a", "b"),
        sp.sqrt(5),
        (1, 0, -5),
        (A, B),
        2,
    )
    if not result.verifies():
        raise AssertionError("the Fibonacci quadratic base change failed")
    return result


@dataclass(frozen=True)
class GeometricBoundarySection:
    """One section, recorded in the coefficient ring where it exists."""

    name: str
    fusion_parameter: int
    base_change_name: str
    coefficient_ring: str
    dimension: sp.Expr
    weight_u: sp.Expr
    weight_v: sp.Expr
    work58_datum_constructed: bool

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise TypeError("a geometric section needs a name")
        _fusion_parameter(self.fusion_parameter)
        if type(self.base_change_name) is not str or not self.base_change_name:
            raise TypeError("a geometric section needs its base-change map")
        if type(self.coefficient_ring) is not str or not self.coefficient_ring:
            raise TypeError("a geometric section needs its coefficient ring")
        object.__setattr__(self, "dimension", _exact(
            self.dimension, "section dimension"
        ))
        object.__setattr__(self, "weight_u", _exact(
            self.weight_u, "section u weight"
        ))
        object.__setattr__(self, "weight_v", _exact(
            self.weight_v, "section v weight"
        ))
        if type(self.work58_datum_constructed) is not bool:
            raise TypeError("the Work-58 realization flag must be Boolean")

    def verifies(self) -> bool:
        try:
            if self.fusion_parameter == 1:
                field = sp.QQ.algebraic_field(sp.sqrt(5))
                positive = (1 + sp.sqrt(5)) / 2
                negative = (1 - sp.sqrt(5)) / 2
                expected_by_name = {
                    "fibonacci-positive-section": (
                        positive,
                        sp.expand(A * (positive - 1)),
                        sp.expand(B * (positive - 1)),
                        True,
                    ),
                    "fibonacci-negative-section": (
                        negative,
                        sp.expand(A * (negative - 1)),
                        sp.expand(B * (negative - 1)),
                        False,
                    ),
                }
                expected_section = expected_by_name.get(self.name)
                if expected_section is None \
                        or self.coefficient_ring != "QQ(sqrt(5))[a,b]" \
                        or self.base_change_name \
                        != "QQ[a,b] -> QQ(sqrt(5))[a,b]":
                    return False
            else:
                field = sp.QQ
                expected_section = (sp.Integer(1), A, B, True)
                if self.name != "pointed-rational-section" \
                        or self.coefficient_ring != "QQ[a,b]" \
                        or self.base_change_name != "identity on QQ[a,b]":
                    return False
            field.convert(self.dimension)
            sp.Poly(self.weight_u, A, B, domain=field)
            sp.Poly(self.weight_v, A, B, domain=field)
            return bool(
                (
                    self.dimension,
                    self.weight_u,
                    self.weight_v,
                    self.work58_datum_constructed,
                ) == expected_section
                and sp.expand(
                    self.dimension ** 2
                    - self.fusion_parameter * self.dimension - 1
                ) == 0
                and sp.expand(self.dimension * self.weight_u - A) == 0
                and sp.expand(self.dimension * self.weight_v - B) == 0
            )
        except Exception:
            return False


def _geometric_sections(
    fusion_parameter: int,
) -> tuple[GeometricBoundarySection, ...]:
    if _fusion_parameter(fusion_parameter) == 1:
        positive = (1 + sp.sqrt(5)) / 2
        negative = (1 - sp.sqrt(5)) / 2
        return (
            GeometricBoundarySection(
                "fibonacci-positive-section",
                1,
                "QQ[a,b] -> QQ(sqrt(5))[a,b]",
                "QQ(sqrt(5))[a,b]",
                positive,
                sp.expand(A * (positive - 1)),
                sp.expand(B * (positive - 1)),
                True,
            ),
            GeometricBoundarySection(
                "fibonacci-negative-section",
                1,
                "QQ[a,b] -> QQ(sqrt(5))[a,b]",
                "QQ(sqrt(5))[a,b]",
                negative,
                sp.expand(A * (negative - 1)),
                sp.expand(B * (negative - 1)),
                False,
            ),
        )
    return (
        GeometricBoundarySection(
            "pointed-rational-section",
            0,
            "identity on QQ[a,b]",
            "QQ[a,b]",
            sp.Integer(1),
            A,
            B,
            True,
        ),
    )


@dataclass(frozen=True)
class BoundarySchemeCertificate:
    """Exact affine solution scheme for one fusion-dimension equation."""

    name: str
    fusion_parameter: int
    equations: tuple[sp.Expr, ...]
    groebner_basis: tuple[sp.Expr, ...]
    relative_rank: int
    geometric_dimension_roots: tuple[sp.Expr, ...]
    weight_solutions: tuple[tuple[sp.Expr, sp.Expr], ...]
    reduced: bool
    finite_etale: bool
    galois_orbit_size: int
    geometric_base_change: QuadraticBaseChangeCertificate | None
    geometric_sections: tuple[GeometricBoundarySection, ...]
    work58_realized_roots: tuple[sp.Expr, ...]
    unconstructed_roots: tuple[sp.Expr, ...]
    classification: str

    def __post_init__(self) -> None:
        if type(self.name) is not str or not self.name:
            raise TypeError("a boundary scheme needs a name")
        _fusion_parameter(self.fusion_parameter)
        if type(self.equations) is not tuple or len(self.equations) != 3:
            raise TypeError("the weighted scheme has exactly three equations")
        equations = tuple(_exact(item, "scheme equation") for item in self.equations)
        basis = tuple(_exact(item, "Groebner basis entry")
                      for item in self.groebner_basis)
        object.__setattr__(self, "equations", equations)
        object.__setattr__(self, "groebner_basis", basis)
        if type(self.relative_rank) is not int or self.relative_rank <= 0:
            raise TypeError("the relative scheme rank must be positive")
        if any(type(flag) is not bool for flag in (self.reduced, self.finite_etale)):
            raise TypeError("scheme flags must be Boolean")
        if type(self.galois_orbit_size) is not int or self.galois_orbit_size <= 0:
            raise TypeError("the Galois orbit size must be positive")
        if self.geometric_base_change is not None \
                and not isinstance(
                    self.geometric_base_change, QuadraticBaseChangeCertificate
                ):
            raise TypeError("the geometric base change has the wrong type")
        if type(self.geometric_sections) is not tuple or not self.geometric_sections \
                or any(not isinstance(item, GeometricBoundarySection)
                       for item in self.geometric_sections):
            raise TypeError("the scheme needs typed geometric sections")
        if type(self.classification) is not str or not self.classification:
            raise TypeError("the scheme classification must be text")

    def verifies(self) -> bool:
        try:
            if self.fusion_parameter == 1:
                q = D ** 2 - D - 1
                equations = (q, D * U - A, D * V - B)
                roots = ((1 + sp.sqrt(5)) / 2, (1 - sp.sqrt(5)) / 2)
                weights = tuple((sp.expand(A * (root - 1)),
                                 sp.expand(B * (root - 1))) for root in roots)
                bezout = sp.expand(
                    -sp.Rational(4, 5) * q
                    + (sp.Rational(2, 5) * D - sp.Rational(1, 5))
                    * sp.diff(q, D)
                )
                expected = (
                    2, roots, weights, True, True, 2,
                    _fibonacci_base_change(), _geometric_sections(1),
                    (roots[0],), (roots[1],),
                    "two reduced Galois-conjugate algebraic sections; only the positive section carries the checked Work-58 datum",
                )
                etale_check = bezout == 1 and sp.discriminant(q, D) == 5
                conjugation_check = all(
                    sp.expand(left - right) == 0
                    for left, right in zip(
                        (
                            self.geometric_sections[0].dimension.xreplace({
                                sp.sqrt(5): -sp.sqrt(5)
                            }),
                            self.geometric_sections[0].weight_u.xreplace({
                                sp.sqrt(5): -sp.sqrt(5)
                            }),
                            self.geometric_sections[0].weight_v.xreplace({
                                sp.sqrt(5): -sp.sqrt(5)
                            }),
                        ),
                        (
                            self.geometric_sections[1].dimension,
                            self.geometric_sections[1].weight_u,
                            self.geometric_sections[1].weight_v,
                        ),
                    )
                )
            else:
                q = D - 1
                equations = (q, D * U - A, D * V - B)
                roots = (sp.Integer(1),)
                weights = ((A, B),)
                expected = (
                    1, roots, weights, True, True, 1,
                    None, _geometric_sections(0),
                    roots, (),
                    "one reduced rational section for each externally chosen pointed cocycle class",
                )
                etale_check = sp.diff(q, D) == 1
                conjugation_check = True
            return (
                self.equations == tuple(map(sp.expand, equations))
                and self.groebner_basis == _groebner_tuple(equations)
                and (
                    self.relative_rank,
                    self.geometric_dimension_roots,
                    self.weight_solutions,
                    self.reduced,
                    self.finite_etale,
                    self.galois_orbit_size,
                    self.geometric_base_change,
                    self.geometric_sections,
                    self.work58_realized_roots,
                    self.unconstructed_roots,
                    self.classification,
                ) == expected
                and etale_check
                and conjugation_check
                and all(item.verifies() for item in self.geometric_sections)
                and tuple(item.dimension for item in self.geometric_sections)
                == self.geometric_dimension_roots
                and tuple((item.weight_u, item.weight_v)
                          for item in self.geometric_sections)
                == self.weight_solutions
                and all(sp.expand(root * u - A) == 0
                        and sp.expand(root * v - B) == 0
                        for root, (u, v) in zip(roots, weights))
            )
        except Exception:
            return False


@lru_cache(maxsize=1)
def fibonacci_weight_scheme() -> BoundarySchemeCertificate:
    q = D ** 2 - D - 1
    equations = (q, D * U - A, D * V - B)
    roots = ((1 + sp.sqrt(5)) / 2, (1 - sp.sqrt(5)) / 2)
    result = BoundarySchemeCertificate(
        "Fibonacci independent-insertion-weight scheme",
        1,
        equations,
        _groebner_tuple(equations),
        2,
        roots,
        tuple((sp.expand(A * (root - 1)), sp.expand(B * (root - 1)))
              for root in roots),
        True,
        True,
        2,
        _fibonacci_base_change(),
        _geometric_sections(1),
        (roots[0],),
        (roots[1],),
        ("two reduced Galois-conjugate algebraic sections; only the positive "
         "section carries the checked Work-58 datum"),
    )
    if not result.verifies():
        raise AssertionError("the Fibonacci weighted solution scheme failed")
    return result


@lru_cache(maxsize=1)
def pointed_weight_scheme() -> BoundarySchemeCertificate:
    equations = (D - 1, D * U - A, D * V - B)
    result = BoundarySchemeCertificate(
        "pointed independent-insertion-weight scheme",
        0,
        equations,
        _groebner_tuple(equations),
        1,
        (sp.Integer(1),),
        ((A, B),),
        True,
        True,
        1,
        None,
        _geometric_sections(0),
        (sp.Integer(1),),
        (),
        "one reduced rational section for each externally chosen pointed cocycle class",
    )
    if not result.verifies():
        raise AssertionError("the pointed weighted solution scheme failed")
    return result


@dataclass(frozen=True)
class OriginalBoundaryProfile:
    name: str
    variable_collision: bool
    state_kernel: tuple[sp.Expr, ...]
    pairing_kernel: tuple[sp.Expr, ...]
    scalar_specialization: str

    def __post_init__(self) -> None:
        if type(self.variable_collision) is not bool:
            raise TypeError("the collision flag must be Boolean")
        if any(type(value) is not str or not value for value in (
                self.name, self.scalar_specialization)):
            raise TypeError("boundary profile descriptions must be text")


@dataclass(frozen=True)
class WeightedBoundaryRecord:
    """One selected Work-58 datum with its independently weighted lift."""

    object_name: str
    work58_theory_name: str
    fusion_parameter: int
    pointed_cocycle_class: int | None
    coefficient_ring: str
    categorical_dimension: sp.Expr
    insertion_weight_u: sp.Expr
    insertion_weight_v: sp.Expr
    source_section_name: str
    complete_work58_datum: bool

    def __post_init__(self) -> None:
        if any(type(value) is not str or not value for value in (
                self.object_name, self.work58_theory_name,
                self.coefficient_ring, self.source_section_name)):
            raise TypeError("weighted-record names and rings must be text")
        _fusion_parameter(self.fusion_parameter)
        if self.pointed_cocycle_class is not None \
                and type(self.pointed_cocycle_class) is not int:
            raise TypeError("a pointed cocycle is the literal integer 0 or 1")
        object.__setattr__(self, "categorical_dimension", _exact(
            self.categorical_dimension, "weighted-record dimension"
        ))
        object.__setattr__(self, "insertion_weight_u", _exact(
            self.insertion_weight_u, "weighted-record u weight"
        ))
        object.__setattr__(self, "insertion_weight_v", _exact(
            self.insertion_weight_v, "weighted-record v weight"
        ))
        if type(self.complete_work58_datum) is not bool:
            raise TypeError("the Work-58 datum flag must be Boolean")

    def verifies(self) -> bool:
        try:
            alpha, beta = sp.symbols("alpha beta")
            if self.fusion_parameter == 1:
                theory = fibonacci_regular_boundary()
                dimension = (1 + sp.sqrt(5)) / 2
                field = sp.QQ.algebraic_field(sp.sqrt(5))
                expected = (
                    "fibonacci-positive-weighted",
                    theory.name,
                    None,
                    "QQ(sqrt(5))[alpha,beta]",
                    dimension,
                    sp.expand(alpha * (dimension - 1)),
                    sp.expand(beta * (dimension - 1)),
                    "fibonacci-positive-section",
                    True,
                )
            else:
                if self.pointed_cocycle_class not in (0, 1):
                    return False
                theory = pointed_z2_regular_boundary(
                    self.pointed_cocycle_class
                )
                dimension = sp.Integer(1)
                field = sp.QQ
                expected = (
                    f"pointed-epsilon-{self.pointed_cocycle_class}-weighted",
                    theory.name,
                    self.pointed_cocycle_class,
                    "QQ[alpha,beta]",
                    dimension,
                    alpha,
                    beta,
                    "pointed-rational-section",
                    True,
                )
            field.convert(self.categorical_dimension)
            sp.Poly(self.insertion_weight_u, alpha, beta, domain=field)
            sp.Poly(self.insertion_weight_v, alpha, beta, domain=field)
            return bool(
                (
                    self.object_name,
                    self.work58_theory_name,
                    self.pointed_cocycle_class,
                    self.coefficient_ring,
                    self.categorical_dimension,
                    self.insertion_weight_u,
                    self.insertion_weight_v,
                    self.source_section_name,
                    self.complete_work58_datum,
                ) == expected
                and sp.expand(
                    self.categorical_dimension * self.insertion_weight_u
                    - alpha
                ) == 0
                and sp.expand(
                    self.categorical_dimension * self.insertion_weight_v
                    - beta
                ) == 0
            )
        except Exception:
            return False


def _selected_weighted_records() -> tuple[WeightedBoundaryRecord, ...]:
    alpha, beta = sp.symbols("alpha beta")
    dimension = (1 + sp.sqrt(5)) / 2
    return (
        WeightedBoundaryRecord(
            "fibonacci-positive-weighted",
            fibonacci_regular_boundary().name,
            1,
            None,
            "QQ(sqrt(5))[alpha,beta]",
            dimension,
            sp.expand(alpha * (dimension - 1)),
            sp.expand(beta * (dimension - 1)),
            "fibonacci-positive-section",
            True,
        ),
        *tuple(
            WeightedBoundaryRecord(
                f"pointed-epsilon-{epsilon}-weighted",
                pointed_z2_regular_boundary(epsilon).name,
                0,
                epsilon,
                "QQ[alpha,beta]",
                1,
                alpha,
                beta,
                "pointed-rational-section",
                True,
            )
            for epsilon in (0, 1)
        ),
    )


@dataclass(frozen=True)
class BoundaryIdentityFunctorLaws:
    """Identity and composition table of the selected discrete subgroupoid."""

    identity_records: tuple[tuple[str, str], ...]
    composition_records: tuple[tuple[str, str, str], ...]
    arrow_identity_images: tuple[tuple[str, ScalarPoint], ...]

    def verifies_for(
        self,
        functor: ScalarForgetfulFunctor,
        records: tuple[WeightedBoundaryRecord, ...],
    ) -> bool:
        try:
            names = tuple(item.object_name for item in records)
            identities = tuple((name, f"id_{name}") for name in names)
            compositions = tuple(
                (identity, identity, identity)
                for _, identity in identities
            )
            images = functor.image_map
            arrow_images = tuple(
                (identity, images[name]) for name, identity in identities
            )
            return bool(
                tuple(functor.arrows)
                == tuple((identity, name, name)
                         for name, identity in identities)
                and self.identity_records == identities
                and self.composition_records == compositions
                and self.arrow_identity_images == arrow_images
            )
        except Exception:
            return False


@dataclass(frozen=True)
class BoundarySolutionGroupoid:
    records: tuple[WeightedBoundaryRecord, ...]
    scalar_functor: ScalarForgetfulFunctor
    functor_laws: BoundaryIdentityFunctorLaws
    components: tuple[tuple[str, ...], ...]
    morphism_classes: tuple[str, ...]
    morphism_scope: str
    full_ambient_groupoid_constructed: bool
    full_stabilizers_computed: bool
    nerve_homology: IntegralHomologyProfile
    pointed_cocycle_is_external: bool

    def __post_init__(self) -> None:
        if type(self.records) is not tuple or not self.records \
                or any(not isinstance(item, WeightedBoundaryRecord)
                       for item in self.records):
            raise TypeError("the selected subgroupoid needs weighted records")
        if type(self.morphism_classes) is not tuple \
                or any(type(item) is not str or not item
                       for item in self.morphism_classes):
            raise TypeError("morphism classes must be serialized as text")
        if type(self.morphism_scope) is not str or not self.morphism_scope:
            raise TypeError("the subgroupoid needs an exact morphism scope")
        if any(type(flag) is not bool for flag in (
                self.full_ambient_groupoid_constructed,
                self.full_stabilizers_computed,
                self.pointed_cocycle_is_external)):
            raise TypeError("subgroupoid scope flags must be Boolean")

    @property
    def object_names(self) -> tuple[str, ...]:
        return tuple(item.object_name for item in self.records)

    def verifies(self) -> bool:
        try:
            expected_records = _selected_weighted_records()
            expected_names = tuple(item.object_name for item in expected_records)
            alpha, beta = sp.symbols("alpha beta")
            scalar = ScalarPoint(
                "QQ", ("alpha", "beta"),
                alpha * beta + alpha + beta + 1,
            )
            expected_functor = ScalarForgetfulFunctor(
                "selected Work-58 weighted-record identity subgroupoid",
                tuple((name, scalar) for name in expected_names),
                tuple((f"id_{name}", name, name) for name in expected_names),
            )
            expected_laws = BoundaryIdentityFunctorLaws(
                tuple((name, f"id_{name}") for name in expected_names),
                tuple((f"id_{name}", f"id_{name}", f"id_{name}")
                      for name in expected_names),
                tuple((f"id_{name}", scalar) for name in expected_names),
            )
            return (
                self.records == expected_records
                and all(item.verifies() for item in self.records)
                and self.object_names == expected_names
                and self.scalar_functor == expected_functor
                and self.functor_laws == expected_laws
                and self.functor_laws.verifies_for(
                    self.scalar_functor, self.records
                )
                and self.components == tuple((name,) for name in expected_names)
                and self.morphism_classes == ("selected identity morphisms",)
                and self.morphism_scope
                == "identity-only subgroupoid on three selected weighted Work-58 records; ambient morphisms and automorphism groups are not classified"
                and not self.full_ambient_groupoid_constructed
                and not self.full_stabilizers_computed
                and self.nerve_homology
                == IntegralHomologyProfile((3, 0, 0), ((), (), ()))
                and self.pointed_cocycle_is_external
            )
        except Exception:
            return False


@dataclass(frozen=True)
class BoundaryModuliCertificate:
    declared_enlargement: str
    added_module_objects: int
    added_boundary_vectors: int
    fibonacci_scheme: BoundarySchemeCertificate
    pointed_scheme: BoundarySchemeCertificate
    original_profiles: tuple[OriginalBoundaryProfile, ...]
    solution_groupoid: BoundarySolutionGroupoid
    selected_terms: tuple[tuple[int, int, int], ...]
    formal_variables_survive_gluing: bool
    categorical_rigidity_claimed: bool
    spectrum_data_supplied: bool

    def __post_init__(self) -> None:
        if type(self.declared_enlargement) is not str or not self.declared_enlargement:
            raise TypeError("the boundary enlargement must be declared")
        if any(type(value) is not int or value < 0 for value in (
                self.added_module_objects, self.added_boundary_vectors)):
            raise TypeError("added-object/vector counts are nonnegative integers")
        if any(type(flag) is not bool for flag in (
            self.formal_variables_survive_gluing,
            self.categorical_rigidity_claimed,
            self.spectrum_data_supplied,
        )):
            raise TypeError("boundary-moduli flags must be Boolean")

    def verifies(self) -> bool:
        try:
            fib = fibonacci_regular_boundary()
            pointed0 = pointed_z2_regular_boundary(0)
            pointed1 = pointed_z2_regular_boundary(1)
            theories = (fib, pointed0, pointed1)
            specializations = ("a=b=phi", "a=b=1", "a=b=1")
            profiles = tuple(
                OriginalBoundaryProfile(
                    theory.name,
                    obstruction.variable_collision,
                    obstruction.regular_state_kernel_generators,
                    obstruction.dimension_pairing_kernel_generators,
                    specialization,
                )
                for theory, specialization in zip(theories, specializations)
                for obstruction in (regular_simple_ansatz_obstruction(theory),)
            )
            a, b = sp.symbols("a b")
            phi = a * b + a + b + 1
            fib_d = fib.dimension_x
            fib_u = sp.expand(a / fib_d)
            fib_v = sp.expand(b / fib_d)
            pointed_u, pointed_v = a, b
            fib_pair = weighted_face_pairing(
                1, fib_d, self.selected_terms, fib_u, fib_v
            )
            point_pair = weighted_face_pairing(
                0, 1, self.selected_terms, pointed_u, pointed_v
            )
            return (
                self.declared_enlargement
                == "independent central insertion weights u and v for a->uX and b->vX"
                and self.added_module_objects == 0
                and self.added_boundary_vectors == 0
                and self.fibonacci_scheme == fibonacci_weight_scheme()
                and self.pointed_scheme == pointed_weight_scheme()
                and self.original_profiles == profiles
                and all(profile.variable_collision for profile in profiles)
                and self.solution_groupoid.verifies()
                and self.selected_terms
                == ((1, 1, 1), (1, 1, 0), (1, 0, 1), (1, 0, 0))
                and sp.simplify(fib_pair - phi) == 0
                and sp.expand(point_pair - phi) == 0
                and self.formal_variables_survive_gluing
                and not self.categorical_rigidity_claimed
                and not self.spectrum_data_supplied
            )
        except Exception:
            return False


def _boundary_solution_groupoid() -> BoundarySolutionGroupoid:
    records = _selected_weighted_records()
    names = tuple(item.object_name for item in records)
    alpha, beta = sp.symbols("alpha beta")
    scalar = ScalarPoint(
        "QQ", ("alpha", "beta"),
        alpha * beta + alpha + beta + 1,
    )
    functor = ScalarForgetfulFunctor(
        "selected Work-58 weighted-record identity subgroupoid",
        tuple((name, scalar) for name in names),
        tuple((f"id_{name}", name, name) for name in names),
    )
    return BoundarySolutionGroupoid(
        records,
        functor,
        BoundaryIdentityFunctorLaws(
            tuple((name, f"id_{name}") for name in names),
            tuple((f"id_{name}", f"id_{name}", f"id_{name}")
                  for name in names),
            tuple((f"id_{name}", scalar) for name in names),
        ),
        tuple((name,) for name in names),
        ("selected identity morphisms",),
        ("identity-only subgroupoid on three selected weighted Work-58 "
         "records; ambient morphisms and automorphism groups are not classified"),
        False,
        False,
        IntegralHomologyProfile((3, 0, 0), ((), (), ())),
        True,
    )


@lru_cache(maxsize=1)
def build_boundary_moduli_certificate() -> BoundaryModuliCertificate:
    theories = (
        fibonacci_regular_boundary(),
        pointed_z2_regular_boundary(0),
        pointed_z2_regular_boundary(1),
    )
    specializations = ("a=b=phi", "a=b=1", "a=b=1")
    profiles = tuple(
        OriginalBoundaryProfile(
            theory.name,
            obstruction.variable_collision,
            obstruction.regular_state_kernel_generators,
            obstruction.dimension_pairing_kernel_generators,
            specialization,
        )
        for theory, specialization in zip(theories, specializations)
        for obstruction in (regular_simple_ansatz_obstruction(theory),)
    )
    result = BoundaryModuliCertificate(
        "independent central insertion weights u and v for a->uX and b->vX",
        0,
        0,
        fibonacci_weight_scheme(),
        pointed_weight_scheme(),
        profiles,
        _boundary_solution_groupoid(),
        ((1, 1, 1), (1, 1, 0), (1, 0, 1), (1, 0, 0)),
        True,
        False,
        False,
    )
    if not result.verifies():
        raise AssertionError("the boundary-moduli certificate failed")
    return result


@dataclass(frozen=True)
class CrossFiberComparison:
    """Three source functors compared only after explicit common-base maps."""

    common_target_domain: str
    common_target_variables: tuple[str, ...]
    m0_base_map: ScalarRingMap
    boundary_base_map: ScalarRingMap
    realization_base_map: ScalarRingMap
    mapped_m0_functor: ScalarForgetfulFunctor
    mapped_boundary_functor: ScalarForgetfulFunctor
    mapped_realization_functor: ScalarForgetfulFunctor
    m0_boundary_common_scalar: ScalarPoint
    m0_objects_over_common_scalar: tuple[str, ...]
    boundary_objects_over_common_scalar: tuple[str, ...]
    realization_mapped_scalar: ScalarPoint
    realization_image_is_distinct: bool
    source_homology: tuple[tuple[str, IntegralHomologyProfile], ...]
    cross_source_arrows: tuple[tuple[str, str], ...]
    common_scalar_type_exists: bool
    common_scalar_point_for_all_three: bool
    scalar_forgetting_is_equivalence: bool
    comparison_status: str

    def __post_init__(self) -> None:
        if any(type(flag) is not bool for flag in (
            self.realization_image_is_distinct,
            self.common_scalar_type_exists,
            self.common_scalar_point_for_all_three,
            self.scalar_forgetting_is_equivalence,
        )):
            raise TypeError("cross-fibre flags must be Boolean")
        if type(self.comparison_status) is not str or not self.comparison_status:
            raise TypeError("the comparison status must be text")

    def verifies(self) -> bool:
        try:
            m0 = build_m0_fiber_certificate()
            boundary = build_boundary_moduli_certificate().solution_groupoid
            realization = build_realization_fiber_certificate()
            a, b, c, d = sp.symbols("a b c d")
            expected_m0_map = ScalarRingMap(
                "M0 inclusion into QQ[a,b,c,d]",
                "QQ", ("a", "b"),
                "QQ", ("a", "b", "c", "d"),
                (a, b),
            )
            expected_boundary_map = ScalarRingMap(
                "boundary alpha/beta renaming into QQ[a,b,c,d]",
                "QQ", ("alpha", "beta"),
                "QQ", ("a", "b", "c", "d"),
                (a, b),
            )
            expected_realization_map = ScalarRingMap(
                "realization identity on QQ[a,b,c,d]",
                "QQ", ("a", "b", "c", "d"),
                "QQ", ("a", "b", "c", "d"),
                (a, b, c, d),
            )
            mapped_m0 = m0.scalar_functor.base_change(expected_m0_map)
            mapped_boundary = boundary.scalar_functor.base_change(
                expected_boundary_map
            )
            mapped_realization = realization.scalar_functor.base_change(
                expected_realization_map
            )
            expected_common = ScalarPoint(
                "QQ", ("a", "b", "c", "d"), a * b + a + b + 1,
            )
            m0_over = tuple(name for name, point in mapped_m0.object_images
                            if point.same_point(expected_common))
            boundary_over = tuple(
                name for name, point in mapped_boundary.object_images
                if point.same_point(expected_common)
            )
            realization_point = mapped_realization.object_images[0][1]
            expected_homology = (
                ("Work-59 M0 normalized nerve", m0.nerve.homology),
                ("selected Work-58 weighted-record identity subgroupoid",
                 boundary.nerve_homology),
                ("Work-65 realization presentation complex",
                 realization.presentation_homology),
            )
            return (
                self.common_target_domain == "QQ"
                and self.common_target_variables == ("a", "b", "c", "d")
                and self.m0_base_map == expected_m0_map
                and self.boundary_base_map == expected_boundary_map
                and self.realization_base_map == expected_realization_map
                and all(item.verifies() for item in (
                    self.m0_base_map,
                    self.boundary_base_map,
                    self.realization_base_map,
                ))
                and self.mapped_m0_functor == mapped_m0
                and self.mapped_boundary_functor == mapped_boundary
                and self.mapped_realization_functor == mapped_realization
                and self.m0_boundary_common_scalar.same_point(expected_common)
                and self.m0_objects_over_common_scalar == m0_over == ("T0", "T9")
                and self.boundary_objects_over_common_scalar == boundary_over
                and len(boundary_over) == 3
                and self.realization_mapped_scalar.same_point(realization_point)
                and self.realization_image_is_distinct
                and not realization_point.same_point(expected_common)
                and self.source_homology == expected_homology
                and self.cross_source_arrows == ()
                and self.common_scalar_type_exists
                and not self.common_scalar_point_for_all_three
                and not self.scalar_forgetting_is_equivalence
                and self.comparison_status
                == "three explicit structural maps land in QQ[a,b,c,d]; equality there supplies no cross-source functor, move, or equivalence"
            )
        except Exception:
            return False


@lru_cache(maxsize=1)
def build_cross_fiber_comparison() -> CrossFiberComparison:
    m0 = build_m0_fiber_certificate()
    boundary = build_boundary_moduli_certificate().solution_groupoid
    realization = build_realization_fiber_certificate()
    a, b, c, d = sp.symbols("a b c d")
    m0_map = ScalarRingMap(
        "M0 inclusion into QQ[a,b,c,d]",
        "QQ", ("a", "b"),
        "QQ", ("a", "b", "c", "d"),
        (a, b),
    )
    boundary_map = ScalarRingMap(
        "boundary alpha/beta renaming into QQ[a,b,c,d]",
        "QQ", ("alpha", "beta"),
        "QQ", ("a", "b", "c", "d"),
        (a, b),
    )
    realization_map = ScalarRingMap(
        "realization identity on QQ[a,b,c,d]",
        "QQ", ("a", "b", "c", "d"),
        "QQ", ("a", "b", "c", "d"),
        (a, b, c, d),
    )
    mapped_m0 = m0.scalar_functor.base_change(m0_map)
    mapped_boundary = boundary.scalar_functor.base_change(boundary_map)
    mapped_realization = realization.scalar_functor.base_change(realization_map)
    common = ScalarPoint(
        "QQ", ("a", "b", "c", "d"), a * b + a + b + 1,
    )
    result = CrossFiberComparison(
        "QQ",
        ("a", "b", "c", "d"),
        m0_map,
        boundary_map,
        realization_map,
        mapped_m0,
        mapped_boundary,
        mapped_realization,
        common,
        tuple(name for name, point in mapped_m0.object_images
              if point.same_point(common)),
        tuple(name for name, point in mapped_boundary.object_images
              if point.same_point(common)),
        mapped_realization.object_images[0][1],
        True,
        (
            ("Work-59 M0 normalized nerve", m0.nerve.homology),
            ("selected Work-58 weighted-record identity subgroupoid",
             boundary.nerve_homology),
            ("Work-65 realization presentation complex",
             realization.presentation_homology),
        ),
        (),
        True,
        False,
        False,
        ("three explicit structural maps land in QQ[a,b,c,d]; equality there "
         "supplies no cross-source functor, move, or equivalence"),
    )
    if not result.verifies():
        raise AssertionError("the three-way typed fibre comparison failed")
    return result
