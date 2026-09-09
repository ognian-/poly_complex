#!/usr/bin/env python3
"""Reusable finite coset/apartment laboratories for the campaign."""
from __future__ import annotations

from itertools import permutations

from valuation_coset_common import (
    add, affine_class, compose, constant, inverse_elementary_map, map_key,
    mul, power, variables,
)


def tame_coordinate_maps_3():
    x, y, z = variables(3)
    identity = (x, y, z)
    a = (add(x, power(y, 2)), y, z)
    ai = inverse_elementary_map(3, 0, power(y, 2))
    b = (x, add(y, power(z, 2)), z)
    bi = inverse_elementary_map(3, 1, power(z, 2))
    c = (x, y, add(z, mul(x, y)))
    ci = inverse_elementary_map(3, 2, mul(x, y))
    ab = compose(a, b)
    abi = compose(bi, ai)
    bc = compose(b, c)
    bci = compose(ci, bi)
    return (
        ("id", identity, identity),
        ("a", a, ai), ("a^-1", ai, a),
        ("b", b, bi), ("b^-1", bi, b),
        ("c", c, ci), ("c^-1", ci, c),
        ("a.b", ab, abi), ("b.c", bc, bci),
    )


def ordered_flags_3():
    """Flags from a bounded family of genuine tame coordinate systems."""
    records = []
    for name, mapping, inverse in tame_coordinate_maps_3():
        for order in permutations(range(3)):
            ordered = tuple(mapping[i] for i in order)
            classes = tuple(affine_class(ordered[:rank]) for rank in (1, 2, 3))
            records.append({
                "map": name,
                "mapping": mapping,
                "inverse": inverse,
                "order": order,
                "classes": classes,
            })
    return tuple(records)


def finite_flag_complex_3():
    flags = ordered_flags_3()
    vertices = {rank: set() for rank in (1, 2, 3)}
    triangles = set()
    for record in flags:
        typed = tuple((rank, record["classes"][rank - 1]) for rank in (1, 2, 3))
        triangles.add(typed)
        for rank, cls in typed:
            vertices[rank].add(cls)
    edges = set()
    for triangle in triangles:
        for i in range(3):
            for j in range(i + 1, 3):
                edges.add(tuple(sorted((triangle[i], triangle[j]), key=lambda v: v[0])))
    return {
        "flags": flags,
        "vertices": {rank: tuple(sorted(values)) for rank, values in vertices.items()},
        "edges": tuple(sorted(edges)),
        "triangles": tuple(sorted(triangles)),
    }


def identity_map(n: int):
    return variables(n)


def map_is_inverse(mapping, inverse):
    identity = variables(len(mapping))
    return compose(mapping, inverse) == identity and compose(inverse, mapping) == identity


def affine_span_polynomials(prefix):
    return (constant(len(next(iter(prefix[0]))), 1), *prefix)

