"""Experiment 56 — all-degree stellar theorem and rank-two Frobenius escape.

This deterministic experiment is a regression suite for :mod:`apoly.stellar`.
The theorem is proved for every degree in that module and in ``work-41.md``;
the finite loops below check the general symbolic identities and guard the
implementation.  They are not used as bounded evidence for the theorem.
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp

from apoly.stellar import (
    RankTwoFrobenius,
    basis_pairs,
    coboundary_expr,
    corrupt_face_orientation,
    determinant_weight,
    edge_boundary_weight_sum,
    edge_potential,
    face_weight_sum,
    frobenius_boundary_scope,
    generic_alternating_potential,
    is_closed_oriented_boundary,
    octahedron_boundary,
    oriented_edge_boundary,
    rank2_pairing_determinant,
    rank2_specialness_numerators,
    rank2_trace_checks_mod_prime,
    rank2_trace_frobenius,
    stellar_defect_expr,
    stellar_dimension,
    tetrahedron_boundary,
)


print("=" * 76)
print("Experiment 56 — all-degree stellar theorem + rank-two Frobenius boundary")
print("=" * 76)

OK: list[bool] = []


def check(label: str, condition: bool) -> None:
    condition = bool(condition)
    OK.append(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}")
    if not condition:
        raise AssertionError(label)


def zero_mod(expr: sp.Expr, modulus: int, symbols: tuple[sp.Symbol, ...]) -> bool:
    return sp.Poly(sp.expand(expr), *symbols, modulus=modulus).is_zero


x, y, z, v = sp.symbols("x y z v")
u, w = sp.symbols("u w")


# ---------------------------------------------------------------------------
print("\nA. All-degree determinant basis (finite checks of proved identities)\n")

sample_pairs = basis_pairs(12)
basis_identity_ok = all(
    sp.expand(
        determinant_weight(p, q, x, y, z)
        - coboundary_expr(edge_potential(p, q, u, w), (u, w), (x, y, z))
    )
    == 0
    for p, q in sample_pairs
)
check("m_{p,q} = delta(g_{p,q}) for every basis pair through D=12", basis_identity_ok)

stellar_identity_ok = all(
    stellar_defect_expr(determinant_weight(p, q, x, y, z), (x, y, z), v) == 0
    for p, q in sample_pairs
)
check("every checked determinant basis vector satisfies the stellar identity", stellar_identity_ok)

check(
    "basis count equals floor((D-1)^2/4) for D=0..64",
    all(len(basis_pairs(D)) == stellar_dimension(D) for D in range(65)),
)
check(
    "the exact initial dimension vector is 0,0,0,1,2,4,6,9",
    [stellar_dimension(D) for D in range(8)] == [0, 0, 0, 1, 2, 4, 6, 9],
)

generic_g, generic_coefficients = generic_alternating_potential(7, u, w)
generic_m = coboundary_expr(generic_g, (u, w), (x, y, z))
generic_expected = sum(
    coefficient * determinant_weight(p, q, x, y, z)
    for (p, q), coefficient in generic_coefficients.items()
    if q >= 1
)
check(
    "generic Alt_2 polynomial through D=7 spans by determinants modulo gradients",
    sp.expand(generic_m - generic_expected) == 0,
)

gradient_coefficients = sp.symbols("h1:13")
h_u = sum(gradient_coefficients[i - 1] * u**i for i in range(1, 13))
h_w = sum(gradient_coefficients[i - 1] * w**i for i in range(1, 13))
check(
    "all generic polynomial gradients h(u)-h(w) through D=12 lie in ker(delta)",
    coboundary_expr(h_u - h_w, (u, w), (x, y, z)) == 0,
)

independence_pairs = basis_pairs(14)
independence_polys = {
    pair: sp.Poly(determinant_weight(*pair, x, y, z), x, y, z)
    for pair in independence_pairs
}
leading_witness_ok = all(
    polynomial.coeff_monomial(x**p * y**q) == (1 if pair == (p, q) else 0)
    for (p, q) in independence_pairs
    for pair, polynomial in independence_polys.items()
)
check(
    "unique x^p y^q witness proves independence in the D=14 regression",
    leading_witness_ok,
)
check(
    "each determinant basis vector has exact total degree p+q",
    all(
        independence_polys[(p, q)].total_degree() == p + q
        for p, q in independence_pairs
    ),
)


# ---------------------------------------------------------------------------
print("\nB. Characteristic and orientation behavior\n")

m21 = determinant_weight(2, 1, x, y, z)
m21_swap = m21.subs({x: y, y: x}, simultaneous=True)
check("over characteristic zero, a transposition negates m_{2,1}", sp.expand(m21_swap + m21) == 0)
check("over characteristic zero, nonzero m_{2,1} is not symmetric", sp.expand(m21_swap - m21) != 0)
check(
    "in characteristic two, the same alternating determinant is permutation-symmetric",
    zero_mod(m21_swap - m21, 2, (x, y, z)),
)
check(
    "strict alternation still forces repeated-vertex vanishing in characteristic two",
    zero_mod(m21.subs(y, x), 2, (x, z)),
)

bad_char2_edge = u * w
bad_skew_condition = zero_mod(
    bad_char2_edge.subs({u: w, w: u}, simultaneous=True) + bad_char2_edge,
    2,
    (u, w),
)
bad_diagonal = sp.Poly(bad_char2_edge.subs(w, u), u, modulus=2).is_zero
check(
    "char-2 skew-symmetry alone is too weak (u*w passes sign but not diagonal vanishing)",
    bad_skew_condition and not bad_diagonal,
)
check(
    "the determinant coboundary and stellar identities survive coefficient reduction mod 2",
    all(
        zero_mod(
            stellar_defect_expr(determinant_weight(p, q, x, y, z), (x, y, z), v),
            2,
            (v, x, y, z),
        )
        for p, q in basis_pairs(9)
    ),
)


# ---------------------------------------------------------------------------
print("\nC. Closed-boundary Stokes cancellation and negative control\n")

tetra = tetrahedron_boundary()
octa = octahedron_boundary()


class SameDisplayVertex:
    """Distinct identity-hash vertices with deliberately colliding repr keys."""

    def __repr__(self) -> str:
        return "v"


same_display_vertices = tuple(SameDisplayVertex() for _ in range(4))
same_display_tetra = tuple(
    tuple(same_display_vertices[vertex] for vertex in face) for face in tetra
)
check(
    "tetrahedron boundary cancels even when distinct vertices share display keys",
    is_closed_oriented_boundary(tetra)
    and is_closed_oriented_boundary(same_display_tetra),
)
check("octahedron boundary has exact oriented edge cancellation", is_closed_oriented_boundary(octa))

t_values = dict(enumerate(sp.symbols("t0:4")))
o_values = dict(enumerate(sp.symbols("o0:6")))
closed_weight = sum(
    (index + 1) * determinant_weight(p, q, x, y, z)
    for index, (p, q) in enumerate(basis_pairs(7))
)
check(
    "a fixed nontrivial determinant combination sums to zero on the tetrahedral sphere",
    face_weight_sum(tetra, t_values, closed_weight, (x, y, z)) == 0,
)
check(
    "a fixed nontrivial determinant combination sums to zero on the octahedral sphere",
    face_weight_sum(octa, o_values, closed_weight, (x, y, z)) == 0,
)

corrupt_tetra = corrupt_face_orientation(tetra, 0)
check("reversing one tetrahedral face creates a nonzero oriented boundary", bool(oriented_edge_boundary(corrupt_tetra)))
numeric_values = {0: sp.Integer(1), 1: sp.Integer(2), 2: sp.Integer(4), 3: sp.Integer(8)}
corrupt_sum = face_weight_sum(corrupt_tetra, numeric_values, m21, (x, y, z))
check("orientation-corruption negative control is nonzero over QQ", corrupt_sum == 96)
check(
    "cochain Stokes holds exactly on the corrupted chain too",
    corrupt_sum
    == edge_boundary_weight_sum(
        corrupt_tetra,
        numeric_values,
        edge_potential(2, 1, u, w),
        (u, w),
    ),
)
corrupt_symbolic = face_weight_sum(corrupt_tetra, t_values, m21, (x, y, z))
check(
    "orientation corruption is identically invisible modulo 2",
    corrupt_symbolic != 0
    and zero_mod(corrupt_symbolic, 2, tuple(t_values.values())),
)


# ---------------------------------------------------------------------------
print("\nD. First rank-two Frobenius boundary system\n")

alpha, beta, eps_one, eps_x = sp.symbols("alpha beta eps_one eps_x")
generic_frobenius = RankTwoFrobenius(alpha, beta, eps_one, eps_x)
generic_checks = generic_frobenius.exact_checks()
check("generic rank-two quotient algebra has an exact unit", generic_checks["unit"])
check("generic rank-two quotient algebra is exactly associative", generic_checks["associativity"])
check(
    "pairing determinant has the proved closed formula",
    generic_frobenius.pairing_determinant
    == rank2_pairing_determinant(alpha, beta, eps_one, eps_x),
)
check("inverse-pairing coproduct satisfies both counit equations", generic_checks["counit"])
check("inverse-pairing coproduct satisfies both Frobenius equations", generic_checks["frobenius"])
check("inverse-pairing coproduct is coassociative", generic_checks["coassociativity"])

trace_frobenius = rank2_trace_frobenius(alpha, beta)
special_numerators = rank2_specialness_numerators(alpha, beta, 2, alpha)
check("trace counit annihilates both normalized-specialness numerators", special_numerators == (0, 0))
trace_checks = trace_frobenius.exact_checks(require_special=True)
check("trace solution satisfies unit/associativity/counit/Frobenius/coassociativity", all(trace_checks.values()))
check("trace solution has Euler element exactly 1", trace_frobenius.euler_element == sp.Matrix([1, 0]))
check(
    "trace pairing determinant is the quadratic discriminant alpha^2+4*beta",
    sp.expand(trace_frobenius.pairing_determinant - (alpha**2 + 4 * beta)) == 0,
)

constant_eq, x_eq = rank2_specialness_numerators(alpha, beta, eps_one, eps_x)
resultant = sp.factor(sp.resultant(x_eq, constant_eq, eps_x))
check(
    "char-not-2 special system has only the degenerate branch or trace branch",
    sp.expand(resultant + eps_one * (alpha**2 + 4 * beta) * (eps_one - 2)) == 0,
)

nonspecial = RankTwoFrobenius(0, 1, 1, 0)
nonspecial_checks = nonspecial.exact_checks()
check("a non-special Frobenius negative control still satisfies all Frobenius laws", all(nonspecial_checks.values()))
check(
    "the same negative control deliberately fails normalized specialness",
    not all(item == sp.zeros(2, 1) for item in nonspecial.specialness_residuals()),
)

char2 = rank2_trace_checks_mod_prime(2, 1, 1)
check("trace-special system satisfies every law in characteristic two", all(char2.values()))
char3 = rank2_trace_checks_mod_prime(3, 1, 1)
check("trace-special system satisfies every law in characteristic three", all(char3.values()))
char5 = rank2_trace_checks_mod_prime(5, 0, 1)
check("trace-special system satisfies every law in characteristic five", all(char5.values()))

char2_degenerate_rejected = False
try:
    rank2_trace_checks_mod_prime(2, 0, 1)
except ValueError:
    char2_degenerate_rejected = True
check("characteristic-two inseparable alpha=0 branch is correctly rejected", char2_degenerate_rejected)

scope = frobenius_boundary_scope()
check("rank-two Frobenius boundary algebra is explicitly solved", scope["rank_two_frobenius_algebra_solved"])
check("rank-two tensor data escapes the face-only scalar ansatz", scope["face_only_scalar_no_go_escaped"])
check("deliberate negative result: no Phi observable bridge is claimed", not scope["phi_observable_constructed"])
check("deliberate negative result: no TV boundary construction is claimed", not scope["turaev_viro_boundary_constructed"])


print("\n" + "=" * 76)
print(f"RESULT: {sum(OK)}/{len(OK)} exact checks passed")
print("=" * 76)
