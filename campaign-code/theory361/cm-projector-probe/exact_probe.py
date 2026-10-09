#!/usr/bin/env python3
"""Finite arithmetic checks, not a geometric or kernel-checked proof."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path
import hashlib
import json


class K:
    """Exact Q[zeta]/(zeta^2+zeta+1), with pairs a+b*zeta."""
    def __init__(self, a=0, b=0):
        if isinstance(a, K):
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = Q(a), Q(b)

    def __add__(self, other):
        other = K(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-K(other))

    def __rsub__(self, other):
        return K(other) - self

    def __mul__(self, other):
        other = K(other)
        return K(self.a*other.a - self.b*other.b,
                 self.a*other.b + self.b*other.a - self.b*other.b)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = K(other)
        norm = other.a**2 - other.a*other.b + other.b**2
        if not norm:
            raise ZeroDivisionError
        return self * K((other.a-other.b)/norm, -other.b/norm)

    def __eq__(self, other):
        other = K(other)
        return (self.a, self.b) == (other.a, other.b)

    def __bool__(self):
        return bool(self.a or self.b)

    def pair(self):
        return [str(self.a), str(self.b)]


ZERO, ONE, ZETA = K(), K(1), K(0, 1)


def add(a, b):
    out = dict(a)
    for ix, c in b.items():
        out[ix] = out.get(ix, ZERO) + c
        if not out[ix]:
            del out[ix]
    return out


def scale(a, c):
    return {ix: K(c)*v for ix, v in a.items() if K(c)*v}


def wedge(a, b):
    out = {}
    for left, c in a.items():
        for right, d in b.items():
            if set(left) & set(right):
                continue
            inversions = sum(i > j for i in left for j in right)
            ix = tuple(sorted(left+right))
            value = c*d*(-1 if inversions % 2 else 1)
            out[ix] = out.get(ix, ZERO) + value
            if not out[ix]:
                del out[ix]
    return out


def rank(rows):
    rows = [[K(x) for x in row] for row in rows]
    r = 0
    for c in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        lead = rows[r][c]
        rows[r] = [v/lead for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                lead = rows[i][c]
                rows[i] = [v-lead*w for v, w in zip(rows[i], rows[r])]
        r += 1
    return r


def elliptic_divisors(n):
    e = [{(i,): ONE} for i in range(n)]
    f = [{(n+i,): ONE} for i in range(n)]
    coordinate = [wedge(e[i], f[i]) for i in range(n)]
    divisors = list(coordinate)
    mixed = {(i, i): coordinate[i] for i in range(n)}
    for i, j in combinations(range(n), 2):
        diagonal = wedge(add(e[i], scale(e[j], -1)),
                         add(f[i], scale(f[j], -1)))
        graph = wedge(add(e[i], scale(e[j], -ZETA)),
                      add(f[i], scale(f[j], -(ZETA*ZETA))))
        divisors.extend([diagonal, graph])
        base = add(coordinate[i], coordinate[j])
        s = add(base, scale(diagonal, -1))
        t = add(base, scale(graph, -1))
        a = scale(add(t, scale(s, -ZETA)), ONE/(ZETA*ZETA-ZETA))
        b = scale(add(t, scale(s, -(ZETA*ZETA))), ONE/(ZETA-ZETA*ZETA))
        assert a == wedge(e[i], f[j])
        assert b == wedge(e[j], f[i])
        mixed[i, j], mixed[j, i] = a, b
    basis2 = list(combinations(range(2*n), 2))
    actual_rank = rank([[d.get(ix, ZERO) for ix in basis2] for d in divisors])
    assert actual_rank == len(divisors) == n*n
    rows = []
    for p in range(n+1):
        count = 0
        for left in combinations(range(n), p):
            for right in combinations(range(n), p):
                out = {(): ONE}
                for i, j in zip(left, right):
                    out = wedge(out, mixed[i, j])
                key = tuple(left) + tuple(n+j for j in right)
                assert set(out) == {key}
                assert out[key] in (ONE, -ONE)
                count += 1
        assert count == comb(n, p)**2
        rows.append({"codimension": p, "balanced_monomials_checked": count})
    return {"n": n, "divisor_count": len(divisors),
            "degree_two_rank_over_K": actual_rank, "balanced_checks": rows}


def mm(a, b):
    return [[sum(Q(a[i][k])*Q(b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def times(a, q):
    return [[Q(q)*Q(v) for v in row] for row in a]


def serial(a):
    return [[str(v) for v in row] for row in a]


def main():
    assert ZETA*ZETA + ZETA + ONE == ZERO
    determinant = ZETA-ZETA*ZETA
    assert determinant and determinant*determinant == K(-3)

    # The four even Chow projectors: ∫h^3=3, all differently graded
    # middle products push to zero on a point.
    projector_composition = []
    for j in range(4):
        row = []
        for i in range(4):
            scalar = Q(3, 9) if i+3-j == 3 else Q(0)
            assert scalar == (Q(1, 3) if i == j else 0)
            row.append(str(scalar))
        projector_composition.append(row)

    # Actual Chern coefficient arithmetic for the degree-three hypersurface.
    numerator = [comb(5, i) for i in range(4)]
    denominator_inverse = [(-3)**i for i in range(4)]
    chern = [sum(numerator[j]*denominator_inverse[i-j]
                 for j in range(i+1)) for i in range(4)]
    assert chern == [1, 2, 4, -2]
    euler = 3*chern[3]
    assert euler == -6 and 4-euler == 10

    # Conjugation on the nine geometric center components in each round.
    remaining = {(i, j) for i in range(3) for j in range(3)}
    orbits = []
    while remaining:
        pair = min(remaining)
        orbit = {pair, ((-pair[0]) % 3, (-pair[1]) % 3)}
        remaining -= orbit
        orbits.append(sorted(orbit))
    assert sorted(map(len, orbits)) == [1, 2, 2, 2, 2]

    # Hostile: degree/pairing identities with an actually nonintegral p.
    jx = [[0, 1], [-1, 0]]
    jm = [[0, 1, 0, 0], [-1, 0, 0, 0],
          [0, 0, 0, 1], [0, 0, -1, 0]]
    pull = [[1, 0], [0, 9], [0, 3], [0, 0]]
    push = [[9, 0, 0, -3], [0, 1, 0, 0]]
    assert mm(push, pull) == [[9, 0], [0, 9]]
    assert mm(mm(transpose(pull), jm), pull) == times(jx, 9)
    assert push == mm(mm(times(jx, -1), transpose(pull)), jm)
    p = times(mm(pull, push), Q(1, 9))
    assert mm(p, p) == p
    assert any(v.denominator == 3 for row in p for v in row)
    assert mm(transpose(p), jm) == mm(jm, p)
    # The second source column is 3*(3f1+e2), so its saturation index is 3.
    saturated = [[1, 0], [0, 3], [0, 1], [0, 0]]
    assert pull == mm(saturated, [[1, 0], [0, 3]])

    result = {
        "schema": "Theory361CMProjectorExactArithmeticReceipt-v1",
        "automatic_promotions": 0,
        "authority": "finite exact arithmetic only; root admission required",
        "CM_determinant_pair": determinant.pair(),
        "degree_two_Chow_projector_product_coefficients": projector_composition,
        "Chern_coefficients_through_degree_three": chern,
        "Euler_characteristic": euler,
        "target_b3": 4-euler,
        "source_b3": comb(6, 3)+27*2,
        "source_Hodge_numbers": [1, 36, 36, 1],
        "Q_center_conjugation_orbits_per_round": orbits,
        "Q_center_model": "E × (Spec Q disjoint-union 4 Spec K)",
        "elliptic_divisor_checks": [elliptic_divisors(n) for n in range(1, 7)],
        "hostile_integral_pull": pull,
        "hostile_integral_push": push,
        "hostile_rational_projector": serial(p),
        "hostile_saturation_index": 3,
        "hostile_rejections": [
            "degree-nine push-pull identity implies integral inverse",
            "degree-nine push-pull identity implies primitive image",
            "rational projector automatically has integral entries",
            "each round is nine Q-defined individual centers",
            "degree-two CM divisor elimination uses no denominators"],
        "not_checked": [
            "graph intersection foundations or resolved geometry",
            "actual marked push/pull matrices or source/target orientations",
            "all-cone relative images or existing index243 residuals",
            "affine MHS boundary filling or native84 coordinates",
            "standing octic/cubic329/KS target membership",
            "exact Chow five-elliptic-factor isomorphism"],
        "reproduction": "python campaign-code/theory361/cm-projector-probe/exact_probe.py",
    }
    out = Path(__file__).with_name("exact-receipt-v1.json")
    assert not out.exists(), "append-only receipt already exists"
    out.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"pass": True, "receipt": str(out),
                      "sha256": hashlib.sha256(out.read_bytes()).hexdigest(),
                      "balanced_monomials_checked": sum(
                          row["balanced_monomials_checked"]
                          for item in result["elliptic_divisor_checks"]
                          for row in item["balanced_checks"])}))


if __name__ == "__main__":
    main()
