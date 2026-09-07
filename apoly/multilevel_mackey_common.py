"""Exact finite helpers for the multilevel cyclotomic Mackey campaign.

Elements of A2=(Z/m)[t,u]/(t^2+t+1,u^3-t) use the ordered basis
1,t,u,tu,u^2,tu^2.  The module intentionally has no dependency on any
earlier campaign helper, so later clean-room code can reimplement it.
"""

from __future__ import annotations

from collections import Counter
from itertools import permutations, product
from typing import Iterable


Elem = tuple[int, int, int, int, int, int]
A1Elem = tuple[int, int]

E = (0,)
C2 = (0, 3)
C3 = (0, 2, 4)
C6 = (0, 1, 2, 3, 4, 5)


def zero() -> Elem:
    return (0, 0, 0, 0, 0, 0)


def one(modulus: int) -> Elem:
    return (1 % modulus, 0, 0, 0, 0, 0)


def monomial(t_power: int, u_power: int, modulus: int) -> Elem:
    """Reduce t^t_power u^u_power using u^3=t and t^3=1."""
    t_power += u_power // 3
    u_power %= 3
    t_power %= 3
    out = [0] * 6
    if t_power == 0:
        out[2 * u_power] = 1
    elif t_power == 1:
        out[2 * u_power + 1] = 1
    else:  # t^2=-1-t
        out[2 * u_power] = -1
        out[2 * u_power + 1] = -1
    return tuple(value % modulus for value in out)  # type: ignore[return-value]


def add(x: Elem, y: Elem, modulus: int) -> Elem:
    return tuple((a + b) % modulus for a, b in zip(x, y))  # type: ignore[return-value]


def neg(x: Elem, modulus: int) -> Elem:
    return tuple((-a) % modulus for a in x)  # type: ignore[return-value]


def sub(x: Elem, y: Elem, modulus: int) -> Elem:
    return add(x, neg(y, modulus), modulus)


def scale(scalar: int, x: Elem, modulus: int) -> Elem:
    return tuple((scalar * a) % modulus for a in x)  # type: ignore[return-value]


def mul(x: Elem, y: Elem, modulus: int) -> Elem:
    out = zero()
    for j in range(3):
        for i in range(2):
            left = x[2 * j + i]
            if not left:
                continue
            for ell in range(3):
                for k in range(2):
                    right = y[2 * ell + k]
                    if right:
                        out = add(
                            out,
                            scale(left * right, monomial(i + k, j + ell, modulus), modulus),
                            modulus,
                        )
    return out


def power(x: Elem, exponent: int, modulus: int) -> Elem:
    assert exponent >= 0
    result = one(modulus)
    base = x
    while exponent:
        if exponent & 1:
            result = mul(result, base, modulus)
        base = mul(base, base, modulus)
        exponent //= 2
    return result


def embed_a0(value: int, modulus: int) -> Elem:
    return (value % modulus, 0, 0, 0, 0, 0)


def embed_a1(value: A1Elem, modulus: int) -> Elem:
    return (value[0] % modulus, value[1] % modulus, 0, 0, 0, 0)


def is_a1(x: Elem) -> bool:
    return x[2:] == (0, 0, 0, 0)


def as_a1(x: Elem) -> A1Elem:
    assert is_a1(x)
    return x[0], x[1]


def a1_add(x: A1Elem, y: A1Elem, modulus: int) -> A1Elem:
    return ((x[0] + y[0]) % modulus, (x[1] + y[1]) % modulus)


def a1_neg(x: A1Elem, modulus: int) -> A1Elem:
    return (-x[0] % modulus, -x[1] % modulus)


def a1_mul(x: A1Elem, y: A1Elem, modulus: int) -> A1Elem:
    a, b = x
    c, d = y
    return ((a * c - b * d) % modulus, (a * d + b * c - b * d) % modulus)


def a1_power(x: A1Elem, exponent: int, modulus: int) -> A1Elem:
    result = (1 % modulus, 0)
    base = x
    while exponent:
        if exponent & 1:
            result = a1_mul(result, base, modulus)
        base = a1_mul(base, base, modulus)
        exponent //= 2
    return result


