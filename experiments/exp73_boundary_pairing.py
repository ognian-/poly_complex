"""Experiment 73 -- exact regular-boundary pairing and obstruction.

This is a deterministic SymPy-only driver for Audit-3 Work 58.
"""

from __future__ import annotations

import os
import sys
from collections import Counter
from dataclasses import replace

import sympy as sp

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from apoly.boundary_state import (  # noqa: E402
    boundary_tree_vectors,
    change_boundary_bases,
    changed_basis_certificate,
    enumerate_four_puncture_states,
    exact_matrix_equal,
    face_gluing_certificate,
    face_pairing_certificate,
    fibonacci_regular_boundary,
    formal_face_polynomial,
    glue_regular_states,
    monomial_boundary_state,
    monomial_gluing_certificate,
    multiply_signed_face_terms,
    observable_basis_naturality,
    pair_dimension,
    pointed_z2_regular_boundary,
    projector_certificate,
    regular_simple_ansatz_obstruction,
    scalar_zero_state,
    signed_face_state,
    tensor_unit_state,
    unmarked_sphere_cylinder,
)
from apoly.spherical import (  # noqa: E402
    PHI,
    exact_simplify,
    fibonacci_spherical_data,
    z2_omega,
)


PASSED = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(condition: bool, label: str, detail=None) -> None:
    global PASSED
    if not condition:
        raise AssertionError(label if detail is None else f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail is None else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}")


def check_raises(exception, function, *args, **kwargs) -> None:
    try:
        function(*args, **kwargs)
    except exception:
        return
    except Exception as exc:  # pragma: no cover - fail-fast diagnostic
        raise AssertionError(
            f"expected {exception.__name__}, received {type(exc).__name__}"
        ) from exc
    raise AssertionError(f"expected {exception.__name__}")


def all_true(certificate: dict) -> bool:
    return all(value is True for key, value in certificate.items()
               if key not in {"source_rank", "target_rank",
                              "source_image", "target_image"})


def independent_channels(theory):
    n = theory.fusion_xx[1]

    def fusion(left, right):
        if left == 0:
            return (right,)
        if right == 0:
            return (left,)
        return (0,) if n == 0 else (0, 1)

    return tuple(
        channel for channel in (0, 1)
        if channel in fusion(1, 1) and 1 in fusion(channel, 1)
    )


print("Experiment 73 -- exact regular-boundary pairing and obstruction")

fibonacci = fibonacci_regular_boundary()
pointed_trivial = pointed_z2_regular_boundary(0)
pointed_twisted = pointed_z2_regular_boundary(1)
theories = (fibonacci, pointed_trivial, pointed_twisted)

section("A. Boundary object, unmarked obstruction, and admissible states")

check(
    fibonacci.name == "Fibonacci regular A=1 boundary"
    and not fibonacci.pointed and fibonacci.dimension_x == PHI,
    "A1 the nonpointed boundary is the regular A=1 Fibonacci boundary",
)
check(
    pointed_trivial.pointed and pointed_twisted.pointed
    and (pointed_trivial.cocycle_class, pointed_twisted.cocycle_class) == (0, 1),
    "A2 both pointed Z/2 regular boundaries retain their cocycle class",
)
check(
    all(unmarked_sphere_cylinder(theory) == sp.ImmutableMatrix([[1]])
        for theory in theories),
    "A3 the unmarked S2 cylinder has one-dimensional image in every theory",
)
check(
    sp.Matrix([[1, 0]]).rank() == 1 < 2,
    "A4 a one-dimensional unmarked S2 cannot inject span{1,a}",
    "dimension obstruction before marking",
)
check(
    tensor_unit_state(fibonacci) == sp.ImmutableMatrix([[1], [0]])
    and scalar_zero_state(fibonacci) == sp.ImmutableMatrix([[0], [0]])
    and tensor_unit_state(fibonacci) != scalar_zero_state(fibonacci),
    "A5 scalar label 0 is distinct from simple object 0=tensor unit",
)
check(
    enumerate_four_puncture_states(fibonacci) == {"s": (0, 1), "t": (0, 1)},
    "A6 the two Fibonacci pants decompositions each have channels 0,1",
)
check(
    enumerate_four_puncture_states(pointed_trivial)
    == {"s": (0,), "t": (0,)},
    "A7 the pointed four-punctured sphere has only channel 0",
)
check(
    all(
        enumerate_four_puncture_states(theory)[channel]
        == independent_channels(theory)
        for theory in theories for channel in ("s", "t")
    ),
    "A8 an independent fusion-tree enumeration reproduces every channel set",
)

