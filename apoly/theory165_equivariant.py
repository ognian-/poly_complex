#!/usr/bin/env python3
"""Family Young-subgroup formula for the occurrence-quotient kernel.

For a colour multiplicity vector ``e``, the Young subgroup
``G_e = product_i S_(e_i)`` acts on labelled Boolean flags.  Exponent flags
are its orbits.  Degreewise, the kernel of the orbit projection is therefore
a direct sum of reduced permutation modules.  Young's rule decomposes every
summand over Q.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import product
from math import factorial, prod

from theory163_mobius import boolean_flags, exponent_flags


def partitions(n: int, maximum: int | None = None):
    """Integer partitions in decreasing tuple notation."""
    if n == 0:
        return ((),)
    maximum = n if maximum is None else min(maximum, n)
    out = []
    for first in range(maximum, 0, -1):
        for tail in partitions(n-first, first):
            out.append((first,)+tail)
    return tuple(out)


def hook_dimension(shape: tuple[int, ...]) -> int:
    """Dimension of the Specht module indexed by ``shape``."""
    n = sum(shape)
    hooks = 1
    for r, width in enumerate(shape):
        for c in range(width):
            below = sum(c < shape[s] for s in range(r+1, len(shape)))
            hooks *= (width-c)+below
    return factorial(n)//hooks


@lru_cache(maxsize=None)
def kostka(shape: tuple[int, ...], content: tuple[int, ...]) -> int:
    """Count semistandard tableaux of ``shape`` and positive ``content``."""
    content = tuple(x for x in content if x)
    if sum(shape) != sum(content):
        return 0
    cells = tuple((r,c) for r,width in enumerate(shape) for c in range(width))
    remaining = list(content)
    values: dict[tuple[int,int], int] = {}
    total = 0

    def fill(index: int):
        nonlocal total
        if index == len(cells):
            total += 1
            return
        r,c = cells[index]
        lower = values[(r,c-1)] if c else 0
        if r and c < shape[r-1]:
            lower = max(lower, values[(r-1,c)]+1)
        for value in range(lower, len(content)):
            if remaining[value]:
                remaining[value] -= 1
                values[(r,c)] = value
                fill(index+1)
                del values[(r,c)]
                remaining[value] += 1

    fill(0)
    return total


def colour_increments(flag, exponents: tuple[int, ...]):
    """Stabilizer-block compositions, one composition for each colour."""
    out = []
    for colour, exponent in enumerate(exponents):
        previous = 0
        blocks = []
        for state in flag:
            blocks.append(state[colour]-previous)
            previous = state[colour]
        blocks.append(exponent-previous)
        out.append(tuple(x for x in blocks if x))
    return tuple(out)


def orbit_size(flag, exponents: tuple[int, ...]) -> int:
    blocks = colour_increments(flag, exponents)
    return prod(factorial(e)//prod(factorial(x) for x in row)
                for e,row in zip(exponents,blocks))


def irrep_keys(exponents: tuple[int, ...]):
    return tuple(product(*(partitions(e) for e in exponents)))


def trivial_key(exponents: tuple[int, ...]):
    return tuple((e,) for e in exponents)


def sign_key(exponents: tuple[int, ...]):
    return tuple((1,)*e for e in exponents)


def irrep_dimension(key) -> int:
    return prod(hook_dimension(shape) for shape in key)


def degree_decomposition(exponents: tuple[int, ...], degree: int):
    """Specht multiplicities in K_degree over Q by Young's rule."""
    flags = tuple(f for f in exponent_flags(exponents) if len(f)-1 == degree)
    keys = irrep_keys(exponents)
    trivial = trivial_key(exponents)
    multiplicities = {key: 0 for key in keys}
    orbit_rows = []
    for flag in flags:
        blocks = colour_increments(flag, exponents)
        size = orbit_size(flag, exponents)
        orbit_rows.append({"flag":flag,"blocks":blocks,"size":size})
        for key in keys:
            mult = prod(kostka(shape, tuple(sorted(content,reverse=True)))
                        for shape,content in zip(key,blocks))
            if key == trivial:
                mult -= 1  # reduced permutation module
            multiplicities[key] += mult
    multiplicities = {key:value for key,value in multiplicities.items() if value}
    kernel_dimension = sum(row["size"]-1 for row in orbit_rows)
    represented_dimension = sum(irrep_dimension(key)*value
                                for key,value in multiplicities.items())
    return {
        "degree":degree, "target_flags":len(flags), "orbits":tuple(orbit_rows),
        "kernel_dimension":kernel_dimension,
        "multiplicities":multiplicities,
        "represented_dimension":represented_dimension,
        "dimension_exact":kernel_dimension == represented_dimension,
    }


def sign_chain_ranks(exponents: tuple[int, ...], rows):
    """Boundary ranks forced by exactness below the unique top sign class."""
    sign = sign_key(exponents)
    dimensions = {row["degree"]:row["multiplicities"].get(sign,0) for row in rows}
    top = sum(exponents)-2
    incoming_rank = 0
    ranks = {}
    for degree in sorted(dimensions):
        homology = int(degree == top and any(e >= 2 for e in exponents))
        next_rank = dimensions[degree]-incoming_rank-homology
        ranks[degree+1] = next_rank
        incoming_rank = next_rank
    return {"dimensions":dimensions,"incoming_boundary_ranks":ranks,
            "top_degree":top,"top_homology":int(any(e>=2 for e in exponents))}


def family_packet(exponents: tuple[int, ...]):
    exponents = tuple(exponents)
    target = exponent_flags(exponents)
    max_degree = max((len(f)-1 for f in target), default=-1)
    rows = tuple(degree_decomposition(exponents,d) for d in range(max_degree+1))
    source_counts = {d:sum(len(f)-1==d for f in boolean_flags(sum(exponents)))
                     for d in range(sum(exponents)-1)}
    target_counts = {d:sum(len(f)-1==d for f in target)
                     for d in range(max_degree+1)}
    kernel_counts = {row["degree"]:row["kernel_dimension"] for row in rows}
    count_exact = all(kernel_counts.get(d,0) == source_counts.get(d,0)-target_counts.get(d,0)
                      for d in source_counts)
    repeated = any(e>=2 for e in exponents)
    return {
        "exponents":exponents,
        "group_order":prod(factorial(e) for e in exponents),
        "source_counts":source_counts,"target_counts":target_counts,
        "kernel_counts":kernel_counts,"degrees":rows,
        "dimension_exact":all(r["dimension_exact"] for r in rows) and count_exact,
        "trivial_kernel_multiplicity":sum(r["multiplicities"].get(trivial_key(exponents),0) for r in rows),
        "sign":sign_chain_ranks(exponents,rows),
        "homology": {"degree":sum(exponents)-2,"irrep":sign_key(exponents),"dimension":int(repeated)},
        "squarefree_kernel_zero": (not repeated and all(v==0 for v in kernel_counts.values())),
        "coefficient":"Q",
    }


def census(patterns):
    return tuple(family_packet(tuple(e)) for e in patterns)


__all__ = [
    "partitions","hook_dimension","kostka","colour_increments","orbit_size",
    "irrep_keys","trivial_key","sign_key","irrep_dimension",
    "degree_decomposition","family_packet","census",
]
