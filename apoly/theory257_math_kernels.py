"""Exact finite witnesses for the manually proved Theory257 portable kernels.

These are fresh bounded checks needed for source adjudication/consumer binding,
not a replay of old campaign receipts. No function mutates atlas authority.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd


def quotient_table(q, table):
    n = len(q)
    if not n or len(table) != n or any(len(row) != n for row in table):
        raise ValueError("nonempty square operation table required")
    if any(type(x) is not int or not 0 <= x < n for row in table for x in row):
        raise ValueError("operation is not closed on the source")
    outputs = {}
    for i, j in product(range(n), repeat=2):
        key = (q[i], q[j])
        outputs.setdefault(key, {}).setdefault(q[table[i][j]], []).append((i, j))
    strict = []
    for i, j in product(range(n), repeat=2):
        out = outputs[q[i], q[j]]
        if q[table[i][j]] not in out:
            raise AssertionError("direct image lost its own witness")
        if len(out) != 1:
            strict.append((i, j))
    return {"outputs": outputs, "strict_pairs": strict,
            "descends": not strict, "witness_count": n * n,
            "image_carrier": sorted(set(q))}


def cyclic_lift(n, c, a):
    if type(n) is not int or n < 1 or type(c) is not int or type(a) is not int:
        raise ValueError("positive modulus and integer coefficients required")
    values = [w for w in range(n) if (c*w-a) % n == 0]
    kernel = [w for w in range(n) if c*w % n == 0]
    g = gcd(c, n)
    assert bool(values) == (a % g == 0)
    assert len(kernel) == g
    if values:
        assert {(values[0]+k) % n for k in kernel} == set(values)
    return {"n": n, "c": c, "a": a, "gcd": g,
            "lifts": values, "kernel": kernel,
            "obstruction_zero": a % g == 0}


def fibre_kernel(q):
    if not q:
        return {"bases": {}, "vectors": [], "rank": 0}
    bases, vectors = {}, []
    for s, t in enumerate(q):
        if t not in bases:
            bases[t] = s
        else:
            v = [0] * len(q)
            v[s], v[bases[t]] = 1, -1
            vectors.append(v)
    assert len(vectors) == len(q) - len(set(q))
    for v in vectors:
        assert all(sum(v[s] for s in range(len(q)) if q[s] == t) == 0 for t in bases)
    return {"bases": bases, "vectors": vectors, "rank": len(vectors)}


def matrix_multiply(a, b):
    if not a or not b or any(len(r) != len(b) for r in a):
        raise ValueError("nonempty composable matrices required")
    if any(len(r) != len(b[0]) for r in b):
        raise ValueError("ragged right matrix")
    return [[sum(F(a[i][k])*F(b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def p1_sdr():
    d1, h0, i0, p0 = [[1], [-1]], [[0, -1]], [[1], [0]], [[1, 1]]
    ip = matrix_multiply(i0, p0)
    dh = matrix_multiply(d1, h0)
    assert [[int(i == j)-ip[i][j] for j in range(2)] for i in range(2)] == dh
    assert matrix_multiply(p0, i0) == [[1]]
    assert matrix_multiply(h0, d1) == [[1]]
    assert matrix_multiply(p0, d1) == [[0]]
    assert matrix_multiply(h0, i0) == [[0]]
    return {"d1": d1, "d2": [[0]], "h0": h0, "i0": i0, "p0": p0,
            "degree2_i_p": [1, 1], "chain_homology_ranks": [1, 0, 1],
            "bare_V_homology_ranks": [1, 0, 0]}


def hall_slacks(left, right, edges):
    if any(v < 0 for v in [*left, *right]) or sum(left) != sum(right):
        raise ValueError("nonnegative equal-total marginals required")
    if any(not (0 <= i < len(left) and 0 <= j < len(right)) for i,j in edges):
        raise ValueError("edge outside carrier")
    out = []
    for mask in range(1 << len(left)):
        chosen = [i for i in range(len(left)) if mask >> i & 1]
        neighbor = sorted({j for i,j in edges if i in chosen})
        slack = sum((right[j] for j in neighbor), F(0))-sum((left[i] for i in chosen), F(0))
        out.append({"subset": chosen, "neighbors": neighbor, "slack": str(slack)})
    return out


def finite_checks():
    q = [min(x, (-x) % 7) for x in range(7)]
    bad = quotient_table(q, [[(i+j) % 7 for j in range(7)] for i in range(7)])
    assert sorted(bad["outputs"][1, 1]) == [0, 2]
    assert not bad["descends"]
    good = quotient_table([x % 2 for x in range(6)], [[(i+j) % 6 for j in range(6)] for i in range(6)])
    assert good["descends"]
    count = 0
    # Independent finite universal fixture, all binary operations on a 3-set
    # with the same nontrivial two-fibre quotient; not a general proof by counts.
    for entries in product(range(3), repeat=9):
        table = [list(entries[3*i:3*i+3]) for i in range(3)]
        row = quotient_table([0, 0, 1], table)
        constant = all((table[i][j] == 2) == (table[ii][jj] == 2)
                       for i,j,ii,jj in product(range(3), repeat=4)
                       if (i == 2) == (ii == 2) and (j == 2) == (jj == 2))
        assert row["descends"] == constant
        count += 1
    lifts = [cyclic_lift(n,c,a) for n in range(1,17) for c in range(n) for a in range(n)]
    slacks = hall_slacks([F(2,3),F(1,3)],[F(1,3),F(2,3)],[(0,0),(1,0),(1,1)])
    assert next(x for x in slacks if x['subset']==[0])['slack']=='-1/3'
    values = [1]
    for _ in range(6):
        nxt = [0]*(len(values)+5)
        for i,v in enumerate(values):
            for j in range(6): nxt[i+j] += v
        values = nxt
    assert [values[d] for d in [1,8,15,22,29]] == [6,1161,4332,1161,6]
    return {"relational_all_three_element_operations": count,
            "F7_sign_11_outputs": [0,2], "F7_square_exact": False,
            "Z6_to_Z2_addition_descends": True, "cyclic_lift_cases": len(lifts),
            "homogeneous_kernel_does_not_solve_unit": cyclic_lift(6,2,1),
            "p1_sdr": p1_sdr(), "hall_hostile": slacks,
            "fibre_kernel": fibre_kernel([0,0,1,1,1]),
            "septic_jacobian_hodge_pieces": [values[d] for d in [1,8,15,22,29]],
            "automatic_promotions": 0,
            "authority": "exact finite fixtures; general arguments and formal proofs reported separately"}
