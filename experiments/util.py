"""Shared utilities for experiments: randomized complex generation, reporting."""

from __future__ import annotations

import itertools
import random
from typing import Sequence

import sympy as sp

from apoly import (
    ArithComplex,
    Mono,
    make_vars,
    monomial_pyramid,
    realize_glued,
    disjoint_union,
    glue_faces,
    zero_port_glue,
)


def random_polynomial(rng: random.Random, variables: Sequence[sp.Symbol],
                      n_terms: int, coeff_range: int = 3,
                      max_deg: int = 2) -> sp.Expr:
    """A random sparse polynomial with integer coefficients."""
    terms = []
    for _ in range(n_terms):
        c = rng.randint(-coeff_range, coeff_range)
        if c == 0:
            c = 1
        mon = 1
        for v in variables:
            e = rng.randint(0, max_deg)
            if e:
                mon = mon * v ** e
        terms.append(c * mon)
    if not terms:
        return sp.Integer(0)
    return sp.expand(sp.Add(*terms))


def random_complex(rng: random.Random, variables: Sequence[sp.Symbol],
                   n_faces: int, max_valence: int = 4,
                   p_zero: float = 0.3, p_unit: float = 0.3,
                   p_neg: float = 0.1) -> ArithComplex:
    """A random boundary-face complex for fuzz testing the invariant.

    Faces have random valence in [3, max_valence]; each vertex label is a
    variable with probability 1-p_zero-p_unit-p_neg, else 0/1/-1.
    """
    K = ArithComplex(name="random")
    for _ in range(n_faces):
        val = rng.randint(3, max_valence)
        face = []
        for _ in range(val):
            r = rng.random()
            if r < p_zero:
                lbl = 0
            elif r < p_zero + p_unit:
                lbl = 1
            elif r < p_zero + p_unit + p_neg:
                lbl = -1
            else:
                lbl = rng.choice(variables)
            face.append(K.add_vertex(lbl))
        K.boundary.append(tuple(face))
    return K


def fmt_signature(sig: dict[Mono, int]) -> str:
    if not sig:
        return "{} (== 0)"
    items = sorted(sig.items(), key=lambda kv: (-kv[0].total_degree, kv[0]._cmp_key()))
    return "{" + ", ".join(f"{c}{m}" for m, c in items) + "}"


def size_report(K: ArithComplex) -> str:
    return (f"verts={K.num_vertices()} faces={K.num_boundary_faces()} "
            f"active={K.num_active_faces()}")
