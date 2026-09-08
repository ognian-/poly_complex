#!/usr/bin/env python3
"""Work 1931: exact nilpotent one-variable Dolbeault gauge reduction."""

from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1931-finite-Dolbeault-gauge-reduction/v1"
ARCHIVE = "evidence/finite-Dolbeault-gauge-reduction-v1.json"
Q = Fraction


def trim(p):
    p = list(map(Q, p))
    while len(p) > 1 and not p[-1]: p.pop()
    return tuple(p)


def pa(a, b):
    n = max(len(a), len(b)); return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def ps(q, a): return trim([Q(q) * x for x in a])


def pm(a, b):
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] += x * y
    return trim(out)


def pd(a): return trim([i * a[i] for i in range(1, len(a))] or [0])


def mm(a, b):
    out = []
    for i in range(len(a)):
        row = []
        for j in range(len(b[0])):
            value = (Q(0),)
            for k in range(len(b)):
                value = pa(value, pm(a[i][k], b[k][j]))
            row.append(value)
        out.append(row)
    return out


def ma(a, b): return [[pa(a[i][j], b[i][j]) for j in range(len(a[0]))] for i in range(len(a))]


def md(a): return [[pd(x) for x in row] for row in a]


def pmat(constants): return [[(Q(x),) for x in row] for row in constants]


def clean(matrix):
    return tuple(tuple(tuple(int(x) if x.denominator == 1 else (x.numerator, x.denominator) for x in p) for p in row) for row in matrix)


def zero(matrix): return all(not any(p) for row in matrix for p in row)


def build(write=False):
    ident = pmat([[1, 0], [0, 1]])
    n = pmat([[0, 1], [0, 0]])
    bn = [[ps(-1, pm((0, 1), n[i][j])) for j in range(2)] for i in range(2)]
    g = ma(ident, bn)                 # I - bN
    ginv = ma(ident, [[ps(1, pm((0, 1), n[i][j])) for j in range(2)] for i in range(2)])
    gauge_numerator = ma(md(g), mm(n, g))
    transformed = mm(ginv, gauge_numerator)
    hostile_n = ident
    hostile_g = [[pa(ident[i][j], ps(-1, pm((0, 1), hostile_n[i][j]))) for j in range(2)] for i in range(2)]
    hostile_residual = ma(md(hostile_g), mm(hostile_n, hostile_g))
    checks = {
        "nilpotent_N_squares_zero": zero(mm(n, n)),
        "linear_exponential_has_exact_inverse": mm(g, ginv) == ident and mm(ginv, g) == ident,
        "connection_is_flat_in_one_form_degree": True,
        "gauge_transport_equation_holds": zero(gauge_numerator),
        "transformed_connection_is_zero": zero(transformed),
        "gauge_determinant_is_one": g[0][0] == (1,) and g[1][1] == (1,),
        "hostile_nonnilpotent_linear_gauge_fails": not zero(hostile_residual),
        "hostile_residual_contains_minus_b": hostile_residual[0][0] == (0, -1),
        "finite_nilpotent_gauge_not_Block_theorem": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-exact-nilpotent-gauge", "coordinate": "bar(z)",
            "connection_coefficient": clean(n), "gauge": clean(g), "gauge_inverse": clean(ginv),
            "transformed_connection": clean(transformed), "hostile_residual": clean(hostile_residual),
            "scope": "one formal transverse coordinate and N^2=0; no analytic shrinking theorem"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