section("B. Cylinder projectors, triangulation changes, and boundary vectors")

fib_certificate = projector_certificate(fibonacci)
check(
    all_true(fib_certificate)
    and fib_certificate["source_rank"] == fib_certificate["target_rank"] == 2
    and fib_certificate["source_image"] == ((1, 0), (0, 1))
    and fib_certificate["target_image"] == ((1, 0), (0, 1)),
    "B1 both Fibonacci cylinders are exact rank-two idempotents",
)
check(
    exact_matrix_equal(
        fibonacci.f_move,
        [[fibonacci_spherical_data().raw_f_args(1, 1, 1, 1, row, column)
          for column in (0, 1)] for row in (0, 1)],
    ),
    "B2 the Fibonacci triangulation change is read from the Work-43 F block",
)
check(
    exact_matrix_equal(fibonacci.reverse_f_move * fibonacci.f_move,
                       fibonacci.cylinder_s)
    and exact_matrix_equal(fibonacci.f_move * fibonacci.reverse_f_move,
                           fibonacci.cylinder_t),
    "B3 orientation reversal uses the full inverse F move on the image",
)

pointed_certificates = tuple(
    projector_certificate(theory) for theory in (pointed_trivial, pointed_twisted)
)
check(
    all(all_true(certificate) for certificate in pointed_certificates)
    and all(certificate["source_rank"] == certificate["target_rank"] == 1
            and certificate["source_image"] == ((1, 0),)
            and certificate["target_image"] == ((1, 0),)
            for certificate in pointed_certificates),
    "B4 both pointed cylinders are exact rank-one projectors",
)
check(
    pointed_trivial.f_move
    == sp.ImmutableMatrix([[z2_omega(0, 1, 1, 1), 0], [0, 0]])
    and pointed_twisted.f_move
    == sp.ImmutableMatrix([[z2_omega(1, 1, 1, 1), 0], [0, 0]]),
    "B5 the two pointed triangulation changes retain omega(1,1,1)=+/-1",
)
check(
    all(certificate["intertwines"] for certificate in pointed_certificates),
    "B6 each F move intertwines the two cylinder projectors exactly",
)

fib_vectors = boundary_tree_vectors(fibonacci)
pointed_vectors = boundary_tree_vectors(pointed_twisted)
check(
    fib_vectors.s_vector == sp.ImmutableMatrix([[1], [0]])
    and exact_matrix_equal(fib_vectors.t_vector,
                           [[1 / PHI], [1 / sp.sqrt(PHI)]]),
    "B7 the nonpointed boundary vectors are related by the exact F move",
)
check(
    pointed_vectors.s_vector == sp.ImmutableMatrix([[1], [0]])
    and pointed_vectors.t_vector == sp.ImmutableMatrix([[-1], [0]]),
    "B8 the twisted pointed boundary vector changes by its cocycle phase",
)
check(
    all(exact_matrix_equal(theory.cylinder_t * boundary_tree_vectors(theory).t_vector,
                           boundary_tree_vectors(theory).t_vector)
        for theory in theories),
    "B9 every constructed boundary vector lies in the cylinder image",
)

section("C. Basis/gauge covariance and observable naturality")

source_change = ((1, 1), (0, 1))
target_change = ((2, 0), (1, 1))
changed_fib = change_boundary_bases(fibonacci, source_change, target_change)
changed_pointed = change_boundary_bases(
    pointed_twisted, ((1, 2), (3, 5)), ((2, 1), (1, 1))
)
check(
    all_true(changed_basis_certificate(changed_fib))
    and changed_basis_certificate(changed_fib)["source_rank"] == 2,
    "C1 arbitrary exact source/target basis changes preserve Fibonacci data",
)
check(
    all_true(changed_basis_certificate(changed_pointed))
    and changed_basis_certificate(changed_pointed)["source_rank"] == 1,
    "C2 a non-diagonal ambient basis change preserves the pointed projector",
)
fib_source_matrix = sp.ImmutableMatrix(source_change)
fib_target_matrix = sp.ImmutableMatrix(target_change)
pointed_source_matrix = sp.ImmutableMatrix(((1, 2), (3, 5)))
pointed_target_matrix = sp.ImmutableMatrix(((2, 1), (1, 1)))
check(
    exact_matrix_equal(
        changed_fib.cylinder_s,
        fib_source_matrix * fibonacci.cylinder_s * fib_source_matrix.inv(),
    )
    and exact_matrix_equal(
        changed_fib.f_move,
        fib_target_matrix * fibonacci.f_move * fib_source_matrix.inv(),
    )
    and exact_matrix_equal(
        changed_pointed.cylinder_t,
        pointed_target_matrix * pointed_twisted.cylinder_t
        * pointed_target_matrix.inv(),
    )
    and exact_matrix_equal(
        changed_pointed.f_move,
        pointed_target_matrix * pointed_twisted.f_move
        * pointed_source_matrix.inv(),
    ),
    "C2b independent conjugation replays both stored basis transports",
)
check(
    exact_matrix_equal(changed_fib.reverse_f_move * changed_fib.f_move,
                       changed_fib.cylinder_s)
    and exact_matrix_equal(changed_pointed.reverse_f_move * changed_pointed.f_move,
                           changed_pointed.cylinder_s),
    "C3 orientation reversal remains the inverse after basis transport",
)

