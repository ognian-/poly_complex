"""Independent exact polynomial/counting checks, never a native geometry engine.

Uses only the Python standard library. The fixed variable ring is a sparse
multivariate polynomial ring over Q; the Mellin specialization explicitly
reduces i^2=-1. No numerical integral or Chow equivalence is evaluated.
"""

from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VARIABLES = ("x", "c", "d", "g", "p", "i", "h", "a", "b", "v")
ZERO_EXPONENT = (0,) * len(VARIABLES)


def constant(value):
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise ValueError("exact integer or Fraction coefficient required")
    coefficient = Fraction(value)
    return {ZERO_EXPONENT: coefficient} if coefficient else {}


def variable(name):
    if name not in VARIABLES:
        raise ValueError("unknown formal variable")
    exponents = list(ZERO_EXPONENT)
    exponents[VARIABLES.index(name)] = 1
    return {tuple(exponents): Fraction(1)}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, Fraction(0)) + coefficient
    return {exponent: coefficient for exponent, coefficient in result.items()
            if coefficient}


def scale(coefficient, polynomial):
    scalar = constant(coefficient).get(ZERO_EXPONENT, Fraction(0))
    return {exponent: scalar * value for exponent, value in polynomial.items()
            if scalar * value}


def subtract(left, right):
    return add(left, scale(-1, right))


def multiply(left, right):
    result = {}
    for left_exp, left_coefficient in left.items():
        for right_exp, right_coefficient in right.items():
            exponent = tuple(a + b for a, b in zip(left_exp, right_exp))
            result[exponent] = result.get(exponent, Fraction(0)) + (
                left_coefficient * right_coefficient)
    return {exponent: coefficient for exponent, coefficient in result.items()
            if coefficient}


def power(polynomial, exponent):
    if type(exponent) is not int or exponent < 0:
        raise ValueError("nonnegative integer polynomial exponent required")
    result = constant(1)
    for _ in range(exponent):
        result = multiply(result, polynomial)
    return result


def gaussian_reduce(polynomial):
    """Canonical reduction in Q[other variables,i]/(i^2+1)."""
    index = VARIABLES.index("i")
    result = {}
    for exponent, coefficient in polynomial.items():
        quotient, remainder = divmod(exponent[index], 2)
        reduced = list(exponent)
        reduced[index] = remainder
        reduced = tuple(reduced)
        result[reduced] = result.get(reduced, Fraction(0)) + (
            coefficient * (-1) ** quotient)
    return {exponent: coefficient for exponent, coefficient in result.items()
            if coefficient}


def evaluate(polynomial, values):
    for value in values.values():
        constant(value)  # Reject floats and bools rather than silently rounding.
    result = Fraction(0)
    for exponent, coefficient in polynomial.items():
        term = coefficient
        for name, degree in zip(VARIABLES, exponent):
            if degree:
                if name not in values:
                    raise ValueError("missing value for " + name)
                term *= values[name] ** degree
        result += term
    return result


def endpoint_residuals():
    """Clear denominators in the two substitutions; x denotes u^4 here."""
    x, one = variable("x"), constant(1)
    first_denominator = power(subtract(x, one), 2)
    second_denominator = power(add(x, one), 2)
    numerator = power(subtract(one, power(x, 2)), 2)
    first = add(scale(-1, numerator),
                scale(4, multiply(x, first_denominator)),
                power(first_denominator, 2))
    second = add(scale(-1, numerator),
                 scale(-4, multiply(x, second_denominator)),
                 power(second_denominator, 2))
    return {"first_block": first, "second_block": second}


def quotient_vertex_discrepancy():
    a, c, v = (variable(name) for name in ("a", "c", "v"))
    equation = add(scale(Fraction(1, 4), power(add(constant(1), v), 2)),
                   scale(-1, power(a, 8)), power(c, 8))
    return evaluate(equation, {"a": 0, "c": 0, "v": 0})


def double_cover_genus(base_genus, simple_zeros, simple_poles):
    """Riemann-Hurwitz arithmetic assuming an actual connected double cover."""
    if any(type(n) is not int or n < 0
           for n in (base_genus, simple_zeros, simple_poles)):
        raise ValueError("nonnegative integer geometric inputs required")
    branch_count = simple_zeros + simple_poles
    if branch_count % 2:
        raise ValueError("odd branch count cannot give an integral genus")
    genus = 2 * base_genus - 1 + branch_count // 2
    if genus < 0:
        raise ValueError("inputs give a negative genus")
    return genus


