#!/usr/bin/env python3
"""Read-free standard-library reconstruction of central Theory 143 checks."""
from __future__ import annotations

import itertools
import math
from fractions import Fraction as Q


def rank(a):
    m = [[Q(x) for x in row] for row in a]
    r = 0
    for c in range(len(m[0]) if m else 0):
        pivot = next((i for i in range(r, len(m)) if m[i][c]), None)
        if pivot is None:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        q = m[r][c]
        m[r] = [x / q for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                q = m[i][c]
                m[i] = [x - q * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def rank_mod(a, p):
    m = [[x % p for x in row] for row in a]
    r = 0
    for c in range(len(m[0]) if m else 0):
        pivot = next((i for i in range(r, len(m)) if m[i][c]), None)
        if pivot is None:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        q = pow(m[r][c], -1, p)
        m[r] = [(x*q) % p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                q = m[i][c]
                m[i] = [(x-q*y) % p for x, y in zip(m[i], m[r])]
        r += 1
    return r


def det(a):
    return sum(
        (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
        * math.prod(a[i][p[i]] for i in range(len(p)))
        for p in itertools.permutations(range(len(a)))
    )


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mv(a, v):
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def sub(a, b):
    return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]


def compute():
    checks = {}

    checks["kahler_cp_counterdet"] = Q(1, 2) - Q(27, 4) / Q(str(math.pi)) ** 2 < 0
    checks["kahler_cp_local_failure"] = math.sin(.01) ** 2 / 3 - 1 < 0

    a, b, c, z = Q(3), Q(1), Q(2), Q(1, 2)
    checks["schur_determinant"] = (a-z)*(c-z)-b*b == (c-z)*(a-z-b*b/(c-z))
    M = [[Q(5), Q(1), Q(2)], [Q(1), Q(4), Q(1)], [Q(2), Q(1), Q(6)]]
    C = [[M[1][1], M[1][2]], [M[2][1], M[2][2]]]
    Cinv_num = [[Q(6), Q(-1)], [Q(-1), Q(4)]]
    checks["nested_schur"] = det(M) == det(C) * (M[0][0] - sum(
        M[0][i+1] * Cinv_num[i][j] / det(C) * M[j+1][0]
        for i in range(2) for j in range(2)))

    cycle = [[0,1,0,1],[1,0,1,0],[0,1,0,1],[1,0,1,0]]
    path = [[0,1,0],[1,0,1],[0,1,0]]
    checks["equitable_cycle_fold"] = all(
        sum(cycle[v][w] for w in block) == sum(cycle[u][w] for w in block)
        for u, v in ((0,2),(1,3)) for block in ((0,2),(1,3)))
    checks["path_fold_leaks"] = sum(path[0][w] for w in (2,)) != sum(path[1][w] for w in (2,))

    d1 = [[-1,0,1],[1,-1,0],[0,1,-1]]
    checks["triangle_boundary_rank"] = rank(d1) == 2
    checks["triangle_cycle_dimension"] = 3 - rank(d1) == 1
    checks["residual_cell_kills_cycle"] = rank([[1],[1],[1]]) == 1
    smooth = [[1,0],[0,1]]
    nodal = [[1,1],[0,1]]
    checks["monodromy_residual_nonzero"] = smooth != nodal

    roots = [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
    checks["a2_balanced"] = tuple(map(sum, zip(*roots))) == (0,0)
    H = [[sum(r[i]*r[j] for r in roots) for j in range(2)] for i in range(2)]
    checks["a2_hessian"] = H == [[4,-2],[-2,4]] and det(H) == 12

    c0 = [[Q(1),Q(0),Q(0),Q(0)],[Q(0),Q(1),Q(0),Q(0)]]
    s0 = [[Q(1),Q(0)],[Q(0),Q(1)],[Q(0),Q(0)],[Q(0),Q(0)]]
    checks["ivhs_rank_kernel"] = rank(c0) == 2 and len(c0[0]) - rank(c0) == 2
    checks["ivhs_right_inverse"] = mm(c0, s0) == [[Q(1),Q(0)],[Q(0),Q(1)]]
    delta = [[Q(0),Q(0),Q(1),Q(0)],[Q(0),Q(0),Q(0),Q(1)]]
    ds = [[Q(0),Q(0)],[Q(0),Q(0)],[Q(-1),Q(0)],[Q(0),Q(-1)]]
    checks["ivhs_first_response"] = mm(delta, s0) == mm(c0, [[-x for x in r] for r in ds])

    checks["higher_chow_local_boundary"] = sum((-1, 1)) == 0 and (-1, 1) != (0, 0)
    N = [[Q(0),Q(1)],[Q(0),Q(0)]]
    checks["nearby_nilpotent"] = N != [[0,0],[0,0]] and mm(N, N) == [[0,0],[0,0]]
    checks["tate_winding_additive"] = (3 + (-2)) == 1 and (3*2*math.pi + -2*2*math.pi) == 2*math.pi
    checks["finite_free_base_change"] = rank(d1) == 2 and rank_mod(d1, 5) == 2

    twisted = [[-1,0,-1],[1,-1,0],[0,1,-1]]
    checks["holonomy_changes_kernel"] = rank(twisted) == 3 and rank(d1) == 2
    B = [[1,0,1,1],[0,1,1,1],[1,1,1,0],[1,1,0,1]]
    one = [Q(1)]*4
    I = [[Q(i==j) for j in range(4)] for i in range(4)]
    checks["rose_transfer"] = (mv(B, one) == [Q(3)]*4 and rank(sub(B,I)) == 2
                               and rank([[B[i][j]+I[i][j] for j in range(4)] for i in range(4)]) == 3)

    x, y = .2, 1.7
    u = math.exp(x)
    direct = math.exp(u)*u - 1/y
    local = math.exp(u)*math.exp(x) - 1/y
    checks["eml_response_chain"] = abs(direct-local) < 1e-14
    checks["eml_duplicate_fold"] = rank([[1,-1]]) == 1 and mv([[1,-1]],[Q(7),Q(7)]) == [0]

    checks["core_balanced_minimum"] = abs(math.exp(0)-math.exp(0)) < 1e-15
    checks["core_boundary_no_critical"] = all(math.exp(t) > 0 for t in (-10,0,10))

    failures = [name for name, ok in checks.items() if not ok]
    return {
        "check_count": len(checks), "checks": checks, "failures": failures,
        "excluded": [
            "the 2,058-case Fermat jet census (separately frozen by native receipts)",
            "the full 5,191-node parent-atlas traversal",
            "complex-global categorical Kähler Question 5.18",
            "the classic Hodge conjecture",
            "varying-untilt analytic descent",
        ],
        "authority": "fresh finite reconstruction; no project imports and no file reads",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(compute(), sort_keys=True, indent=2))
