"""Exact polynomial-localization controls for Theory267.

This checks finite coefficient identities and a proved closed-family bound.
It is not a solid-category evaluator or a test for arbitrary infinite series.
"""
from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c"
SOURCE = ROOT.parent / "poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex"
SOURCE_SHA256 = "ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c"


def natural(value, name, maximum=256, positive=False):
    if type(value) is not int or not (1 if positive else 0) <= value <= maximum:
        raise ValueError(f"{name}: exact integer in the allowed range required")
    return value


def polynomial(coefficients):
    if type(coefficients) not in (tuple, list) or not 1 <= len(coefficients) <= 65:
        raise ValueError("polynomial: nonempty list/tuple of at most 65 integers required")
    if any(type(c) is not int or abs(c) > 10**6 for c in coefficients):
        raise ValueError("polynomial: bounded exact integer coefficients required")
    result = list(coefficients)
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    if result == [0]:
        raise ValueError("localizing polynomial must be nonzero")
    return tuple(result)


def prime(value):
    natural(value, "prime", maximum=10000, positive=True)
    if value < 2 or any(value % d == 0 for d in range(2, int(value**0.5) + 1)):
        raise ValueError("a prime is required")
    return value


def valuation(integer, p):
    prime(p)
    if type(integer) is not int or integer == 0:
        raise ValueError("valuation requires a nonzero exact integer")
    result, integer = 0, abs(integer)
    while integer % p == 0:
        result, integer = result + 1, integer // p
    return result


def multiply(left, right, precision):
    natural(precision, "precision", positive=True)
    result = [Fraction(0)] * precision
    for i, a in enumerate(left[:precision]):
        for j, b in enumerate(right[:precision-i]):
            result[i+j] += a*b
    return tuple(result)


def inverse_coefficients(q, precision):
    q = polynomial(q)
    natural(precision, "precision", positive=True)
    if q[0] == 0:
        raise ValueError("no formal inverse at zero constant term")
    answer = [Fraction(1, q[0])]
    for j in range(1, precision):
        answer.append(-sum(q[k]*answer[j-k] for k in range(1, min(j, len(q)-1)+1))/q[0])
    return tuple(answer)


def localization_class(q):
    """Classify the proved family, not an arbitrary solid object."""
    q = polynomial(q)
    c = q[0]
    if abs(c) == 1:
        status = "equivalent_unit_constant"
    elif c == 0:
        status = "zero_completion_nonzero_E_local_source"
    else:
        status = "strict_coefficient_growth_obstruction"
    return {"q": list(q), "constant_term": c, "comparison_class": status,
            "comparison_equivalent": abs(c) == 1,
            "completion_zero": c == 0,
            "native_scope": "single nonzero integral polynomial localization"}


def coefficient_bound(q, denominator_power, degree, p):
    q = polynomial(q)
    natural(denominator_power, "denominator power", maximum=10000)
    natural(degree, "coefficient degree", maximum=1000000)
    prime(p)
    if q[0] == 0 or q[0] % p:
        raise ValueError("p must divide the nonzero constant term")
    return valuation(q[0], p) * (denominator_power + degree)


def superlinear_falsifier(q, denominator_power, p):
    """The coefficient p^(-j^2) exceeds the proved bound for f/q^e.

    The formula works for every e>=0 and integral numerator f; code caps
    are implementation guards, not bounds of the all-index theorem.
    """
    q = polynomial(q)
    natural(denominator_power, "denominator power", maximum=10000)
    prime(p)
    if not q[0] or q[0] % p:
        raise ValueError("p must divide the nonzero constant term")
    a = valuation(q[0], p)
    j = a + denominator_power + 1
    bound = coefficient_bound(q, denominator_power, j, p)
    if not j*j > bound:
        raise AssertionError("superlinear witness formula failed")
    return {"prime": p, "v_p_constant": a, "denominator_power": denominator_power,
            "degree": j, "source_denominator_exponent_at_most": bound,
            "witness_denominator_exponent": j*j,
            "strictly_exceeds_bound": True}


def exact_coefficient_check(q, denominator_power, precision, numerator=(1,)):
    q, numerator = polynomial(q), polynomial(numerator)
    natural(denominator_power, "denominator power", maximum=32)
    natural(precision, "precision", maximum=96, positive=True)
    inverse = inverse_coefficients(q, precision)
    unit = (Fraction(1),) + (Fraction(0),)*(precision-1)
    if multiply(q, inverse, precision) != unit:
        raise AssertionError("inverse recurrence failed")
    power = unit
    for _ in range(denominator_power):
        power = multiply(power, inverse, precision)
    answer = multiply(numerator, power, precision)
    # Integral binomial expansion proves the stronger all-prime denominator
    # divisor c^(e+j); test this exact bound without a factorization oracle.
    for j, value in enumerate(answer):
        if (value * q[0]**(denominator_power+j)).denominator != 1:
            raise AssertionError("coefficient denominator bound failed")
    return {"q": list(q), "denominator_power": denominator_power,
            "precision": precision, "exact_inverse": True,
            "coefficient_divisibility_bound": True,
            "coefficients": [str(x) for x in answer]}