def signed_surface_terms():
    """Formal labels and coefficients, conditional on the geometric proof."""
    return tuple({"label": (block, root, epsilon, sign),
                  "coefficient": Fraction(sign, 2)}
                 for block in ("first", "second")
                 for root in range(4)
                 for epsilon in (-1, 1)
                 for sign in (-1, 1))


def quadratic(coeff_a, coeff_b, coeff_c, argument):
    return add(multiply(coeff_a, power(argument, 2)),
               multiply(coeff_b, argument), coeff_c)


def quadratic_difference_residuals():
    a, b, c, x, h = (variable(name) for name in ("a", "b", "c", "x", "h"))
    plus = quadratic(a, b, c, add(x, h))
    center = quadratic(a, b, c, x)
    minus = quadratic(a, b, c, subtract(x, h))
    first_expected = add(scale(4, multiply(multiply(a, x), h)),
                         scale(2, multiply(b, h)))
    central_expected = scale(2, multiply(a, power(h, 2)))
    return {
        "first": subtract(subtract(plus, minus), first_expected),
        "central": subtract(add(plus, scale(-2, center), minus), central_expected),
    }


def mellin_three_sheet_residuals():
    x, c, d, g, p, imaginary = (variable(name) for name in ("x", "c", "d", "g", "p", "i"))
    step = scale(2, multiply(p, imaginary))

    def response(argument):
        return scale(Fraction(1, 2), multiply(g, add(power(add(argument, c), 2), d)))

    plus, center, minus = response(add(x, step)), response(x), response(subtract(x, step))
    first_expected = scale(4, multiply(multiply(multiply(p, imaginary), g), add(x, c)))
    central_expected = scale(-4, multiply(power(p, 2), g))
    return {
        "first": gaussian_reduce(subtract(subtract(plus, minus), first_expected)),
        "central": gaussian_reduce(subtract(add(plus, scale(-2, center), minus), central_expected)),
        "expected_first": first_expected,
        "expected_central": central_expected,
    }


def build():
    endpoints = endpoint_residuals()
    generic = quadratic_difference_residuals()
    mellin = mellin_three_sheet_residuals()
    assert all(not residual for residual in endpoints.values())
    assert all(not residual for residual in generic.values())
    assert not mellin["first"] and not mellin["central"]
    assert quotient_vertex_discrepancy() == Fraction(1, 4)
    genus = double_cover_genus(3, 4, 4)
    assert genus == 9
    terms = signed_surface_terms()
    assert len({term["label"] for term in terms}) == len(terms) == 32
    pins = {name: sha256((ROOT / name).read_bytes()).hexdigest()
            for name in ("theory272-hodge.md", "theory272-mellin.md",
                         "apoly/theory272_geometry.py", "apoly/test_theory272_geometry.py")}
    return {
        "schema": "Theory272GeometryValidation-v1",
        "baseline_commit": "a436032b688980c514780ae6f0e5e21968ab7c75",
        "role": "independent exact finite checker",
        "backend": "Python standard-library sparse polynomial coefficient arithmetic over Q",
        "pins": pins,
        "endpoint_substitution_residuals": {name: "zero polynomial" for name in endpoints},
        "quotient_vertex_discrepancy": "1/4",
        "riemann_hurwitz": {"base_genus": 3, "simple_zero_points": 4,
                            "simple_pole_points": 4, "cover_degree": 2,
                            "resulting_genus": genus,
                            "connected_cover_and_branch_divisor_are_proved_by_code": False},
        "signed_surface_count": {"positive": 16, "negative": 16,
                                 "positive_coefficient": "1/2", "negative_coefficient": "-1/2",
                                 "distinct_formal_labels": 32,
                                 "independent_Chow_classes_inferred": False,
                                 "geometric_multiplicity_proved_by_code": False},
        "generic_quadratic": {"first": "4*a*x*h+2*b*h", "central": "2*a*h^2",
                              "residuals": "zero polynomials"},
        "three_sheet_specialization": {"polynomial": "g/2*((x+c)^2+d)", "step": "2*p*i",
                                       "relation": "i^2=-1", "first": "4*p*i*g*(x+c)",
                                       "central": "-4*p^2*g", "residuals": "zero polynomials"},
        "authority": "exact finite identities and arithmetic; analytic and geometric arguments remain separate",
        "analytic_integral_evaluated": False,
        "Abel_convergence_proved_by_code": False,
        "Gamma_nonvanishing_proved_by_code": False,
        "Chow_equivalence_evaluated": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2, sort_keys=True))
