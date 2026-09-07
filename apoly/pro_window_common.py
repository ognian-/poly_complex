"""Parameterized coefficient/window laboratory for Works 1897--1904."""

from __future__ import annotations

from fractions import Fraction

P = 3


def modulus(precision: int) -> int:
    if precision < 1:
        raise ValueError("precision must be positive")
    return P ** precision


def reduce_coeff(vector, precision: int):
    m = modulus(precision)
    return tuple(value % m for value in vector)


def tau(vector, precision: int):
    if len(vector) % P:
        raise ValueError("window rank must be divisible by three")
    m = modulus(precision)
    return tuple(vector[P * i] % m for i in range(len(vector) // P))


def phi(vector, precision: int):
    m = modulus(precision)
    out = [0] * (P * len(vector))
    for i, value in enumerate(vector):
        out[P * i] = value % m
    return tuple(out)


def residual(vector, precision: int):
    m = modulus(precision)
    return tuple(value % m for i, value in enumerate(vector) if i % P)


def lift(lower, remainder, precision: int):
    if len(remainder) != 2 * len(lower):
        raise ValueError("wrong residual size")
    m = modulus(precision)
    out, cursor = [], 0
    for value in lower:
        out.append(value % m)
        out.extend((remainder[cursor] % m, remainder[cursor + 1] % m))
        cursor += 2
    return tuple(out)


def pairing(left, right, precision: int):
    if len(left) != len(right):
        raise ValueError("pairing ranks differ")
    return sum(a * b for a, b in zip(left, right)) % modulus(precision)


def dual_coefficient_inclusion(vector, precision: int):
    """Dual of reduction A_{r+1}->A_r: multiply character labels by 3."""
    return tuple((P * value) % modulus(precision + 1) for value in vector)


def deterministic_vector(precision: int, depth: int, seed: int = 1):
    m = modulus(precision)
    return tuple((seed * 7 + i * 11 + seed * i * 5 + i * i) % m for i in range(P ** depth))


def point_window(point: dict[tuple[int, int], int], precision: int, depth: int):
    """Decode a finitely supported residual-coordinate pro-point."""
    current = (point.get((0, 0), 0) % modulus(precision),)
    for scale in range(1, depth + 1):
        remainder = tuple(
            point.get((scale, position), 0) % modulus(precision)
            for position in range(2 * P ** (scale - 1))
        )
        current = lift(current, remainder, precision)
    return current


def diagonal_projection(point, depth: int):
    return point_window(point, depth, depth)


def prefix_distance(left, right, max_depth: int):
    for depth in range(1, max_depth + 1):
        if diagonal_projection(left, depth) != diagonal_projection(right, depth):
            return Fraction(1, P ** depth)
    return Fraction(0)


def truncate_point(point: dict[tuple[int, int], int], budget: int):
    m = modulus(budget)
    return {
        node: value % m
        for node, value in point.items()
        if node[0] <= budget and value % m
    }


def sample_point(seed: int, max_scale: int = 7):
    point = {(0, 0): 13 * seed + 1}
    for scale in range(1, max_scale + 1):
        for position in range(2 * P ** (scale - 1)):
            value = (seed + 3 * scale + 5 * position + seed * position) * (1 + 3 ** ((seed + position) % 3))
            if value:
                point[(scale, position)] = value
    return point