def unit_denominator_family_check(stages, precision):
    """q_m=1+(m+1)t: infinitely many coefficient denominators, all t-units."""
    natural(stages, "stages", maximum=64, positive=True)
    natural(precision, "precision", maximum=96, positive=True)
    unit = (Fraction(1),) + (Fraction(0),)*(precision-1)
    inverse_product, polynomial_product = unit, unit
    for m in range(1, stages+1):
        q = (1, m+1)
        inverse = inverse_coefficients(q, precision)
        if any(x.denominator != 1 for x in inverse):
            raise AssertionError("a unit-constant inverse acquired denominators")
        inverse_product = multiply(inverse_product, inverse, precision)
        polynomial_product = multiply(polynomial_product, q, precision)
    if multiply(inverse_product, polynomial_product, precision) != unit:
        raise AssertionError("coefficient-family product inverse failed")
    return {"stages": stages, "precision": precision,
            "integral_inverse_coefficients": True, "product_inverse": True,
            "single_finite_type_model_for_all_indices_asserted": False,
            "infinite_claim_inferred_from_finite_prefix": False}


def koszul_nilpotent_tail_check(exponent, rows):
    """Scalar coefficient version of the finite inverse for 1-t shift."""
    natural(exponent, "nilpotence exponent", maximum=96, positive=True)
    natural(rows, "rows", maximum=128, positive=True)
    # Operators are sums of (t shift)^k. Check the actual coefficients of
    # both products in Z[t]/t^a[S]/S^rows, without importing the old checker.
    inverse = {(k, k): 1 for k in range(min(exponent, rows))}
    coefficients = dict(inverse)
    for (t_degree, shift), value in inverse.items():
        if t_degree+1 < exponent and shift+1 < rows:
            key = (t_degree+1, shift+1)
            coefficients[key] = coefficients.get(key, 0)-value
    coefficients = {key: value for key, value in coefficients.items() if value}
    if coefficients != {(0, 0): 1}:
        raise AssertionError("Roos geometric inverse failed")
    return {"exponent": exponent, "rows": rows, "both_inverse_products": True,
            "derived_lim1_vanishes_by_finite_prefix": False}


def build():
    actual = sha256(SOURCE.read_bytes()).hexdigest()
    if actual != SOURCE_SHA256:
        raise ValueError("pinned source digest changed")
    return {
        "schema": "Theory267Solid-v1", "baseline_commit": BASELINE,
        "automatic_promotions": 0,
        "source": {"path": str(SOURCE.relative_to(ROOT.parent)), "sha256": actual,
                   "entire_file_read": True, "mirror_modified": False},
        "authority": "advisory receiver-local proofs importing pinned foundations",
        "proved_with_source_scoped_foundations": {
            "solid_derived_completion_idempotent_all_objects": True,
            "solid_derived_complete_implies_E_local_all_objects": True,
            "comparison_defect_E_local_and_t_invertible": True,
            "Gamma_solid_completion_is_ordinary_derived_completion": True,
            "compact_input_comparison_equivalent": True,
            "polynomial_localization_comparison_iff_unit_constant": True,
            "infinite_unit_constant_localization_extension": True,
            "E_local_t_invertible_nonzero_counterexample": True},
        "localization_controls": [localization_class(q) for q in
            ((1,0,1), (-1,2), (2,), (2,-1), (12,5,3), (0,1), (0,0,2,1))],
        "coefficient_checks": [exact_coefficient_check(q, e, 25, (3,-2,7))
            for q in ((1,0,1), (-1,2), (2,-1), (12,5,3)) for e in (0,1,3)],
        "growth_falsifiers": [superlinear_falsifier(q, e, p)
            for q,p in (((2,-1),2), ((12,5,3),2), ((12,5,3),3)) for e in (0,1,8,64)],
        "infinite_coefficient_family_controls": [unit_denominator_family_check(s, 33)
            for s in (1,4,17,32)],
        "koszul_tail_controls": [koszul_nilpotent_tail_check(a, a+3) for a in (1,2,7,33)],
        "guards": ["B=Z[t,(1+t)^-1] and solid B-module receiver fixed",
                   "source compact tensor lemma only for uniformly right-bounded products",
                   "compactness need not be dualizability",
                   "all-object reduction uses dualizable B/t^a, not arbitrary compact exchange",
                   "E-local limit closure uses idempotent-reflector universal property",
                   "nonzero q in Z[t]; ordinary localizations are flat",
                   "global sections never used to certify object equivalence"],
        "E_tensor_arbitrary_module_is_ordinary_t_completion": False,
        "Gamma_conservative_asserted": False,
        "discrete_completion_solid_object_identified": False,
        "unrestricted_tensor_limit_exchange": False,
        "native_solid_category_evaluator": False,
        "hard_benchmark_discharged": False,
        "lean_verified": False,
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
