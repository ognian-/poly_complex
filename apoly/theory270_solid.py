"""Exact finite shadows for Theory270's ordinary-input exchange proof.

This module does not construct solid objects or verify supplied mathematical
presentations. Infinite conclusions are the object-level proofs in the packet.
"""

from fractions import Fraction
import json
from math import isqrt


def scalar(value):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise ValueError("exact integer/Fraction coefficient required")
    return Fraction(value)


def matrix(value):
    if not isinstance(value, (tuple, list)) or not value:
        raise ValueError("nonempty square matrix required")
    n = len(value)
    if any(not isinstance(row, (tuple, list)) or len(row) != n for row in value):
        raise ValueError("nonempty square matrix required")
    return tuple(tuple(scalar(x) for x in row) for row in value)


def vector(value, n):
    if not isinstance(value, (tuple, list)) or len(value) != n:
        raise ValueError("vector shape mismatch")
    return tuple(scalar(x) for x in value)


def action(a, v):
    a = matrix(a)
    v = vector(v, len(a))
    return tuple(sum(x*y for x, y in zip(row, v)) for row in a)


def polynomial_vectors(coefficients, n):
    if not isinstance(coefficients, (tuple, list)):
        raise ValueError("coefficient sequence required")
    return tuple(vector(v, n) for v in coefficients)


def delta(a, coefficients):
    """t tensor v - 1 tensor A(v), retaining the full top coefficient."""
    a = matrix(a)
    n = len(a)
    coefficients = polynomial_vectors(coefficients, n)
    result = [[Fraction(0) for _ in range(n)] for _ in range(len(coefficients)+1)]
    for j, v in enumerate(coefficients):
        av = action(a, v)
        for k in range(n):
            result[j][k] -= av[k]
            result[j+1][k] += v[k]
    return tuple(tuple(row) for row in result)


def epsilon(a, coefficients):
    """Evaluate a polynomial vector using the supplied t-action A."""
    a = matrix(a)
    coefficients = polynomial_vectors(coefficients, len(a))
    out = (Fraction(0),)*len(a)
    for v in reversed(coefficients):
        av = action(a, out)
        out = tuple(x+y for x, y in zip(v, av))
    return out


def divide_induced(a, coefficients):
    """Exact formula x = constant(epsilon x) + delta(quotient)."""
    a = matrix(a)
    coefficients = polynomial_vectors(coefficients, len(a))
    if not coefficients:
        raise ValueError("at least the constant coefficient is required")
    tail = (Fraction(0),)*len(a)
    quotient = []
    for j in range(len(coefficients)-1, 0, -1):
        at = action(a, tail)
        tail = tuple(x+y for x, y in zip(coefficients[j], at))
        quotient.append(tail)
    quotient.reverse()
    return tuple(quotient), epsilon(a, coefficients)


def overlap_degrees(degree, lower=-1, upper=1):
    for value in (degree, lower, upper):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError("integer cohomological bounds required")
    if lower > upper:
        raise ValueError("reversed interval")
    # H^degree(Z_q[-q]) can survive exactly when lower <= degree-q <= upper.
    return tuple(range(degree-upper, degree-lower+1))


def polynomial_multiply(a, b):
    a = tuple(scalar(x) for x in a)
    b = tuple(scalar(x) for x in b)
    if not a or not b:
        raise ValueError("nonempty polynomial coefficient lists required")
    out = [Fraction(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return tuple(out)


def koszul_shadow(p):
    if isinstance(p, bool) or not isinstance(p, int) or p < 2:
        raise ValueError("prime integer required")
    if any(p % k == 0 for k in range(2, isqrt(p)+1)):
        raise ValueError("prime integer required")
    first = polynomial_multiply((p,), (0, -1))
    second = polynomial_multiply((0, 1), (p,))
    composition = tuple(x+y for x, y in zip(first, second))
    return {
        "prime": p,
        "koszul_composition_zero": all(x == 0 for x in composition),
        "unit_residue_mod_p_and_t": 1 % p,
        "one_plus_t_residue": 1 % p,
        "nonformal_claim_authority": "Section 6 regular-sequence and Ext^2 proof",
        "native_solid_object_evaluated": False,
    }


def exchange_guard(family, uniform_depth=None):
    """Select a proved scope, not infer it from a finite sample or label.

    The returned hypotheses must be supplied/adjudicated by a human receiver;
    this function never constructs or validates a solid presentation.
    """
    if family not in ("ordinary_derived", "uniform_finite_envelope"):
        return {"decision": "abstain", "automatic_promotions": 0,
                "reason": "outside the closed proved presentation families"}
    if family == "uniform_finite_envelope":
        if isinstance(uniform_depth, bool) or not isinstance(uniform_depth, int) or uniform_depth < 0:
            return {"decision": "abstain", "automatic_promotions": 0,
                    "reason": "one finite depth valid at every index is required"}
    return {
        "decision": "conditional proof applies, not automatic certification",
        "family": family,
        "uniform_depth": uniform_depth if family == "uniform_finite_envelope" else None,
        "outer_defect": "zero under the supplied presentation hypotheses",
        "completion_defect": "not decided; D(limit) = Rlim D(stages)",
        "presentation_verified_by_code": False,
        "automatic_promotions": 0,
    }


def build():
    checks = []
    for a in (((0,),), ((1,),), ((0, 1), (0, 0)), ((2, -3), (1, 4))):
        a = matrix(a)
        n = len(a)
        coefficients = tuple(tuple(Fraction((j+1)*(k+2)-3) for k in range(n))
                             for j in range(7))
        quotient, residue = divide_induced(a, coefficients)
        reconstruction = list(delta(a, quotient))
        reconstruction[0] = tuple(x+y for x, y in zip(reconstruction[0], residue))
        checks.append({
            "rank": n,
            "degree": len(coefficients)-1,
            "epsilon_delta_zero": all(x == 0 for x in epsilon(a, delta(a, coefficients))),
            "exact_remainder_reconstruction": tuple(reconstruction) == coefficients,
            "leading_coefficient_retained": delta(a, coefficients)[-1] == coefficients[-1],
            "finite_checks_prove_infinite_theorem": False,
        })
    return {
        "schema": "Theory270SolidFiniteShadows-v1",
        "induced_module_controls": checks,
        "koszul_controls": [koszul_shadow(p) for p in (2, 3, 5, 7)],
        "finite_degree_overlap": [
            {"observed_degree": r, "contributing_q": overlap_degrees(r)}
            for r in (-1000, -1, 0, 1, 1000)
        ],
        "ordinary_input_guard": exchange_guard("ordinary_derived"),
        "product_and_nested_limit_guard": exchange_guard("uniform_finite_envelope", 3),
        "missing_uniform_bound_hostile": exchange_guard("uniform_finite_envelope"),
        "arbitrary_solid_hostile": exchange_guard("arbitrary_solid"),
        "nonzero_outer_defect_constructed": False,
        "native_solid_category_evaluator": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