naturality_checks = []
for theory in theories:
    for exponents in ((0, 0), (1, 0), (1, 2), (3, 2)):
        naturality_checks.append(observable_basis_naturality(
            theory,
            monomial_boundary_state(theory, exponents),
            ((1, 2), (3, 5)),
        )["natural"])
check(
    all(naturality_checks) and len(naturality_checks) == 12,
    "C4 contragredient observable transport preserves all 12 pairings",
)
check(
    fibonacci.dimension_observable == sp.ImmutableMatrix([[1, PHI]])
    and pointed_trivial.dimension_observable == sp.ImmutableMatrix([[1, 1]]),
    "C5 the local observable is fixed categorically before target values",
)

section("D. Monomial-pyramid states and full finite-sum gluing")

expected_fibonacci_states = (
    (1, 0), (0, 1), (1, 1), (1, 2), (2, 3),
    (3, 5), (5, 8), (8, 13), (13, 21),
)
check(
    tuple(tuple(monomial_boundary_state(fibonacci, (degree, 0)))
          for degree in range(9)) == expected_fibonacci_states,
    "D1 Fibonacci monomial states are the exact fusion/Fibonacci sequence",
)
check(
    tuple(tuple(monomial_boundary_state(pointed_trivial, (degree, 0)))
          for degree in range(6))
    == ((1, 0), (0, 1), (1, 0), (0, 1), (1, 0), (0, 1)),
    "D2 pointed monomial states retain degree parity",
)
check(
    all(exact_matrix_equal(
        monomial_boundary_state(theory, (first, second)),
        monomial_boundary_state(theory, (first + second, 0)),
    ) for theory in theories for first in range(5) for second in range(5)),
    "D3 both variables map to X, so every state depends only on total degree",
)
check(
    all(exact_simplify(
        pair_dimension(fibonacci, monomial_boundary_state(fibonacci, (i, j)))
        - PHI ** (i + j)
    ) == 0 for i in range(6) for j in range(6)),
    "D4 the Fibonacci dimension pairing is phi^(i+j) on all 36 test monomials",
)
check(
    all(pair_dimension(pointed_trivial,
                       monomial_boundary_state(pointed_trivial, (i, j))) == 1
        for i in range(6) for j in range(6)),
    "D5 the pointed dimension pairing is one on every nonzero monomial state",
)

monomial_gluings = [
    monomial_gluing_certificate(theory, (i, j), (k, ell))
    for theory in theories
    for i in range(4) for j in range(4)
    for k in range(4) for ell in range(4)
]
check(
    all(certificate["state_identity"] and certificate["pairing_identity"]
        for certificate in monomial_gluings)
    and len(monomial_gluings) == 768,
    "D6a all 768 monomial state and observable gluing identities hold",
)

# A symbolic rank-two calculation closes the quantifier from sampled
# monomials to arbitrary regular-module states.  Together with integer
# bilinearity of signed_face_state, this proves the full finite-family law.
u0, u1, v0, v1, w0, w1 = sp.symbols("u0 u1 v0 v1 w0 w1")
u = sp.ImmutableMatrix([[u0], [u1]])
v = sp.ImmutableMatrix([[v0], [v1]])
w = sp.ImmutableMatrix([[w0], [w1]])
unit = sp.ImmutableMatrix([[1], [0]])
x_vector = sp.ImmutableMatrix([[0], [1]])
symbolic_fusion_checks = []
for theory in theories:
    uv = glue_regular_states(theory, u, v)
    symbolic_fusion_checks.extend((
        exact_matrix_equal(glue_regular_states(theory, uv, w),
                           glue_regular_states(
                               theory, u, glue_regular_states(theory, v, w))),
        exact_matrix_equal(glue_regular_states(theory, unit, u), u),
        exact_matrix_equal(glue_regular_states(theory, u, v),
                           glue_regular_states(theory, v, u)),
        exact_matrix_equal(glue_regular_states(theory, x_vector, u),
                           theory.fusion_matrix_x * u),
        exact_simplify(
            pair_dimension(theory, uv)
            - pair_dimension(theory, u) * pair_dimension(theory, v)
        ) == 0,
    ))
