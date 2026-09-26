"""Exact finite shadows of the coprime arithmetic recurrence family.

No solid-category execution, arbitrary formal-series solver, infinite-rank
test, or automatic promotion is implemented. The all-index native arguments
are in theory276-solid.md. A whole receipt is one mathematical family.
"""

from __future__ import annotations

from fractions import Fraction
import json
from math import gcd, isqrt

Poly = tuple[int, ...]


def exact_int(value: int) -> None:
    if type(value) is not int:
        raise TypeError("Expected an exact integer, not a bool or approximation")


def parameters(a: int, b: int) -> None:
    exact_int(a)
    exact_int(b)
    if b < 2 or gcd(a, b) != 1:
        raise ValueError("Require b >= 2 and coprime integer a,b")


def bezout(a: int, b: int) -> tuple[int, int]:
    parameters(a, b)
    old_r, r, old_s, s, old_t, t = abs(a), b, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return (old_s if a > 0 else -old_s), old_t


def poly(values: tuple[int, ...]) -> Poly:
    for value in values:
        exact_int(value)
    data = list(values)
    while data and data[-1] == 0:
        data.pop()
    return tuple(data)


def add(p: Poly, q: Poly) -> Poly:
    p, q = poly(p), poly(q)
    return poly(tuple((p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
                      for i in range(max(len(p), len(q)))))


def scale(p: Poly, scalar: int) -> Poly:
    exact_int(scalar)
    return poly(tuple(scalar * x for x in poly(p)))


def multiply(p: Poly, q: Poly) -> Poly:
    p, q = poly(p), poly(q)
    if not p or not q:
        return ()
    answer = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            answer[i + j] += x * y
    return poly(tuple(answer))


def power(p: Poly, exponent: int) -> Poly:
    exact_int(exponent)
    if exponent < 0:
        raise ValueError("Polynomial power requires a nonnegative exponent")
    answer = (1,)
    for _ in range(exponent):
        answer = multiply(answer, p)
    return answer


def substitute(p: Poly, q: Poly) -> Poly:
    answer: Poly = ()
    for coefficient in reversed(poly(p)):
        answer = add(multiply(answer, q), (coefficient,))
    return answer


def homotopy(p: Poly, difference: Poly, coefficient: int) -> Poly:
    """Return h(f) where f(z+c*d)-f(z)=d*h(f), by an integral formula."""
    z, changed = (0, 1), add((0, 1), scale(difference, coefficient))
    answer: Poly = ()
    for n, value in enumerate(poly(p)):
        for j in range(n):
            term = multiply(power(changed, n - 1 - j), power(z, j))
            answer = add(answer, scale(term, coefficient * value))
    return answer


def resolution_certificate(a: int, b: int, sample: Poly) -> dict[str, bool]:
    """Finite chain-map/homotopy identities between two free resolutions.

    The all-degree proof uses these literal polynomial formulas, not a claim
    that finitely many samples prove exactness of an infinite resolution.
    """
    parameters(a, b)
    sample = poly(sample)
    r, s = bezout(a, b)
    d, standard = (a, -b), (1, -b)
    forward, backward = (0, a), (s, r)
    composite_ab = substitute(forward, backward)
    composite_standard = substitute(backward, forward)
    return {
        "bezout": r * a + s * b == 1,
        "forward_chain_map": substitute(multiply(d, sample), forward)
        == multiply(standard, scale(substitute(sample, forward), a)),
        "backward_chain_map": substitute(multiply(standard, sample), backward)
        == multiply(d, scale(substitute(sample, backward), r)),
        "ab_homotopy_degree_zero": multiply(d, homotopy(sample, d, s))
        == add(substitute(sample, composite_ab), scale(sample, -1)),
        "ab_homotopy_degree_one": homotopy(multiply(d, sample), d, s)
        == add(scale(substitute(sample, composite_ab), a * r), scale(sample, -1)),
        "standard_homotopy_degree_zero": multiply(standard, homotopy(sample, standard, s))
        == add(substitute(sample, composite_standard), scale(sample, -1)),
        "standard_homotopy_degree_one": homotopy(multiply(standard, sample), standard, s)
        == add(scale(substitute(sample, composite_standard), a * r), scale(sample, -1)),
    }


def reconstruct(a: int, b: int, initial: int, forcing: tuple[int, ...]) -> tuple[int, ...]:
    parameters(a, b)
    exact_int(initial)
    values = [initial]
    for y in forcing:
        exact_int(y)
        numerator = a * values[-1] - y
        if numerator % b:
            raise ValueError("The proposed integral recurrence fails exact divisibility")
        values.append(numerator // b)
    return tuple(values)


def weighted_residue(a: int, b: int, forcing: tuple[int, ...], precision: int) -> int:
    parameters(a, b)
    exact_int(precision)
    if precision < 1 or len(forcing) < precision:
        raise ValueError("Require positive precision and all corresponding forcing digits")
    for value in forcing:
        exact_int(value)
    modulus = b ** precision
    inverse = pow(a, -1, modulus)
    return sum(b ** n * pow(inverse, n + 1, modulus) * forcing[n]
               for n in range(precision)) % modulus


def recurrence_certificate(a: int, b: int, sequence: tuple[int, ...]) -> dict[str, bool]:
    parameters(a, b)
    for value in sequence:
        exact_int(value)
    if len(sequence) < 2:
        raise ValueError("Need at least one recurrence edge")
    n = len(sequence) - 1
    forcing = tuple(a * sequence[i] - b * sequence[i + 1] for i in range(n))
    weighted = sum((Fraction(b ** i, a ** (i + 1)) * forcing[i] for i in range(n)), Fraction())
    closed = tuple((a ** k * sequence[0]
                    - sum(a ** (k - 1 - i) * b ** i * forcing[i] for i in range(k)))
                   // b ** k for k in range(n + 1))
    return {
        "integral_reconstruction": reconstruct(a, b, sequence[0], forcing) == sequence,
        "closed_formula": closed == sequence,
        "exact_weighted_telescoping": weighted == sequence[0] - Fraction(b ** n, a ** n) * sequence[-1],
        "finite_b_adic_residue": weighted_residue(a, b, forcing, n) == sequence[0] % (b ** n),
    }


def prime(value: int) -> None:
    exact_int(value)
    if value < 2 or any(value % d == 0 for d in range(2, isqrt(value) + 1)):
        raise ValueError("Prime reduction requires an actual prime")


def reduction_certificate(a: int, b: int, ell: int, forcing: tuple[int, ...], initial: int = 0) -> dict[str, object]:
    parameters(a, b)
    prime(ell)
    exact_int(initial)
    for value in forcing:
        exact_int(value)
    if b % ell == 0:
        values = tuple(pow(a, -1, ell) * y % ell for y in forcing)
        return {
            "branch": "scalar_equivalence",
            "finite_identity": all((a * x - y) % ell == 0 for x, y in zip(values, forcing)),
            "expected_native_cofiber": "0",
        }
    values = [initial % ell]
    for y in forcing:
        values.append(pow(b, -1, ell) * (a * values[-1] - y) % ell)
    return {
        "branch": "degree_one_recurrence",
        "finite_identity": all((a * values[i] - b * values[i + 1] - y) % ell == 0
                               for i, y in enumerate(forcing)),
        "initial_recovery": values[0] == initial % ell,
        "expected_native_cofiber": "(R/ell)[1]",
    }


def crt_certificate(b: int, precision: int, residues: tuple[int, ...]) -> dict[str, bool]:
    exact_int(b)
    exact_int(precision)
    if b < 2 or precision < 1:
        raise ValueError("CRT needs b >= 2 and positive precision")
    factors, remaining, candidate = [], b, 2
    while candidate * candidate <= remaining:
        if remaining % candidate == 0:
            part = 1
            while remaining % candidate == 0:
                remaining //= candidate
                part *= candidate
            factors.append(part ** precision)
        candidate += 1
    if remaining > 1:
        factors.append(remaining ** precision)
    if len(residues) != len(factors):
        raise ValueError("One residue is required for each prime-power factor")
    for value in residues:
        exact_int(value)
    modulus = b ** precision
    idempotents = tuple((modulus // m) * pow(modulus // m, -1, m) % modulus for m in factors)
    glued = sum(e * value for e, value in zip(idempotents, residues)) % modulus
    return {
        "partition_of_one": sum(idempotents) % modulus == 1,
        "idempotents": all((e * e - e) % modulus == 0 for e in idempotents),
        "orthogonality": all(e * f % modulus == 0 for i, e in enumerate(idempotents)
                             for j, f in enumerate(idempotents) if i != j),
        "residue_recovery": all(glued % m == value % m for m, value in zip(factors, residues)),
    }


def slope_intertwiner_multiplier(a: int, b: int, c: int, d: int) -> Fraction:
    parameters(a, b)
    parameters(c, d)
    difference = Fraction(a, b) - Fraction(c, d)
    if not difference:
        raise ValueError("Equal slopes do not force equivariant maps to vanish")
    return 1 / difference


def receipt() -> dict[str, object]:
    families = ((1, 2), (3, 2), (-1, 3), (5, 6), (7, 12), (-5, 18))
    identities = 0
    sequence = tuple((-1) ** n * (n * n + 3) for n in range(10))
    for a, b in families:
        for sample in ((), (1,), (0, 1), (2, -3, 0, 1), (5, 2, -1, 7, 3)):
            checks = resolution_certificate(a, b, sample)
            assert all(checks.values()), checks
            identities += len(checks)
        checks = recurrence_certificate(a, b, sequence)
        assert all(checks.values()), checks
        identities += len(checks)
        for ell in (2, 3, 5, 7, 11):
            reduction = reduction_certificate(a, b, ell, (3, -5, 7, 0, 12), 4)
            assert reduction["finite_identity"]
            identities += 1
            if "initial_recovery" in reduction:
                assert reduction["initial_recovery"]
                identities += 1
    for b, residues in ((8, (5,)), (6, (2, 3)), (12, (7, -9)), (30, (2, 4, 7))):
        for precision in (1, 2, 4):
            checks = crt_certificate(b, precision, residues)
            assert all(checks.values()), checks
            identities += len(checks)
    assert slope_intertwiner_multiplier(1, 2, 3, 2) == -1
    identities += 1
    return {
        "schema": "Theory276SolidFiniteArithmetic-v1",
        "authority": "bounded exact integer/rational polynomial identities only",
        "parameter_examples": len(families),
        "resolution_examples": len(families) * 5,
        "recurrence_examples": len(families),
        "prime_reduction_examples": len(families) * 5,
        "CRT_examples": 12,
        "identities_checked": identities,
        "native_solid_category_evaluator": False,
        "formal_series_solver": False,
        "infinite_rank_decider": False,
        "finite_checks_prove_infinite_claims": False,
        "Lean_verified": False,
        "automatic_promotions": 0,
        "mathematical_family_count": 1,
        "all_index_proof": "theory276-solid.md",
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