def a1_conjugate(x: A1Elem, modulus: int) -> A1Elem:
    return ((x[0] - x[1]) % modulus, (-x[1]) % modulus)


def trace10(x: A1Elem, modulus: int) -> int:
    return (2 * x[0] - x[1]) % modulus


def norm10(x: A1Elem, modulus: int) -> int:
    return (x[0] * x[0] - x[0] * x[1] + x[1] * x[1]) % modulus


def gamma(x: Elem, exponent: int, modulus: int) -> Elem:
    """Action u -> u^(2^exponent), where 2 generates (Z/9)^x."""
    multiplier = pow(2, exponent % 6, 9)
    out = zero()
    for j in range(3):
        for i in range(2):
            coefficient = x[2 * j + i]
            if coefficient:
                total_u_power = ((3 * i + j) * multiplier) % 9
                out = add(
                    out,
                    scale(coefficient, monomial(0, total_u_power, modulus), modulus),
                    modulus,
                )
    return out


def orbit_sum(x: Elem, exponents: Iterable[int], modulus: int) -> Elem:
    result = zero()
    for exponent in exponents:
        result = add(result, gamma(x, exponent, modulus), modulus)
    return result


def orbit_product(x: Elem, exponents: Iterable[int], modulus: int) -> Elem:
    result = one(modulus)
    for exponent in exponents:
        result = mul(result, gamma(x, exponent, modulus), modulus)
    return result


def trace21(x: Elem, modulus: int) -> A1Elem:
    result = orbit_sum(x, C3, modulus)
    return as_a1(result)


def norm21(x: Elem, modulus: int) -> A1Elem:
    result = orbit_product(x, C3, modulus)
    return as_a1(result)


def trace20(x: Elem, modulus: int) -> int:
    return trace10(trace21(x, modulus), modulus)


def norm20(x: Elem, modulus: int) -> int:
    return norm10(norm21(x, modulus), modulus)


def a1_det3(matrix: tuple[tuple[A1Elem, ...], ...], modulus: int) -> A1Elem:
    result = (0, 0)
    for j in range(3):
        positive = a1_mul(matrix[0][j], a1_mul(matrix[1][(j + 1) % 3], matrix[2][(j + 2) % 3], modulus), modulus)
        negative = a1_mul(matrix[0][j], a1_mul(matrix[1][(j + 2) % 3], matrix[2][(j + 1) % 3], modulus), modulus)
        result = a1_add(result, positive, modulus)
        result = a1_add(result, a1_neg(negative, modulus), modulus)
    return result


def multiplication_matrix21(x: Elem, modulus: int):
    columns = []
    for j in range(3):
        product_value = mul(x, monomial(0, j, modulus), modulus)
        columns.append(tuple((product_value[2 * row], product_value[2 * row + 1]) for row in range(3)))
    return tuple(tuple(columns[column][row] for column in range(3)) for row in range(3))


def matrix_trace21(x: Elem, modulus: int) -> A1Elem:
    matrix = multiplication_matrix21(x, modulus)
    return a1_add(a1_add(matrix[0][0], matrix[1][1], modulus), matrix[2][2], modulus)


def matrix_norm21(x: Elem, modulus: int) -> A1Elem:
    return a1_det3(multiplication_matrix21(x, modulus), modulus)


def fixed_by(x: Elem, subgroup: tuple[int, ...], modulus: int) -> bool:
    return all(gamma(x, exponent, modulus) == x for exponent in subgroup)


def coset_representatives(smaller: tuple[int, ...], larger: tuple[int, ...]):
    assert set(smaller) <= set(larger)
    seen: set[int] = set()
    representatives = []
    for candidate in larger:
        if candidate in seen:
            continue
        representatives.append(candidate)
        seen.update((candidate + h) % 6 for h in smaller)
    return tuple(representatives)


def transfer(x: Elem, smaller: tuple[int, ...], larger: tuple[int, ...], modulus: int) -> Elem:
    assert fixed_by(x, smaller, modulus)
    return orbit_sum(x, coset_representatives(smaller, larger), modulus)


def multiplicative_norm(x: Elem, smaller: tuple[int, ...], larger: tuple[int, ...], modulus: int) -> Elem:
    assert fixed_by(x, smaller, modulus)
    return orbit_product(x, coset_representatives(smaller, larger), modulus)