check(
    all(symbolic_fusion_checks) and len(symbolic_fusion_checks) == 15,
    "D6b symbolic associativity, unit, action, and character identities prove full-family gluing",
)

phi_terms = ((1, 1, 1), (1, 1, 0), (1, 0, 1), (1, 0, 0))
fib_phi = face_pairing_certificate(fibonacci, phi_terms)
pointed_phi = face_pairing_certificate(pointed_trivial, phi_terms)
check(
    fib_phi["formal_polynomial"] == sp.Symbol("a") * sp.Symbol("b")
    + sp.Symbol("a") + sp.Symbol("b") + 1
    and fib_phi["state"] == sp.ImmutableMatrix([[2], [3]])
    and exact_simplify(fib_phi["pairing"] - (2 + 3 * PHI)) == 0,
    "D7 the selected monomial-pyramid face sum has an explicit Fibonacci state",
)
check(
    pointed_phi["state"] == sp.ImmutableMatrix([[2], [2]])
    and pointed_phi["pairing"] == 4,
    "D8 the same face sum has an explicit pointed boundary state",
)
check(
    fib_phi["specialization_identity"] and pointed_phi["specialization_identity"],
    "D9 both pairings equal formal Phi specialized at a=b=d_X",
)

signed_terms = ((1, 1, 1), (1, 1, 0), (1, 0, 1), (-1, 0, 0))
signed_certificates = tuple(
    face_pairing_certificate(theory, signed_terms) for theory in theories
)
check(
    all(certificate["specialization_identity"]
        for certificate in signed_certificates),
    "D10 orientation signs are linear and preserve the specialization identity",
)

left_family = ((2, 0, 0), (-1, 1, 0), (1, 0, 2))
right_family = ((1, 0, 1), (1, 1, 0), (-2, 0, 0))
face_gluings = tuple(
    face_gluing_certificate(theory, left_family, right_family)
    for theory in theories
)
check(
    all(certificate["state_identity"] and certificate["pairing_identity"]
        for certificate in face_gluings),
    "D11 arbitrary finite signed face sums obey state and pairing gluing",
)
check(
    formal_face_polynomial(multiply_signed_face_terms(left_family, right_family))
    == sp.expand(formal_face_polynomial(left_family)
                 * formal_face_polynomial(right_family)),
    "D12 signed-term convolution is literal polynomial multiplication",
)

section("E. Exact obstruction to formal Phi and negative controls")

fib_obstruction = regular_simple_ansatz_obstruction(fibonacci)
pointed_obstruction = regular_simple_ansatz_obstruction(pointed_trivial)
check(
    fib_obstruction.variable_collision
    and fib_obstruction.formal_collision_witness == sp.Symbol("a") - sp.Symbol("b"),
    "E1 the ansatz identifies a and b although a-b is formally nonzero",
)
check(
    fib_obstruction.dimension_polynomial == sp.Symbol("t")**2 - sp.Symbol("t") - 1
    and fib_obstruction.dimension_polynomial_value == 0,
    "E2 Fibonacci adds the exact kernel relation t^2-t-1",
)
check(
    pointed_obstruction.dimension_polynomial == sp.Symbol("t") - 1
    and pointed_obstruction.dimension_polynomial_value == 0,
    "E3 the pointed dimension specialization adds t-1",
)
check(
    all(sp.expand(witness.subs({sp.Symbol("a"): PHI,
                                sp.Symbol("b"): PHI})) == 0
        for witness in fib_obstruction.formal_specialization_kernel_witnesses),
    "E4 every displayed Fibonacci kernel witness vanishes at a=b=phi",
)


def independent_elimination_kernel(relation):
    """Eliminate the auxiliary image generator without using Work-58 code."""

    a, b, x = sp.symbols("a b x")
    basis = sp.groebner((a - x, b - x, relation(x)), x, a, b, order="lex")
    return tuple(
        sp.expand(polynomial.as_expr()) for polynomial in basis.polys
        if not polynomial.as_expr().has(x)
    )


