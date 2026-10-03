"""Two bounded local algebra checks; not whole-paper or atlas validation."""
import hashlib
import json
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path


def add(a, b):
    c = a.copy()
    for m, v in b.items():
        c[m] = c.get(m, Q(0)) + v
    return {m: v for m, v in c.items() if v}


def scale(a, v):
    return {m: c * v for m, c in a.items() if c * v}


def mul(a, b):
    c = {}
    for m, u in a.items():
        for n, v in b.items():
            k = tuple(x + y for x, y in zip(m, n))
            c[k] = c.get(k, Q(0)) + u * v
    return {m: v for m, v in c.items() if v}


def powp(a, k):
    b = {(0, 0, 0): Q(1)}
    for _ in range(k):
        b = mul(b, a)
    return b


def diff(a, i):
    c = {}
    for m, v in a.items():
        if m[i]:
            n = list(m)
            n[i] -= 1
            c[tuple(n)] = v * m[i]
    return c


def jacobian_check():
    one = {(0, 0, 0): Q(1)}
    x, y, z = ({(1, 0, 0): Q(1)}, {(0, 1, 0): Q(1)}, {(0, 0, 1): Q(1)})
    u = add(one, scale(mul(x, y), Q(-2, 3)))
    p = add(scale(powp(u, 2), Q(-2, 3)), scale(u, Q(-2, 9)))
    q = add(add(powp(u, 2), scale(u, Q(-2, 3))), scale(one, Q(-2, 9)))
    f = [
        add(mul(powp(u, 3), z), mul(powp(y, 2), p)),
        add(mul(mul(x, powp(u, 2)), z), mul(y, q)),
        add(add(x, mul(powp(x, 2), y)), mul(powp(x, 3), z)),
    ]
    j = [[diff(fi, i) for i in range(3)] for fi in f]
    d = {}
    for t in permutations(range(3)):
        sign = (-1) ** sum(t[i] > t[k] for i in range(3) for k in range(i + 1, 3))
        d = add(d, scale(mul(mul(j[0][t[0]], j[1][t[1]]), j[2][t[2]]), sign))
    assert d == {(0, 0, 0): Q(-1, 9)}
    return {"coefficient_field": "Q", "determinant": "-1/9", "nonconstant_monomials": 0,
            "scope": "exact derivative/Leibniz determinant of the source's final displayed F only"}


def fuzzy_zero_check():
    v = list(product(range(3), repeat=2))
    zero = (0, 0)
    out = []
    for name, a, outside in [
        ("diagonal A", {(0, 0), (1, 1), (2, 2)}, Q(2, 3)),
        ("horizontal A'", {(0, 0), (1, 0), (2, 0)}, Q(2, 5)),
    ]:
        def hyper(scalar, point):
            return {((scalar * point[0] + t[0]) % 3,
                     (scalar * point[1] + t[1]) % 3) for t in a}

        mu = {point: Q(1) if point in a else outside for point in v}
        for point in v:
            for scalar in range(3):
                assert min(mu[t] for t in hyper(scalar, point)) >= mu[point]
            assert mu[((-point[0]) % 3, (-point[1]) % 3)] >= mu[point]
            for other in v:
                target = ((point[0] + other[0]) % 3, (point[1] + other[1]) % 3)
                assert mu[target] >= min(mu[point], mu[other])
        for scalar in range(3):
            assert hyper(scalar, zero) == a
        for p in a:
            for q in a:
                assert ((p[0] + q[0]) % 3, (p[1] + q[1]) % 3) in a
        # f(1)={0_1}, f(beta)=empty otherwise: the nonzero foot is empty.
        # Every finite sum of scalar hyper-images of 0 lies in A. Its members
        # have level 1 and are already supplied by 1 circ 0 at that same level.
        assert all(mu[p] == 1 and p in hyper(1, zero) for p in a)
        out.append({"carrier": name, "points": len(v), "nonzero_foot_count": 0,
                    "represented_set": sorted(a), "all_four_admissibility_conditions": True,
                    "scope": "zero-only mapping under the literal Definition D admis; finite hyperoperation checks plus closure of A"})
    return out


def main():
    refs = [
        ("../poly-assist/sources/arxiv/2609.17767v1/source/12_-_Fuzzy_Subhyperspaces_Generated_by_Admissible_Mappings,_revised_24_shahrivar.tex",
         "1a08ec6050c11d22d00f50d159a1dbbc47da12a29cc80f742a9c2241f2985089"),
        ("../poly-assist/sources/arxiv/2609.17795v1/source/JacobianFinal7.tex",
         "8efa78642bb3d74b631a30514f307cc6f6bb37403f0f98b788d7466d038f34e0"),
    ]
    for path, expected in refs:
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == expected
    print(json.dumps({"schema": "SeptemberLocalAlgebraControl-v1", "source_pins": dict(refs),
                      "jacobian": jacobian_check(), "zero_only_admissible": fuzzy_zero_check(),
                      "automatic_promotions": 0, "whole_paper_verified": False,
                      "production_atlas_modified": False}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
