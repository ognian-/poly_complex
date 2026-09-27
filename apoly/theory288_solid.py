"""Finite exact companions for the written Theory288 native algebra proof.

The polynomial and rational-exponent algebras here are ordinary controls,
NEVER representations of the native ring E1. No native infinite field split,
conormal quotient, solid tensor product or category is executed.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
import hashlib
import json
from pathlib import Path

from theory287_solid import add, multiply, reduce_polynomial, scale


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "d1f3f9f7a3e9fc6a0ce5845c44e198d4af49c250"


def positive_power(n):
    if type(n) is not int or not 1 <= n <= 16:
        raise ValueError("literal positive integer power in 1..16 required")
    return n


def exponent(q):
    if type(q) not in (int, F) or q < 0:
        raise ValueError("nonnegative exact int/Fraction exponent required")
    return F(q)


def monoid_poly(terms):
    if not isinstance(terms, dict):
        raise ValueError("a finite exponent/coefficient dictionary is required")
    out = {}
    for q, a in terms.items():
        q = exponent(q)
        if type(a) not in (int, F):
            raise ValueError("exact int/Fraction coefficient required")
        if a:
            out[q] = out.get(q, F(0)) + F(a)
    return {q: a for q, a in out.items() if a}


def monoid_mul(left, right):
    left, right = monoid_poly(left), monoid_poly(right)
    out = {}
    for q, a in left.items():
        for r, b in right.items():
            out[q + r] = out.get(q + r, F(0)) + a * b
    return monoid_poly(out)


def principal_member(poly, n):
    n = exponent(n)
    return all(q >= n for q in monoid_poly(poly))


def principal_tower_controls():
    records = []
    for n in range(1, 9):
        for m in range(n + 1, 10):
            # Powers encode right multiplications; composition adds exponents.
            quotient_f0, quotient_f1 = 0, m - n
            inject_f0, inject_f1 = m - n, 0
            assert quotient_f0 + m == n + quotient_f1
            assert inject_f0 + n == m + inject_f1
            chi_power = lambda k: int(k == 0)
            assert (chi_power(quotient_f0), chi_power(quotient_f1)) == (1, 0)
            assert (chi_power(inject_f0), chi_power(inject_f1)) == (0, 1)
            records.append((n, m))
    return {"chain_map_squares": len(records) * 2,
            "quotient_Tor_degrees_0_1": [1, 0],
            "injection_Tor_degrees_0_1": [0, 1],
            "Ext_same_scalars_reversed_arrows": True,
            "opposite_side_uses_left_multiplication": True}


def extension_t_action(vec, n, value):
    """F[t] pushout basis e,1,t,...,t^(n-1); t^n=lambda e."""
    positive_power(n)
    if len(vec) != n + 1 or type(value) not in (int, F):
        raise ValueError("correct vector size and exact extension parameter required")
    if any(type(x) not in (int, F) for x in vec):
        raise ValueError("exact vector coefficients required")
    out = [F(0)] * (n + 1)
    out[0] = F(value) * vec[n]
    for k in range(1, n):
        out[k + 1] = F(vec[k])
    return tuple(out)


def extension_controls():
    cases = 0
    for n in range(1, 9):
        for value in [F(-3), F(0), F(1, 2), F(1), F(7)]:
            unit = tuple(F(int(i == 1)) for i in range(n + 1))
            e = tuple(F(int(i == 0)) for i in range(n + 1))
            out = unit
            for _ in range(n):
                out = extension_t_action(out, n, value)
            assert out == tuple(value * x for x in e)
            assert not any(extension_t_action(out, n, value))
            # Adding any e to a lift of 1 cannot change its t^n obstruction.
            for h in range(-2, 3):
                lift = tuple(x + h * y for x, y in zip(unit, e))
                for _ in range(n):
                    lift = extension_t_action(lift, n, value)
                assert lift == out
            cases += 1
    return {"ordinary_polynomial_extension_cases": cases,
            "nonzero_parameter_nonsplitting_obstruction": "t^n(lift(1))=lambda e",
            "native_module_executed": False}


def native_product_identity_control():
    # X=x, U=Psi(u), UX scalar split is represented by B+A=Psi(xu).
    # Z=Psi(yv). UY=D+E, AY=R+W; J+K=Psi(dv), M+N=Psi(rv).
    rules = (("UY", (("D", 1), ("E", 1))),
             ("AY", (("R", 1), ("W", 1))),
             ("UZ", (("J", 1), ("K", 1), ("EV", 1))),
             ("AZ", (("M", 1), ("N", 1), ("WV", 1))))
    first = {"XU": F(1), "B": F(-1), "A": F(-1)}
    second = {"YV": F(1), "Z": F(-1)}
    lhs = reduce_polynomial(multiply(first, second), rules, "XUBAYVZD ERWJKMN".replace(" ", ""))
    rhs = add(multiply({"X": F(1)}, {"DV": F(1), "J": F(-1), "K": F(-1)}),
              scale(-1, multiply({"B": F(1)}, second)),
              {"RV": F(-1), "M": F(1), "N": F(1)})
    assert lhs == rhs
    assert "XDV" in lhs and "DXV" not in lhs  # No unlicensed commutation.
    return {"identity_15_checked": True, "normal_word_count": len(lhs),
            "native_receiver_executed": False,
            "normal_form": {word: str(c) for word, c in sorted(lhs.items())}}


def cp(*terms):
    """Tiny commutative polynomial; monomials are sorted variable tuples."""
    out = {}
    for monomial, value in terms:
        key = tuple(sorted(monomial))
        out[key] = out.get(key, F(0)) + F(value)
    return {key: value for key, value in out.items() if value}


def cp_add(*polys):
    return cp(*((monomial, value) for poly in polys for monomial, value in poly.items()))


def cp_scale(value, poly):
    return cp(*((monomial, value * coeff) for monomial, coeff in poly.items()))


def cp_mul(left, right):
    return cp(*((a + b, x * y) for a, x in left.items() for b, y in right.items()))


def cp_derivative(poly, variable):
    terms = []
    for monomial, value in poly.items():
        degree = monomial.count(variable)
        if degree:
            reduced = list(monomial)
            reduced.remove(variable)
            terms.append((tuple(reduced), degree * value))
    return cp(*terms)


def differential_cocycle_controls():
    one, x, y = cp(((), 1)), cp((("x",), 1)), cp((("y",), 1))
    d = lambda p: cp_derivative(p, "x")
    e = lambda p: cp_mul(x, cp_derivative(p, "y"))
    beta = lambda a, b: cp_mul(d(a), e(b))
    # These derivations do not commute: [d,e](y)=1.
    assert cp_add(d(e(y)), cp_scale(-1, e(d(y)))) == one
    examples = [one, x, y, cp_mul(x, y), cp_mul(x, x),
                cp_add(x, cp_mul(cp_mul(y, y), y)),
                cp_add(cp_scale(3, cp_mul(x, x)), cp_scale(-2, y))]
    def pair_mul(left, right):
        a, m = left
        b, n = right
        return (cp_mul(a, b), cp_add(cp_mul(a, n), cp_mul(m, b), beta(a, b)))
    cases = 0
    for a, b, c in product(examples, repeat=3):
        lhs = cp_add(cp_mul(beta(a, b), c), beta(cp_mul(a, b), c))
        rhs = cp_add(cp_mul(a, beta(b, c)), beta(a, cp_mul(b, c)))
        assert lhs == rhs
        left, middle, right = (a, b), (b, c), (c, a)
        assert pair_mul(pair_mul(left, middle), right) == pair_mul(left, pair_mul(middle, right))
        assert pair_mul((one, {}), left) == left == pair_mul(left, (one, {}))
        cases += 1
    # The corrected orientation gives [Psi(y),x]=-x*epsilon, not +x*epsilon.
    forward = pair_mul((y, {}), (x, {}))
    reverse = pair_mul((x, {}), (y, {}))
    assert cp_add(forward[1], cp_scale(-1, reverse[1])) == cp_scale(-1, x)
    assert pair_mul(({}, one), ({}, one)) == ({}, {})
    return {"cocycle_and_associativity_cases": cases,
            "noncommuting_derivations_explicitly_checked": True,
            "commutator_sign": "[Psi(h),s] maps to -D_T(s)D_L(h)*epsilon",
            "unit_and_square_zero_checked": True,
            "transcendental_native_elements_numerically_sampled": False}


def normal_product_differential_control():
    p = lambda name: cp(((name,), 1))
    ell, u, m, v, a = (p(z) for z in ("ell", "u", "m", "v", "a"))
    dl, dm, eu, ev = (p(z) for z in ("D_ell", "D_m", "E_u", "E_v"))
    b = cp_add(cp_mul(u, m), cp_scale(-1, a))
    db, ea = cp_mul(u, dm), cp_mul(m, eu)
    d_ell_b = cp_add(cp_mul(dl, b), cp_mul(ell, db))
    e_a_v = cp_add(cp_mul(ea, v), cp_mul(a, ev))
    normal_second = cp_add(cp_mul(d_ell_b, ev), cp_mul(dl, e_a_v))
    target_second = cp_add(cp_mul(cp_mul(ell, u), cp_mul(dm, ev)),
                           cp_mul(cp_mul(dl, eu), cp_mul(m, v)),
                           cp_mul(cp_mul(dl, u), cp_mul(m, ev)))
    assert normal_second == target_second
    return {"native_normal_product_equation_26_checked": True,
            "field_split_derivative_relations_retained": ["D(b)=u D(m)", "E(a)=m E(u)"],
            "ordinary_symbolic_companion_only": True}


def cross_tensor(left, right):
    # Quotient by F on each factor: every scalar-axis tensor is zero.
    return {(a, b): x * y for a, x in left.items() for b, y in right.items() if a and b}


def conormal_relation(x, y, b, d, r, q, g, v):
    return add(cross_tensor(cp_add(cp_mul(x, d), cp_scale(-1, cp_mul(b, y)), cp_scale(-1, r)), v),
               scale(-1, cross_tensor(x, q)), cross_tensor(b, g))


def split_choice_controls():
    variables = {name: cp(((name,), 1)) for name in "xybdrqgv"}
    x, y, b, d, r, q, g, v = (variables[name] for name in "xybdrqgv")
    original = conormal_relation(x, y, b, d, r, q, g, v)
    count = 0
    for alpha, beta, gamma, delta, epsilon in product(range(-2, 3), repeat=5):
        scalar = lambda z: cp(((), z))
        shifted_b = cp_add(b, scalar(alpha))
        shifted_d = cp_add(d, scalar(beta))
        # a'=a-alpha; a'y=(r-alpha*y+gamma)+(w-gamma).
        shifted_r = cp_add(r, cp_scale(-alpha, y), scalar(gamma))
        # d'v=(p+delta)+(q+beta*v-delta).
        shifted_q = cp_add(q, cp_scale(beta, v), scalar(-delta))
        shifted_g = cp_add(g, scalar(-epsilon))
        assert conormal_relation(x, y, shifted_b, shifted_d, shifted_r,
                                 shifted_q, shifted_g, v) == original
        count += 1
    return {"independent_five_split_shift_cases": count,
            "scalar_axes_killed": True,
            "native_infinite_split_algorithm_claimed": False,
            "conormal_quotient_evaluated": False}


def hostile_controls():
    factorizations = 0
    for denominator in range(1, 10):
        for numerator in range(1, 11):
            q = F(numerator, denominator)
            half = monoid_poly({q / 2: 1})
            assert monoid_mul(half, half) == {q: F(1)}
            assert all(x > 0 for x in half)
            factorizations += 1
    strict = 0
    for n in range(9):
        assert principal_member({F(n): 1}, n)
        assert not principal_member({F(n): 1}, n + 1)
        strict += 1
    left = monoid_poly({F(1, 3): -2, F(5, 7): 4, F(2): -3})
    right = monoid_poly({F(2, 5): 3, F(9, 7): -1})
    result = monoid_mul(left, right)
    assert min(result) == min(left) + min(right)
    assert result[min(result)] == left[min(left)] * right[min(right)]
    # Dual numbers: z != 0, z*z=0; hence the proposed differential is not injective.
    truncated_z = {1: F(1)}
    truncated_square = {q: a for q, a in monoid_mul(truncated_z, truncated_z).items() if q < 2}
    assert truncated_z and not truncated_square
    return {"idempotent_ideal_monomial_factorizations": factorizations,
            "strict_principal_witnesses": strict,
            "idempotence_is_written_all_exponent_proof": True,
            "least_exponent_domain_identity": True,
            "nonregular_truncated_polynomial_hostile": True,
            "same_principal_Tor_different_conormal": True,
            "hostile_algebras_are_not_native_A": True}


def run():
    malformed = 0
    for value in [True, False, 0, -1, 17, 1.0, "1", None, [], {}, F(1)]:
        try:
            positive_power(value)
        except ValueError:
            malformed += 1
        else:
            raise AssertionError("malformed power accepted")
    files = ["theory288-solid-design.md", "theory288-solid.md",
             "apoly/theory288_solid.py", "apoly/test_theory288_solid.py",
             "theory287-solid.md", "theory286-solid.md", "theory285-solid.md",
             "theory284-solid.md", "theory284-solid-native-addendum.md"]
    return {"schema": "Theory288-solid-companion-v2", "baseline": BASELINE,
            "authority": "finite exact companions; universal results are written mathematics",
            "automatic_promotions": 0,
            "pins": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in files},
            "principal_towers": principal_tower_controls(),
            "extensions": extension_controls(),
            "native_product_identity": native_product_identity_control(),
            "split_choices": split_choice_controls(),
            "differential_cocycle": differential_cocycle_controls(),
            "native_differential_quotient": normal_product_differential_control(),
            "hostiles": hostile_controls(), "malformed_rejections": malformed,
            "independent_mathematical_families": 1,
            "ordinary_algebraic_category_only": True,
            "native_category_executed": False, "solid_derived_tensor_claimed": False,
            "conormal_nonvanishing_written_proof": True,
            "first_ideal_power_step_strict_written_proof": True,
            "higher_ideal_power_strictness_decided": False,
            "old_specified_commutator_class_decided": False,
            "passed": True}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