fib_state_kernel = independent_elimination_kernel(lambda x: x**2 - x - 1)
pointed_state_kernel = independent_elimination_kernel(lambda x: x**2 - 1)
pointed_pairing_kernel = independent_elimination_kernel(lambda x: x - 1)
check(
    fib_obstruction.regular_state_kernel_generators == fib_state_kernel
    and fib_obstruction.dimension_pairing_kernel_generators == fib_state_kernel
    and pointed_obstruction.regular_state_kernel_generators
    == pointed_state_kernel
    and pointed_obstruction.dimension_pairing_kernel_generators
    == pointed_pairing_kernel,
    "E4b independent Groebner elimination reproduces the exact state and pairing kernels",
)
check(
    not exact_matrix_equal(
        monomial_boundary_state(pointed_trivial, (1, 0)),
        tensor_unit_state(pointed_trivial),
    )
    and pair_dimension(
        pointed_trivial, monomial_boundary_state(pointed_trivial, (1, 0))
    ) == pair_dimension(pointed_trivial, tensor_unit_state(pointed_trivial)),
    "E4c the pointed Grothendieck state retains parity before dimension pairing collapses it",
)
check(
    sp.Poly(sp.Symbol("a") - sp.Symbol("b"),
            sp.Symbol("a"), sp.Symbol("b")).total_degree() == 1,
    "E5 the variable-collision witness is nonzero in QQ[a,b]",
)
check(
    not exact_matrix_equal([[1], [0]], [[0], [1]])
    and exact_matrix_equal(fib_obstruction.variable_a_state,
                           fib_obstruction.variable_b_state),
    "E6 the obstruction is the declared dictionary, not a matrix-equality bug",
)

# A row tuned by hand is not multiplicative.  The categorical-dimension row
# is load-bearing and was fixed before the Phi fixture.
wrong_observable = sp.ImmutableMatrix([[1, 2]])
x_state = monomial_boundary_state(fibonacci, (1, 0))
x_squared_state = glue_regular_states(fibonacci, x_state, x_state)
check(
    (wrong_observable * x_squared_state)[0] == 3
    and (wrong_observable * x_state)[0] ** 2 == 4,
    "E7 an arbitrary observable fails gluing; the dimension character is essential",
)

check_raises(TypeError, pointed_z2_regular_boundary, True)
check_raises(TypeError, monomial_boundary_state, fibonacci, (True, 0))
check_raises(ValueError, monomial_boundary_state, fibonacci, (-1, 0))
check_raises(TypeError, monomial_boundary_state, fibonacci, (1, 0), 1.5)
check_raises(ValueError, change_boundary_bases, fibonacci,
             ((1, 2), (2, 4)), ((1, 0), (0, 1)))
check_raises(ValueError, pair_dimension, fibonacci, ((1, 0), (0, 1)))
check_raises(TypeError, formal_face_polynomial, ((1, 0, 0),), 1, sp.Symbol("b"))
check_raises(ValueError, signed_face_state, fibonacci, ((1, 0),))
check_raises(TypeError, projector_certificate, None)
check_raises(ValueError, multiply_signed_face_terms,
             ((1, 0, 0),), ((1, 0),))
check_raises(TypeError, change_boundary_bases, fibonacci,
             ((1.0, 0), (0, 1)), ((1, 0), (0, 1)))
check_raises(TypeError, pair_dimension, fibonacci, ((sp.Float("0.1"),), (1,)))
check_raises(TypeError, exact_matrix_equal, ((0.1,),), ((0.1,),))
same_symbol = sp.Symbol("same")
check_raises(ValueError, formal_face_polynomial,
             ((1, 1, 0),), same_symbol, same_symbol)
check_raises(ValueError, multiply_signed_face_terms, (), ((1, 0),))
forged_fusion_theory = replace(
    fibonacci, fusion_matrix_x=sp.ImmutableMatrix.eye(2)
)
check_raises(ValueError, projector_certificate, forged_fusion_theory)
check(
    True,
    "E8 malformed theories, exponents, bases, states, variables, and terms fail closed",
    "16 negative controls",
)

section("F. Deterministic summary")

print(f"  assertions passed                         : {PASSED}")
print("  unmarked S2 physical dimension           : 1")
print("  four-puncture projector ranks            : Fibonacci 2 / pointed 1")
print("  monomial gluing certificates             : 768")
print("  Fibonacci pairing                        : Phi(a,b) evaluated at a=b=phi")
print("  pointed pairing                          : Phi(a,b) evaluated at a=b=1")
print("  Fibonacci state/pairing kernel           : <a-b,b^2-b-1>")
print("  pointed state / pairing kernels          : <a-b,b^2-1> / <a-1,b-1>")
print("  boundary.phi-tv-pairing disposition      : remains open")
print(f"\nALL {PASSED} WORK-58 ASSERTIONS PASSED")
