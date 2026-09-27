"""Exact finite companions for the Theory289 noncentral-conormal proof.

The biquadratic field B=Q(r,s), r²=2,s²=3, is NOT the native H. Its
fixed fields do NOT satisfy H=L+T; no actual-A representation is inferred.
These checks validate bimodule/cocycle identities and information-loss
hostiles, never native infinite series or a solid-category comparison.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
import json


BASELINE = "a67a2ee947b8f68c9070259f4c5ca86d0bc01d62"


def element(coefficients):
    """Basis order 1,r,s,rs. Reject inexact and bool coefficients."""
    if not isinstance(coefficients, (tuple, list)) or len(coefficients) != 4:
        raise ValueError("four exact coefficients in basis 1,r,s,rs required")
    if any(type(x) not in (int, Fraction) for x in coefficients):
        raise ValueError("literal int/Fraction coefficients required")
    return tuple(Fraction(x) for x in coefficients)


ZERO = element((0, 0, 0, 0))
ONE = element((1, 0, 0, 0))
R = element((0, 1, 0, 0))
S = element((0, 0, 1, 0))
RS = element((0, 0, 0, 1))
BASIS = (ONE, R, S, RS)


def add(*values):
    values = [element(value) for value in values]
    return tuple(sum((value[i] for value in values), Fraction(0))
                 for i in range(4))


def scale(value, scalar):
    if type(scalar) not in (int, Fraction):
        raise ValueError("exact scalar required")
    return tuple(Fraction(scalar) * x for x in element(value))


def multiply(left, right):
    left, right = element(left), element(right)
    result = [Fraction(0)] * 4
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            coefficient = 2 ** ((i & 1) * (j & 1))
            coefficient *= 3 ** (((i >> 1) & 1) * ((j >> 1) & 1))
            result[i ^ j] += coefficient * a * b
    return tuple(result)


def sigma(value):
    """Flip r, fixing T=Q(s)."""
    value = element(value)
    return tuple((-1 if i & 1 else 1) * x for i, x in enumerate(value))


def tau(value):
    """Flip s, fixing L=Q(r)."""
    value = element(value)
    return tuple((-1 if i & 2 else 1) * x for i, x in enumerate(value))


def theta(value):
    return sigma(tau(value))


def d_sigma(value):
    return add(sigma(value), scale(value, -1))


def d_tau(value):
    return add(tau(value), scale(value, -1))


def beta(left, right):
    """Cup of twisted universal-differential quotients: dσx * σ(dτy)."""
    return multiply(d_sigma(left), sigma(d_tau(right)))


def extension_element(value):
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise ValueError("a pair (field value, bimodule value) is required")
    return element(value[0]), element(value[1])


def extension_product(left, right, *, centralize=False):
    """M=B with left usual action and right action twisted by sigma*tau."""
    if type(centralize) is not bool:
        raise ValueError("literal centralize flag required")
    x, m = extension_element(left)
    y, n = extension_element(right)
    right_scalar = y if centralize else theta(y)
    return multiply(x, y), add(multiply(x, n), multiply(m, right_scalar),
                               beta(x, y))


def cocycle_residual(x, y, z, *, centralize=False):
    right_scalar = z if centralize else theta(z)
    return add(multiply(beta(x, y), right_scalar), beta(multiply(x, y), z),
               scale(multiply(x, beta(y, z)), -1),
               scale(beta(x, multiply(y, z)), -1))


def noncentral_controls():
    field_cases = cocycle_cases = module_cases = 0
    for x, y, z in product(BASIS, repeat=3):
        assert multiply(multiply(x, y), z) == multiply(x, multiply(y, z))
        field_cases += 1
        assert cocycle_residual(x, y, z) == ZERO
        cocycle_cases += 1
        # Left/right associativity and commutation for the ACTUAL actions.
        assert multiply(multiply(x, y), z) == multiply(x, multiply(y, z))
        assert multiply(multiply(x, theta(y)), theta(z)) == multiply(
            x, theta(multiply(y, z)))
        assert multiply(multiply(x, y), theta(z)) == multiply(
            x, multiply(y, theta(z)))
        module_cases += 3
    extension_basis = tuple((x, ZERO) for x in BASIS)
    extension_basis += tuple((ZERO, x) for x in BASIS)
    associativity_cases = 0
    for x, y, z in product(extension_basis, repeat=3):
        assert extension_product(extension_product(x, y), z) == \
            extension_product(x, extension_product(y, z))
        associativity_cases += 1
    for x in extension_basis:
        assert extension_product((ONE, ZERO), x) == x
        assert extension_product(x, (ONE, ZERO)) == x
    assert beta(R, S) == scale(RS, 4) != ZERO
    assert multiply(beta(R, S), theta(R)) != multiply(R, beta(R, S))
    assert cocycle_residual(R, S, R, centralize=True) == scale(S, 16)
    return {
        "field_basis_associativity_cases": field_cases,
        "noncentral_cocycle_basis_cases": cocycle_cases,
        "bimodule_axiom_basis_cases": module_cases,
        "square_zero_extension_basis_associativity_cases": associativity_cases,
        "wrong_central_action_residual": "16*s",
        "native_H_sum_condition_satisfied": False,
        "native_A_replaced_by_companion": False,
    }


def algebraic_differential_controls():
    # U_T maps to B with right sigma action by a⊗b -> a sigma(b).
    ds = d_sigma(R)
    assert ds == scale(R, -2) != ZERO
    assert multiply(R, R) == scale(ONE, 2)
    assert d_sigma(multiply(R, R)) == ZERO
    assert add(multiply(R, ds), multiply(ds, sigma(R))) == ZERO
    wrong_central_derivative = scale(multiply(R, ds), 2)
    assert wrong_central_derivative == scale(ONE, -8) != ZERO
    # Relative fixed-field inputs are killed on their required sides.
    for fixed in (ONE, S):
        assert d_sigma(fixed) == ZERO
    for fixed in (ONE, R):
        assert d_tau(fixed) == ZERO
    # Both inputs are separable algebraic, yet their noncentral tensor
    # quotient survives. In a central bimodule the displayed relation kills it.
    witness = beta(R, S)
    assert witness != ZERO
    assert add(multiply(R, witness), multiply(witness, theta(R))) == ZERO
    return {
        "separable_algebraic_noncentral_differential": "d_sigma(r)=-2*r",
        "noncentral_tensor_quotient_witness": "beta(r,s)=4*r*s",
        "centralized_polynomial_derivative_would_be": "-8",
        "ordinary_field_companion_only": True,
    }


def tensor_differential(value):
    value = element(value)
    return ((ONE, value), (scale(value, -1), ONE))


def kernel_tensor(terms):
    if not isinstance(terms, (list, tuple)):
        raise ValueError("a finite tensor-term sequence is required")
    normalized = []
    for pair in terms:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise ValueError("each tensor term has two field factors")
        normalized.append((element(pair[0]), element(pair[1])))
    if add(*(multiply(a, b) for a, b in normalized)) != ZERO:
        raise ValueError("tensor representative must have zero product sum")
    return tuple(normalized)


def tensor_left(value, terms):
    return tuple((multiply(value, a), b) for a, b in kernel_tensor(terms))


def tensor_right(terms, value):
    return tuple((a, multiply(b, value)) for a, b in kernel_tensor(terms))


def inverse_q(omega, eta):
    """Formula (14) in the finite twisted-bimodule cocycle companion."""
    omega, eta = kernel_tensor(omega), kernel_tensor(eta)
    return add(*(multiply(a, beta(multiply(b, c), d))
                 for a, b in omega for c, d in eta))


def inverse_controls():
    generator_cases = balance_cases = 0
    for x, y in product(BASIS, repeat=2):
        omega, eta = tensor_differential(x), tensor_differential(y)
        value = inverse_q(omega, eta)
        assert value == beta(x, y)
        generator_cases += 1
        for h in BASIS:
            assert inverse_q(tensor_right(omega, h), eta) == inverse_q(
                omega, tensor_left(h, eta))
            assert inverse_q(tensor_left(h, omega), eta) == multiply(h, value)
            assert inverse_q(omega, tensor_right(eta, h)) == multiply(value, theta(h))
            balance_cases += 3
        # T=Q(s) acts centrally on U_T; L=Q(r) acts centrally on U_L.
        for t in (ONE, S):
            assert inverse_q(tensor_left(t, omega), eta) == inverse_q(
                tensor_right(omega, t), eta)
            balance_cases += 1
        for ell in (ONE, R):
            assert inverse_q(omega, tensor_left(ell, eta)) == inverse_q(
                omega, tensor_right(eta, ell))
            balance_cases += 1
    return {
        "inverse_on_differential_generator_cases": generator_cases,
        "T_L_middle_and_outer_balance_cases": balance_cases,
        "zero_product_sum_required": True,
        "native_conormal_computed_by_finite_test": False,
    }


def jacobi_obstruction_control():
    """Finite first-jet bracket forced by the native ell*u=b+a split.

    This is deliberately a NON-LIE table, not a model of the native field
    or of an associative order-three deformation. It audits the sign of
    the necessary Jacobi obstruction, whose universal proof is in the text.
    """
    # Coordinates 1,ell,u,b. Unspecified pair brackets are zero; all pairs
    # in this table are actually fixed by the displayed native first jets.
    unit = (1, 0, 0, 0)
    ell = (0, 1, 0, 0)
    u = (0, 0, 1, 0)
    b = (0, 0, 0, 1)
    table = {(1, 2): unit, (2, 3): tuple(-x for x in u)}

    def bracket(x, y):
        out = [0] * 4
        for (i, j), value in table.items():
            coefficient = x[i] * y[j] - x[j] * y[i]
            out = [a + coefficient * z for a, z in zip(out, value)]
        return tuple(out)

    terms = (bracket(ell, bracket(u, b)), bracket(u, bracket(b, ell)),
             bracket(b, bracket(ell, u)))
    jacobi = tuple(sum(term[i] for term in terms) for i in range(4))
    assert terms == ((-1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    assert jacobi == (-1, 0, 0, 0)
    return {
        "jacobi_ell_u_b": -1,
        "commutator_convention": "[x,y]=x*y-y*x",
        "nested_convention": "[ell,[u,b]]+[u,[b,ell]]+[b,[ell,u]]",
        "obstructed_order": "epsilon^3=0, epsilon^2 nonzero",
        "central_parameter_and_flatness_required": True,
        "actual_I2_equals_I3_inferred": False,
    }


def receipt():
    return {
        "schema": "Theory289SolidCompanion/v1",
        "baseline": BASELINE,
        "authority": "exact-finite-companion-only",
        "automatic_promotions": 0,
        "noncentral": noncentral_controls(),
        "algebraic_differential": algebraic_differential_controls(),
        "explicit_inverse": inverse_controls(),
        "higher_central_obstruction": jacobi_obstruction_control(),
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