def double_coset_representatives(left: tuple[int, ...], right: tuple[int, ...], group=C6):
    seen: set[int] = set()
    representatives = []
    for candidate in group:
        if candidate in seen:
            continue
        representatives.append(candidate)
        seen.update((k + candidate + h) % 6 for k in left for h in right)
    return tuple(representatives)


def mackey_additive_rhs(x: Elem, source: tuple[int, ...], receiver: tuple[int, ...], modulus: int) -> Elem:
    intersection = tuple(value for value in source if value in receiver)
    result = zero()
    for representative in double_coset_representatives(receiver, source):
        result = add(
            result,
            transfer(gamma(x, representative, modulus), intersection, receiver, modulus),
            modulus,
        )
    return result


def c3_norm_sum_rhs(x: Elem, y: Elem, modulus: int) -> Elem:
    mixed_xxy = mul(mul(x, gamma(x, 2, modulus), modulus), gamma(y, 4, modulus), modulus)
    mixed_xyy = mul(mul(x, gamma(y, 2, modulus), modulus), gamma(y, 4, modulus), modulus)
    return add(
        add(orbit_product(x, C3, modulus), orbit_product(y, C3, modulus), modulus),
        add(orbit_sum(mixed_xxy, C3, modulus), orbit_sum(mixed_xyy, C3, modulus), modulus),
        modulus,
    )


def reduce_coefficients(x: Elem, modulus: int) -> Elem:
    return tuple(value % modulus for value in x)  # type: ignore[return-value]


def elements(modulus: int):
    return tuple(product(range(modulus), repeat=6))


def a1_elements(modulus: int):
    return tuple(product(range(modulus), repeat=2))


def deterministic_panel(modulus: int = 27) -> tuple[Elem, ...]:
    raw = (
        (0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0),
        (0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0),
        (1, 2, 3, 4, 5, 6), (26, 7, 11, 13, 17, 19),
        (3, 9, 1, 8, 2, 5), (4, 0, 12, 1, 15, 2),
    )
    return tuple(reduce_coefficients(x, modulus) for x in raw)


def action_difference_matrix(exponent: int, modulus: int):
    columns = []
    for j in range(3):
        for i in range(2):
            basis = monomial(i, j, modulus)
            columns.append(sub(gamma(basis, exponent, modulus), basis, modulus))
    return tuple(tuple(columns[column][row] for column in range(6)) for row in range(6))


def modular_kernel_count(matrix, modulus: int) -> int:
    """Meet-in-the-middle kernel count for a 6-by-6 modular matrix."""
    def half_sums(columns):
        counts = Counter()
        for values in product(range(modulus), repeat=len(columns)):
            image = tuple(
                sum(matrix[row][column] * values[index]
                    for index, column in enumerate(columns)) % modulus
                for row in range(6)
            )
            counts[image] += 1
        return counts

    left = half_sums(range(3))
    right = half_sums(range(3, 6))
    return sum(
        multiplicity * right[tuple((-entry) % modulus for entry in image)]
        for image, multiplicity in left.items()
    )


def multiplication_matrix20(x: Elem, modulus: int):
    columns = [
        mul(x, monomial(i, j, modulus), modulus)
        for j in range(3) for i in range(2)
    ]
    return tuple(tuple(columns[column][row] for column in range(6)) for row in range(6))


def permutation_sign(order) -> int:
    inversions = sum(
        order[i] > order[j]
        for i in range(len(order)) for j in range(i + 1, len(order))
    )
    return -1 if inversions % 2 else 1


def determinant_mod(matrix, modulus: int) -> int:
    size = len(matrix)
    return sum(
        permutation_sign(order)
        * __import__("math").prod(matrix[row][order[row]] for row in range(size))
        for order in permutations(range(size))
    ) % modulus


def matrix_trace20(x: Elem, modulus: int) -> int:
    matrix = multiplication_matrix20(x, modulus)
    return sum(matrix[i][i] for i in range(6)) % modulus


def matrix_norm20(x: Elem, modulus: int) -> int:
    return determinant_mod(multiplication_matrix20(x, modulus), modulus)
