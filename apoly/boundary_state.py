"""Exact regular-boundary state spaces and the first ``Phi`` pairing ansatz.

Work 58 fixes the regular ``A = 1`` boundary for two rank-two spherical
theories: Fibonacci and pointed ``Z/2``.  It constructs the kinematic
four-punctured-sphere channel space, its cylinder projector, and the exact
change of pants decomposition.

The same regular boundary supplies a non-tautological monomial dictionary in
the Grothendieck module.  A variable occurrence is the nontrivial simple
object ``X`` and multiplication is fusion, not formal polynomial
multiplication.  The categorical-dimension observable is natural and obeys
gluing, but it evaluates a polynomial only at ``a=b=d_X``.  Hence the ansatz
cannot realize the formal ``QQ[a,b]``-valued invariant ``Phi``.  The regular
state-map kernel and the larger scalar-pairing kernel are recorded separately;
for pointed ``Z/2`` they differ because the state retains parity while the
dimension character sends both simples to one.

The scalar label ``0`` is always the zero vector.  It is deliberately distinct
from the tensor-unit simple object, whose category index is also ``0`` and
whose vector is ``(1,0)``.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Iterable, Sequence

import sympy as sp

from .spherical import (
    exact_simplify,
    fibonacci_spherical_data,
    z2_omega,
)


ZERO = sp.S.Zero
ONE = sp.S.One


@dataclass(frozen=True)
class RegularBoundaryTheory:
    """Convention-fixed rank-two regular boundary data."""

    name: str
    pointed: bool
    cocycle_class: int | None
    labels: tuple[int, int]
    unit: int
    nontrivial: int
    fusion_xx: tuple[int, int]
    dimension_x: sp.Expr
    channels_s: tuple[int, ...]
    channels_t: tuple[int, ...]
    cylinder_s: sp.ImmutableMatrix
    cylinder_t: sp.ImmutableMatrix
    f_move: sp.ImmutableMatrix
    reverse_f_move: sp.ImmutableMatrix
    fusion_matrix_x: sp.ImmutableMatrix
    dimension_observable: sp.ImmutableMatrix


@dataclass(frozen=True)
class BoundaryVectors:
    """One tree-basis vector in the two pants decompositions."""

    s_vector: sp.ImmutableMatrix
    t_vector: sp.ImmutableMatrix


@dataclass(frozen=True)
class BasisChangedBoundary:
    """Cylinder and change-of-triangulation data in two new ambient bases."""

    source_basis: sp.ImmutableMatrix
    target_basis: sp.ImmutableMatrix
    cylinder_s: sp.ImmutableMatrix
    cylinder_t: sp.ImmutableMatrix
    f_move: sp.ImmutableMatrix
    reverse_f_move: sp.ImmutableMatrix


@dataclass(frozen=True)
class PairingObstruction:
    """Exact state-map and scalar-pairing kernels for the selected ansatz."""

    variable_a_state: sp.ImmutableMatrix
    variable_b_state: sp.ImmutableMatrix
    variable_collision: bool
    formal_collision_witness: sp.Expr
    dimension_polynomial: sp.Expr
    dimension_polynomial_value: sp.Expr
    regular_state_kernel_generators: tuple[sp.Expr, ...]
    dimension_pairing_kernel_generators: tuple[sp.Expr, ...]
    formal_specialization_kernel_witnesses: tuple[sp.Expr, ...]


def _reject_inexact_data(value, name: str) -> None:
    """Reject Boolean and floating atoms before SymPy can coerce them."""

    if isinstance(value, (bool, float, complex)):
        raise TypeError(f"{name} must use exact scalar data")
    if isinstance(value, sp.MatrixBase):
        for entry in value:
            _reject_inexact_data(entry, name)
        return
    if isinstance(value, (tuple, list)):
        for entry in value:
            _reject_inexact_data(entry, name)
        return
    try:
        expression = sp.sympify(value)
    except (TypeError, ValueError) as exc:
        raise TypeError(f"{name} must use exact scalar data") from exc
    if expression in (sp.true, sp.false) or expression.has(sp.Float):
        raise TypeError(f"{name} must use exact scalar data")


def _exact_matrix(entries) -> sp.ImmutableMatrix:
    _reject_inexact_data(entries, "matrix")
    try:
        matrix = sp.ImmutableMatrix(entries)
    except (TypeError, ValueError) as exc:
        raise TypeError("matrix data must be rectangular and exact") from exc
    if any(entry.has(sp.Float) for entry in matrix):
        raise TypeError("matrix must use exact scalar data")
    return matrix.applyfunc(exact_simplify)


def exact_matrix_equal(left, right) -> bool:
    """Entrywise exact equality for the small radical matrices used here."""

    try:
        left_matrix = _exact_matrix(left)
        right_matrix = _exact_matrix(right)
    except (TypeError, ValueError) as exc:
        raise TypeError("matrix comparison requires rectangular matrix data") from exc
    if left_matrix.shape != right_matrix.shape:
        return False
    return all(
        exact_simplify(left_matrix[row, column] - right_matrix[row, column]) == 0
        for row in range(left_matrix.rows)
        for column in range(left_matrix.cols)
    )


@lru_cache(maxsize=None)
def _validate_theory(theory: RegularBoundaryTheory) -> None:
    if not isinstance(theory, RegularBoundaryTheory):
        raise TypeError("a regular-boundary theory record is required")
    if theory.labels != (0, 1) or theory.unit != 0 or theory.nontrivial != 1:
        raise ValueError("Work 58 freezes rank-two labels 0=unit and 1=X")
    if type(theory.pointed) is not bool:
        raise TypeError("the pointed flag must be a literal Boolean")
    if (not isinstance(theory.fusion_xx, tuple) or len(theory.fusion_xx) != 2
            or any(type(value) is not int for value in theory.fusion_xx)):
        raise TypeError("the fusion rule X tensor X has two exact coefficients")
    if theory.fusion_xx not in ((1, 0), (1, 1)):
        raise ValueError("Work 58 freezes pointed Z/2 or Fibonacci fusion")
    if theory.pointed != (theory.fusion_xx == (1, 0)):
        raise ValueError("the pointed flag disagrees with the fusion rule")
    if theory.pointed:
        if type(theory.cocycle_class) is not int:
            raise TypeError("a pointed theory has exact cocycle class 0 or 1")
        if theory.cocycle_class not in (0, 1):
            raise ValueError("a pointed cocycle class is 0 or 1")
    elif theory.cocycle_class is not None:
        raise ValueError("the selected Fibonacci record has no pointed cocycle")
    _reject_inexact_data(theory.dimension_x, "categorical dimension")
    dimension = exact_simplify(theory.dimension_x)
    if exact_simplify(
            dimension**2 - theory.fusion_xx[0]
            - theory.fusion_xx[1] * dimension) != 0:
        raise ValueError("categorical dimension is not a fusion character")
    expected_channels = ((0,) if theory.pointed else (0, 1))
    if theory.channels_s != expected_channels or theory.channels_t != expected_channels:
        raise ValueError("four-puncture channels disagree with the fusion rule")
    matrix_fields = (
        theory.cylinder_s, theory.cylinder_t, theory.f_move,
        theory.reverse_f_move, theory.fusion_matrix_x,
        theory.dimension_observable,
    )
    if any(not isinstance(value, sp.MatrixBase) for value in matrix_fields):
        raise TypeError("boundary theory matrices must be exact SymPy matrices")
    if theory.cylinder_s.shape != (2, 2) or theory.cylinder_t.shape != (2, 2):
        raise ValueError("four-puncture cylinders act on two ambient channels")
    if theory.f_move.shape != (2, 2) or theory.reverse_f_move.shape != (2, 2):
        raise ValueError("four-puncture changes act on two ambient channels")
    if theory.fusion_matrix_x.shape != (2, 2):
        raise ValueError("regular fusion module has rank two")
    if theory.dimension_observable.shape != (1, 2):
        raise ValueError("dimension observable is one row")
    for value in matrix_fields:
        _exact_matrix(value)
    expected_projector = (sp.ImmutableMatrix([[1, 0], [0, 0]])
                          if theory.pointed else sp.ImmutableMatrix.eye(2))
    expected_fusion = sp.ImmutableMatrix([
        [0, theory.fusion_xx[0]], [1, theory.fusion_xx[1]],
    ])
    if not exact_matrix_equal(theory.cylinder_s, expected_projector) \
            or not exact_matrix_equal(theory.cylinder_t, expected_projector):
        raise ValueError("cylinder projectors disagree with admissible channels")
    if not exact_matrix_equal(theory.fusion_matrix_x, expected_fusion):
        raise ValueError("regular fusion matrix disagrees with X tensor X")
    if not exact_matrix_equal(
            theory.dimension_observable, [[ONE, dimension]]):
        raise ValueError("dimension observable disagrees with categorical dimensions")
    if (not exact_matrix_equal(
            theory.cylinder_t * theory.f_move,
            theory.f_move * theory.cylinder_s)
            or not exact_matrix_equal(
                theory.cylinder_s * theory.reverse_f_move,
                theory.reverse_f_move * theory.cylinder_t)
            or not exact_matrix_equal(
                theory.reverse_f_move * theory.f_move, theory.cylinder_s)
            or not exact_matrix_equal(
                theory.f_move * theory.reverse_f_move, theory.cylinder_t)):
        raise ValueError("F moves are not inverse intertwiners on the image")


def fibonacci_regular_boundary() -> RegularBoundaryTheory:
    """The regular boundary of the positive spherical Fibonacci theory."""

    spherical = fibonacci_spherical_data()
    f_matrix = _exact_matrix([
        [spherical.raw_f_args(1, 1, 1, 1, row, column)
         for column in (0, 1)]
        for row in (0, 1)
    ])
    identity = sp.ImmutableMatrix.eye(2)
    theory = RegularBoundaryTheory(
        name="Fibonacci regular A=1 boundary",
        pointed=False,
        cocycle_class=None,
        labels=(0, 1),
        unit=0,
        nontrivial=1,
        fusion_xx=(1, 1),
        dimension_x=exact_simplify(spherical.dimension(1)),
        channels_s=(0, 1),
        channels_t=(0, 1),
        cylinder_s=identity,
        cylinder_t=identity,
        f_move=f_matrix,
        reverse_f_move=f_matrix,
        fusion_matrix_x=sp.ImmutableMatrix([[0, 1], [1, 1]]),
        dimension_observable=_exact_matrix([[1, spherical.dimension(1)]]),
    )
    _validate_theory(theory)
    return theory


def pointed_z2_regular_boundary(epsilon: int = 0) -> RegularBoundaryTheory:
    """The regular boundary of one of the two pointed ``Z/2`` cocycles."""

    if type(epsilon) is not int:
        raise TypeError("the pointed cocycle class is the exact integer 0 or 1")
    if epsilon not in (0, 1):
        raise ValueError("the pointed cocycle class is 0 or 1")
    phase = sp.Integer(z2_omega(epsilon, 1, 1, 1))
    projector = sp.ImmutableMatrix([[1, 0], [0, 0]])
    move = sp.ImmutableMatrix([[phase, 0], [0, 0]])
    theory = RegularBoundaryTheory(
        name=f"pointed Z/2 regular boundary epsilon={epsilon}",
        pointed=True,
        cocycle_class=epsilon,
        labels=(0, 1),
        unit=0,
        nontrivial=1,
        fusion_xx=(1, 0),
        dimension_x=ONE,
        channels_s=(0,),
        channels_t=(0,),
        cylinder_s=projector,
        cylinder_t=projector,
        f_move=move,
        reverse_f_move=move,
        fusion_matrix_x=sp.ImmutableMatrix([[0, 1], [1, 0]]),
        dimension_observable=sp.ImmutableMatrix([[1, 1]]),
    )
    _validate_theory(theory)
    return theory


def unmarked_sphere_cylinder(theory: RegularBoundaryTheory) -> sp.ImmutableMatrix:
    """The one-dimensional physical cylinder on the unmarked sphere."""

    _validate_theory(theory)
    # For the regular A=1 boundary, the unmarked sphere is End(1), which is
    # one-dimensional in each selected fusion category.
    return sp.ImmutableMatrix([[1]])


def enumerate_four_puncture_states(
    theory: RegularBoundaryTheory,
) -> dict[str, tuple[int, ...]]:
    """Admissible intermediate simples in the two pants decompositions."""

    _validate_theory(theory)
    return {"s": theory.channels_s, "t": theory.channels_t}


def projector_certificate(theory: RegularBoundaryTheory) -> dict[str, object]:
    """Exact idempotence, image bases, ranks, and intertwining checks."""

    _validate_theory(theory)
    source = theory.cylinder_s
    target = theory.cylinder_t
    move = theory.f_move
    reverse = theory.reverse_f_move
    source_image = tuple(tuple(column) for column in source.columnspace())
    target_image = tuple(tuple(column) for column in target.columnspace())
    return {
        "source_idempotent": exact_matrix_equal(source * source, source),
        "target_idempotent": exact_matrix_equal(target * target, target),
        "source_rank": int(source.rank()),
        "target_rank": int(target.rank()),
        "source_image": source_image,
        "target_image": target_image,
        "intertwines": exact_matrix_equal(target * move, move * source),
        "reverse_intertwines": exact_matrix_equal(
            source * reverse, reverse * target
        ),
        "source_inverse_on_image": exact_matrix_equal(reverse * move, source),
        "target_inverse_on_image": exact_matrix_equal(move * reverse, target),
    }


def boundary_tree_vectors(theory: RegularBoundaryTheory) -> BoundaryVectors:
    """Unit-channel tree vector and its exact triangulation change."""

    _validate_theory(theory)
    source = sp.ImmutableMatrix([[1], [0]])
    source = _exact_matrix(theory.cylinder_s * source)
    target = _exact_matrix(theory.f_move * source)
    if not exact_matrix_equal(theory.cylinder_t * target, target):
        raise ArithmeticError("changed tree vector left the physical image")
    return BoundaryVectors(source, target)


def _invertible_exact_matrix(value, name: str) -> sp.ImmutableMatrix:
    try:
        result = _exact_matrix(value)
    except (TypeError, ValueError) as exc:
        raise TypeError(f"{name} must be a rectangular exact matrix") from exc
    if result.shape != (2, 2):
        raise ValueError(f"{name} must be 2x2")
    if exact_simplify(result.det()) == 0:
        raise ValueError(f"{name} must be invertible")
    return result


def change_boundary_bases(
    theory: RegularBoundaryTheory, source_basis, target_basis,
) -> BasisChangedBoundary:
    """Transport projectors and the move under two ambient basis changes."""

    _validate_theory(theory)
    source_change = _invertible_exact_matrix(source_basis, "source basis")
    target_change = _invertible_exact_matrix(target_basis, "target basis")
    source_inverse = _exact_matrix(source_change.inv())
    target_inverse = _exact_matrix(target_change.inv())
    return BasisChangedBoundary(
        source_basis=source_change,
        target_basis=target_change,
        cylinder_s=_exact_matrix(
            source_change * theory.cylinder_s * source_inverse
        ),
        cylinder_t=_exact_matrix(
            target_change * theory.cylinder_t * target_inverse
        ),
        f_move=_exact_matrix(
            target_change * theory.f_move * source_inverse
        ),
        reverse_f_move=_exact_matrix(
            source_change * theory.reverse_f_move * target_inverse
        ),
    )


def changed_basis_certificate(changed: BasisChangedBoundary) -> dict[str, object]:
    """Projector/intertwiner certificate after an arbitrary exact basis change."""

    if not isinstance(changed, BasisChangedBoundary):
        raise TypeError("a basis-changed boundary record is required")
    source = changed.cylinder_s
    target = changed.cylinder_t
    move = changed.f_move
    reverse = changed.reverse_f_move
    return {
        "source_idempotent": exact_matrix_equal(source * source, source),
        "target_idempotent": exact_matrix_equal(target * target, target),
        "source_rank": int(source.rank()),
        "target_rank": int(target.rank()),
        "intertwines": exact_matrix_equal(target * move, move * source),
        "reverse_intertwines": exact_matrix_equal(
            source * reverse, reverse * target
        ),
        "source_inverse_on_image": exact_matrix_equal(reverse * move, source),
        "target_inverse_on_image": exact_matrix_equal(move * reverse, target),
    }


def _exponents(exponents: Sequence[int]) -> tuple[int, int]:
    if isinstance(exponents, (str, bytes)) or len(exponents) != 2:
        raise ValueError("a monomial has exponent pair (i,j)")
    if any(type(exponent) is not int for exponent in exponents):
        raise TypeError("monomial exponents must be exact integers")
    if any(exponent < 0 for exponent in exponents):
        raise ValueError("the declared family uses polynomial, not Laurent, monomials")
    return tuple(exponents)


def _integer_coefficient(coefficient: int) -> sp.Integer:
    if type(coefficient) is not int:
        raise TypeError("face coefficients/orientations must be exact integers")
    return sp.Integer(coefficient)


def tensor_unit_state(theory: RegularBoundaryTheory) -> sp.ImmutableMatrix:
    """The tensor-unit simple ``0`` as a nonzero regular-module vector."""

    _validate_theory(theory)
    return sp.ImmutableMatrix([[1], [0]])


def scalar_zero_state(theory: RegularBoundaryTheory) -> sp.ImmutableMatrix:
    """The scalar label zero as the zero state, not simple object ``0``."""

    _validate_theory(theory)
    return sp.ImmutableMatrix.zeros(2, 1)


def monomial_boundary_state(
    theory: RegularBoundaryTheory,
    exponents: Sequence[int],
    coefficient: int = 1,
) -> sp.ImmutableMatrix:
    """Regular-module state of ``coefficient * a^i b^j``.

    Both formal variables are assigned to the declared nontrivial simple
    object.  Consequently the state depends on total degree; this is the
    load-bearing, non-tautological ansatz tested by Work 58.
    """

    _validate_theory(theory)
    first, second = _exponents(exponents)
    scalar = _integer_coefficient(coefficient)
    if scalar == 0:
        return scalar_zero_state(theory)
    state = theory.fusion_matrix_x ** (first + second) * tensor_unit_state(theory)
    return _exact_matrix(scalar * state)


def glue_regular_states(
    theory: RegularBoundaryTheory, left, right,
) -> sp.ImmutableMatrix:
    """Fusion-ring product of two regular-module column vectors."""

    _validate_theory(theory)
    try:
        left_vector = _exact_matrix(left)
        right_vector = _exact_matrix(right)
    except (TypeError, ValueError) as exc:
        raise TypeError("gluing requires two exact rank-two column vectors") from exc
    if left_vector.shape != (2, 1) or right_vector.shape != (2, 1):
        raise ValueError("gluing requires two rank-two column vectors")
    left_unit, left_x = left_vector
    right_unit, right_x = right_vector
    n_unit, n_x = theory.fusion_xx
    return _exact_matrix([
        [left_unit * right_unit + n_unit * left_x * right_x],
        [left_unit * right_x + left_x * right_unit + n_x * left_x * right_x],
    ])


def pair_dimension(theory: RegularBoundaryTheory, state) -> sp.Expr:
    """Pair a regular-module state with the categorical-dimension row."""

    _validate_theory(theory)
    try:
        vector = _exact_matrix(state)
    except (TypeError, ValueError) as exc:
        raise TypeError("the dimension pairing requires an exact column") from exc
    if vector.shape != (2, 1):
        raise ValueError("the dimension pairing requires a rank-two column")
    return exact_simplify((theory.dimension_observable * vector)[0, 0])


def monomial_gluing_certificate(
    theory: RegularBoundaryTheory,
    left_exponents: Sequence[int],
    right_exponents: Sequence[int],
) -> dict[str, object]:
    """Exact state and observable gluing identities for two monomials."""

    left_pair = _exponents(left_exponents)
    right_pair = _exponents(right_exponents)
    combined = (left_pair[0] + right_pair[0],
                left_pair[1] + right_pair[1])
    left = monomial_boundary_state(theory, left_pair)
    right = monomial_boundary_state(theory, right_pair)
    glued = glue_regular_states(theory, left, right)
    expected = monomial_boundary_state(theory, combined)
    return {
        "combined_exponents": combined,
        "state_identity": exact_matrix_equal(glued, expected),
        "pairing_identity": exact_simplify(
            pair_dimension(theory, glued)
            - pair_dimension(theory, left) * pair_dimension(theory, right)
        ) == 0,
    }


def signed_face_state(
    theory: RegularBoundaryTheory,
    terms: Iterable[tuple[int, int, int]],
) -> sp.ImmutableMatrix:
    """State of a finite signed face sum ``sum c*a^i*b^j``."""

    _validate_theory(theory)
    total = sp.ImmutableMatrix.zeros(2, 1)
    saw_term = False
    for term in terms:
        saw_term = True
        if isinstance(term, (str, bytes)) or len(term) != 3:
            raise ValueError("a signed face term is (coefficient,i,j)")
        coefficient, first, second = term
        total += monomial_boundary_state(
            theory, (first, second), coefficient=coefficient
        )
    if not saw_term:
        return scalar_zero_state(theory)
    return _exact_matrix(total)


def formal_face_polynomial(
    terms: Iterable[tuple[int, int, int]],
    a: sp.Symbol | None = None,
    b: sp.Symbol | None = None,
) -> sp.Expr:
    """The formal ``ZZ[a,b]`` polynomial represented by signed face terms."""

    a_symbol = sp.Symbol("a") if a is None else a
    b_symbol = sp.Symbol("b") if b is None else b
    if not isinstance(a_symbol, sp.Symbol) or not isinstance(b_symbol, sp.Symbol):
        raise TypeError("formal polynomial variables must be SymPy symbols")
    if (not a_symbol.is_commutative or not b_symbol.is_commutative
            or a_symbol == b_symbol):
        raise ValueError("formal polynomial variables must be distinct and commutative")
    total = ZERO
    for term in terms:
        if isinstance(term, (str, bytes)) or len(term) != 3:
            raise ValueError("a signed face term is (coefficient,i,j)")
        coefficient, first, second = term
        coefficient_exact = _integer_coefficient(coefficient)
        first_exact, second_exact = _exponents((first, second))
        total += coefficient_exact * a_symbol**first_exact * b_symbol**second_exact
    return sp.expand(total)


def face_pairing_certificate(
    theory: RegularBoundaryTheory,
    terms: Sequence[tuple[int, int, int]],
) -> dict[str, object]:
    """Pairing equals the categorical-dimension specialization for all terms."""

    _validate_theory(theory)
    frozen_terms = tuple(terms)
    a, b = sp.symbols("a b")
    formal = formal_face_polynomial(frozen_terms, a, b)
    state = signed_face_state(theory, frozen_terms)
    pairing = pair_dimension(theory, state)
    specialization = exact_simplify(
        formal.subs({a: theory.dimension_x, b: theory.dimension_x})
    )
    return {
        "formal_polynomial": formal,
        "state": state,
        "pairing": pairing,
        "specialization": specialization,
        "specialization_identity": exact_simplify(pairing - specialization) == 0,
    }


def multiply_signed_face_terms(
    left_terms: Sequence[tuple[int, int, int]],
    right_terms: Sequence[tuple[int, int, int]],
) -> tuple[tuple[int, int, int], ...]:
    """Exact convolution product of two finite signed monomial families."""

    accumulated: dict[tuple[int, int], int] = {}
    left_frozen = tuple(left_terms)
    right_frozen = tuple(right_terms)
    # Validate both factors before multiplication.  Otherwise malformed data
    # in one factor could be hidden by an empty opposite factor.
    left_parsed = []
    right_parsed = []
    for left in left_frozen:
        if isinstance(left, (str, bytes)) or len(left) != 3:
            raise ValueError("a signed face term is (coefficient,i,j)")
        left_parsed.append((
            int(_integer_coefficient(left[0])),
            _exponents((left[1], left[2])),
        ))
    for right in right_frozen:
        if isinstance(right, (str, bytes)) or len(right) != 3:
            raise ValueError("a signed face term is (coefficient,i,j)")
        right_parsed.append((
            int(_integer_coefficient(right[0])),
            _exponents((right[1], right[2])),
        ))
    for left_coefficient, left_exponents in left_parsed:
        for right_coefficient, right_exponents in right_parsed:
            exponent = (
                left_exponents[0] + right_exponents[0],
                left_exponents[1] + right_exponents[1],
            )
            accumulated[exponent] = (
                accumulated.get(exponent, 0)
                + left_coefficient * right_coefficient
            )
    return tuple(
        (coefficient, exponent[0], exponent[1])
        for exponent, coefficient in sorted(accumulated.items())
        if coefficient
    )


def face_gluing_certificate(
    theory: RegularBoundaryTheory,
    left_terms: Sequence[tuple[int, int, int]],
    right_terms: Sequence[tuple[int, int, int]],
) -> dict[str, object]:
    """State and dimension-pairing gluing for arbitrary finite face sums."""

    _validate_theory(theory)
    left = tuple(left_terms)
    right = tuple(right_terms)
    product_terms = multiply_signed_face_terms(left, right)
    left_state = signed_face_state(theory, left)
    right_state = signed_face_state(theory, right)
    glued_state = glue_regular_states(theory, left_state, right_state)
    product_state = signed_face_state(theory, product_terms)
    return {
        "product_terms": product_terms,
        "state_identity": exact_matrix_equal(glued_state, product_state),
        "pairing_identity": exact_simplify(
            pair_dimension(theory, glued_state)
            - pair_dimension(theory, left_state)
            * pair_dimension(theory, right_state)
        ) == 0,
    }


def observable_basis_naturality(
    theory: RegularBoundaryTheory, state, basis_change,
) -> dict[str, object]:
    """Contragradient observable transport preserves the scalar pairing."""

    _validate_theory(theory)
    change = _invertible_exact_matrix(basis_change, "regular-module basis")
    try:
        vector = _exact_matrix(state)
    except (TypeError, ValueError) as exc:
        raise TypeError("naturality requires an exact state column") from exc
    if vector.shape != (2, 1):
        raise ValueError("naturality requires a rank-two state column")
    changed_state = _exact_matrix(change * vector)
    changed_observable = _exact_matrix(
        theory.dimension_observable * change.inv()
    )
    old_pairing = pair_dimension(theory, vector)
    new_pairing = exact_simplify((changed_observable * changed_state)[0, 0])
    return {
        "changed_state": changed_state,
        "changed_observable": changed_observable,
        "old_pairing": old_pairing,
        "new_pairing": new_pairing,
        "natural": exact_simplify(old_pairing - new_pairing) == 0,
    }


def regular_simple_ansatz_obstruction(
    theory: RegularBoundaryTheory,
) -> PairingObstruction:
    """Exact obstruction to recovering formal ``QQ[a,b]`` from this ansatz."""

    _validate_theory(theory)
    a, b, t = sp.symbols("a b t")
    a_state = monomial_boundary_state(theory, (1, 0))
    b_state = monomial_boundary_state(theory, (0, 1))
    if theory.pointed:
        dimension_polynomial = t - 1
        kernel_witnesses = (a - b, a - 1, b - 1)
        state_kernel = (a - b, b**2 - 1)
        pairing_kernel = (a - 1, b - 1)
    else:
        dimension_polynomial = t**2 - t - 1
        kernel_witnesses = (a - b, a**2 - a - 1, b**2 - b - 1)
        state_kernel = (a - b, b**2 - b - 1)
        pairing_kernel = state_kernel
    dimension_value = exact_simplify(
        dimension_polynomial.subs(t, theory.dimension_x)
    )
    return PairingObstruction(
        variable_a_state=a_state,
        variable_b_state=b_state,
        variable_collision=exact_matrix_equal(a_state, b_state),
        formal_collision_witness=a - b,
        dimension_polynomial=dimension_polynomial,
        dimension_polynomial_value=dimension_value,
        regular_state_kernel_generators=tuple(map(sp.expand, state_kernel)),
        dimension_pairing_kernel_generators=tuple(map(sp.expand, pairing_kernel)),
        formal_specialization_kernel_witnesses=kernel_witnesses,
    )


__all__ = [
    "RegularBoundaryTheory", "BoundaryVectors", "BasisChangedBoundary",
    "PairingObstruction", "exact_matrix_equal", "fibonacci_regular_boundary",
    "pointed_z2_regular_boundary", "unmarked_sphere_cylinder",
    "enumerate_four_puncture_states", "projector_certificate",
    "boundary_tree_vectors", "change_boundary_bases",
    "changed_basis_certificate", "tensor_unit_state", "scalar_zero_state",
    "monomial_boundary_state", "glue_regular_states", "pair_dimension",
    "monomial_gluing_certificate", "signed_face_state",
    "formal_face_polynomial", "face_pairing_certificate",
    "multiply_signed_face_terms", "face_gluing_certificate",
    "observable_basis_naturality", "regular_simple_ansatz_obstruction",
]
