"""Finite orbit and chain helpers for Works 1881--1888."""

from __future__ import annotations

from collections import Counter

from multilevel_mackey_common import a1_elements, a1_mul, norm10, trace10


def scalar_action(x, modulus):
    return a1_mul((0, 1), x, modulus)


def scalar_orbit(x, modulus):
    second = scalar_action(x, modulus)
    third = scalar_action(second, modulus)
    return tuple(sorted({x, second, third}))


def scalar_orbits(modulus):
    return tuple(sorted({scalar_orbit(x, modulus) for x in a1_elements(modulus)}))


def reduce_a1(x, modulus):
    return x[0] % modulus, x[1] % modulus


def orbit_reduction(source_orbit, modulus):
    return scalar_orbit(reduce_a1(source_orbit[0], modulus), modulus)


def orbit_fibre_profile(source_modulus, target_modulus):
    target = scalar_orbits(target_modulus)
    counts = Counter(orbit_reduction(orbit, target_modulus) for orbit in scalar_orbits(source_modulus))
    return tuple({
        "target_orbit": orbit,
        "target_orbit_size": len(orbit),
        "source_orbit_count": counts[orbit],
        "target_stabilizer_size": 3 // len(orbit),
    } for orbit in target)


def principal_units(modulus):
    return tuple(value for value in range(modulus) if value % 3 == 1)


def target_shadow(value, modulus):
    return tuple(sorted({value * unit % modulus for unit in principal_units(modulus)}))


def trace_fibre(source_orbit, modulus):
    values = []
    for x in source_orbit:
        shadow = target_shadow(trace10(x, modulus), modulus)
        if shadow not in values:
            values.append(shadow)
    return tuple(values)


def norm_shadow(source_orbit, modulus):
    return target_shadow(norm10(source_orbit[0], modulus), modulus)


def trace_profile(modulus):
    fibres = tuple(trace_fibre(orbit, modulus) for orbit in scalar_orbits(modulus))
    counts = Counter(len(fibre) for fibre in fibres)
    return {"singleton": counts[1], "triple": counts[3], "other": sum(value for key, value in counts.items() if key not in (1, 3))}


def cyclic_permutation_matrix(size, modulus):
    matrix = [[0] * size for _ in range(size)]
    for column in range(size):
        matrix[(column + 1) % size][column] = 1 % modulus
    return tuple(tuple(row) for row in matrix)


def matrix_sub(left, right, modulus):
    return tuple(tuple((a - b) % modulus for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def identity_matrix(size, modulus):
    return tuple(tuple(int(row == column) % modulus for column in range(size)) for row in range(size))


def matvec(matrix, vector, modulus):
    return tuple(sum(row[column] * vector[column] for column in range(len(vector))) % modulus for row in matrix)


def vectors(modulus, dimension):
    from itertools import product
    return tuple(product(range(modulus), repeat=dimension))


def kernel_image_sizes(matrix, modulus):
    domain = vectors(modulus, len(matrix[0]))
    images = {matvec(matrix, vector, modulus) for vector in domain}
    kernel = tuple(vector for vector in domain if matvec(matrix, vector, modulus) == (0,) * len(matrix))
    return len(kernel), len(images), tuple(sorted(images))
