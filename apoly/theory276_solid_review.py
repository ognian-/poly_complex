"""Independent finite companion; does not import the Theory276 author code.

Uses polynomial exact division to reconstruct the chain homotopies rather
than the author's geometric-sum implementation. Native/infinite claims are
reviewed mathematically in theory276-solid-review.md, not by this script.
"""

from fractions import Fraction
from math import gcd
import json


def trim(poly):
    poly = list(poly)
    while poly and not poly[-1]:
        poly.pop()
    return poly


def add(left, right):
    result = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        result[i] += value
    for i, value in enumerate(right):
        result[i] += value
    return trim(result)


def scale(poly, value):
    return trim([value * coefficient for coefficient in poly])


def mul(left, right):
    result = [0] * max(0, len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return trim(result)


def compose(poly, argument):
    result = []
    for coefficient in reversed(poly):
        result = add(mul(result, argument), [coefficient])
    return result


def integral_exact_quotient(poly, divisor):
    remainder = list(map(Fraction, trim(poly)))
    divisor = list(map(Fraction, divisor))
    result = [Fraction(0)] * max(0, len(remainder) - len(divisor) + 1)
    while len(remainder) >= len(divisor):
        n = len(remainder) - len(divisor)
        value = remainder[-1] / divisor[-1]
        result[n] = value
        remainder = add(remainder, [0] * n + scale(divisor, -value))
    assert not remainder
    assert all(value.denominator == 1 for value in result)
    return trim([int(value) for value in result])


def run():
    checks = 0
    pairs = [(-5, 6), (5, 6), (3, 2), (7, 30), (-13, 12), (1, 2), (11, 15)]
    for a, b in pairs:
        assert gcd(a, b) == 1
        r = pow(a, -1, b)
        s = (1 - r * a) // b
        assert r * a + s * b == 1
        for differential in ([a, -b], [1, -b]):
            argument = add([0, 1], scale(differential, s))
            for degree in range(14):
                monomial = [0] * degree + [1]
                defect = add(compose(monomial, argument), scale(monomial, -1))
                homotopy = integral_exact_quotient(defect, differential)
                d_monomial = mul(differential, monomial)
                homotopy_d = integral_exact_quotient(
                    add(compose(d_monomial, argument), scale(d_monomial, -1)),
                    differential,
                )
                assert homotopy_d == add(
                    scale(compose(monomial, argument), a * r), scale(monomial, -1)
                )
                assert mul(differential, homotopy) == defect
                checks += 2
        sequence = [(-1) ** n * (n * n + 3 * n + 1) for n in range(16)]
        forcing = [a * sequence[n] - b * sequence[n + 1] for n in range(15)]
        for n in range(16):
            numerator = a**n * sequence[0] - sum(
                a ** (n - 1 - i) * b**i * forcing[i] for i in range(n)
            )
            assert numerator % b**n == 0
            assert numerator // b**n == sequence[n]
            checks += 1
    for n in range(1, 7):
        modulus, p, q = 6**n, 2**n, 3**n
        e2 = (q * pow(q, -1, p)) % modulus
        assert e2 % p == 1 and e2 % q == 0
        checks += 1
    return {
        "schema": "Theory276SolidIndependentReviewCheck-v1",
        "independent_exact_checks": checks,
        "signed_nonunit_pairs": len(pairs),
        "all_passed": True,
        "imports_author_code": False,
        "native_category_executed": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
