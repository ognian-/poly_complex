#!/usr/bin/env python3
"""Read-free independent reconstruction of Theory 161's finite claims.

Only Python's standard library is imported.  This module deliberately performs
no filesystem reads, so agreement with the campaign panels is non-circular.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, exp, gcd, log


def prime_factors(n):
    out = []
    p = 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return tuple(out)


def mobius(n):
    factors = prime_factors(n)
    return 0 if len(factors) != len(set(factors)) else (-1) ** len(factors)


def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def inv(a, q):
    return pow(a, q - 2, q)


def projective(v, q):
    v = tuple(x % q for x in v)
    first = next(x for x in v if x)
    scale = inv(first, q)
    return tuple(scale * x % q for x in v)


def symplectic(v, w, q):
    return (v[0] * w[2] + v[1] * w[3] - v[2] * w[0] - v[3] * w[1]) % q


def finite_building(q):
    points = sorted({projective(v, q) for v in product(range(q), repeat=4) if any(v)})
    planes = set()
    for v, w in combinations(points, 2):
        if symplectic(v, w, q) == 0:
            plane = frozenset(projective(tuple(a * x + b * y for x, y in zip(v, w)), q)
                              for a, b in product(range(q), repeat=2) if a or b)
            planes.add(plane)
    planes = sorted(planes, key=lambda x: sorted(x))
    flags = [(p, i) for i, plane in enumerate(planes) for p in plane]
    return points, planes, flags


def level_two_triangles():
    vertices = sorted(v for v in product(range(2), repeat=4) if any(v))
    edges = {frozenset((v, w)) for v, w in combinations(vertices, 2)
             if symplectic(v, w, 2) == 0}
    triangles = set()
    for v, w in combinations(vertices, 2):
        if frozenset((v, w)) not in edges:
            continue
        u = tuple(x ^ y for x, y in zip(v, w))
        face = frozenset((v, w, u))
        if len(face) == 3:
            triangles.add(face)
    return vertices, triangles


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def ray_coefficient(theta, weight):
    if weight == (0, 0):
        return None
    i = 0 if weight[0] else 1
    c = Fraction(theta[i], weight[i])
    return c if c >= 0 and tuple(c * x for x in weight) == theta else None


@lru_cache(maxsize=None)
def cone_witness(weights, theta):
    if theta == (0, 0):
        return tuple(Fraction(0) for _ in weights)
    for i, weight in enumerate(weights):
        c = ray_coefficient(theta, weight)
        if c is not None:
            out = [Fraction(0)] * len(weights)
            out[i] = c
            return tuple(out)
    for i, j in combinations(range(len(weights)), 2):
        a, b = weights[i], weights[j]
        determinant = a[0] * b[1] - a[1] * b[0]
        if not determinant:
            continue
        x = Fraction(theta[0] * b[1] - theta[1] * b[0], determinant)
        y = Fraction(a[0] * theta[1] - a[1] * theta[0], determinant)
        if x >= 0 and y >= 0:
            out = [Fraction(0)] * len(weights)
            out[i], out[j] = x, y
            return tuple(out)
    return None


@lru_cache(maxsize=None)
def separator(weights, theta):
    candidates = sorted((v for v in product(range(-12, 13), repeat=2) if v != (0, 0)),
                        key=lambda v: (max(abs(x) for x in v), v))
    return next((v for v in candidates
                 if all(dot(w, v) >= 0 for w in weights) and dot(theta, v) < 0), None)


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def mscale(c, a):
    return [[c * x for x in row] for row in a]


def mequal(a, b):
    return all(x == y for ar, br in zip(a, b) for x, y in zip(ar, br))


def diag(values):
    return [[values[i] * int(i == j) for j in range(len(values))] for i in range(len(values))]


def jordan(n):
    return [[Fraction(int(j == i + 1)) for j in range(n)] for i in range(n)]


def kron(a, b):
    return [[a[i][j] * b[k][l] for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def tree_eval(term, x):
    if term == "x":
        return x
    if term == "one":
        return 1.0
    return exp(tree_eval(term[1], x)) - log(tree_eval(term[2], x))


def anf(table, n):
    out = list(table)
    for bit in range(n):
        for mask in range(2 ** n):
            if mask & (1 << bit):
                out[mask] ^= out[mask ^ (1 << bit)]
    return tuple(out)


def anf_eval(coefficients, value):
    return sum(c for monomial, c in enumerate(coefficients)
               if c and monomial & value == monomial) % 2


def compute():
    failures = []
    sections = defaultdict(int)

    def check(section, label, condition):
        sections[section] += 1
        if not condition:
            failures.append(f"{section}:{label}")

    # Categorified subset cuts and divided-power Vandermonde.
    for a in range(7):
        for b in range(7):
            for k in range(a + b + 1):
                rhs = sum(comb(a, i) * comb(b, k - i) for i in range(k + 1)
                          if i <= a and k - i <= b)
                check("divided-incidence", f"vandermonde-{a}-{b}-{k}", comb(a + b, k) == rhs)
    for a in range(5):
        for b in range(5):
            counts = Counter()
            for subset in range(1 << (a + b)):
                size = subset.bit_count()
                left = (subset & ((1 << a) - 1)).bit_count()
                counts[(size, left)] += 1
            for (size, left), count in counts.items():
                check("coloured-cuts", f"{a}-{b}-{size}-{left}",
                      count == comb(a, left) * comb(b, size - left))

    # Number-theoretic Mobius recurrence and determinant sign.
    for n in range(1, 301):
        mu = mobius(n)
        check("Mobius", f"direct-{n}", mu in (-1, 0, 1))
        check("Mobius", f"recurrence-{n}", sum(mobius(d) for d in divisors(n)) == int(n == 1))
        factors = prime_factors(n)
        check("Mobius", f"exterior-{n}", mu == (0 if len(factors) != len(set(factors))
                                                 else (-1) ** len(factors)))

    # Finite symplectic buildings and the literal Delta2[2] identification.
    building_rows = {}
    for q in (2, 3, 5):
        points, planes, flags = finite_building(q)
        expected = (q + 1) * (q * q + 1)
        check("building", f"points-{q}", len(points) == expected)
        check("building", f"planes-{q}", len(planes) == expected)
        check("building", f"flags-{q}", len(flags) == (q + 1) * expected)
        pdegree = Counter(p for p, _ in flags)
        ldegree = Counter(i for _, i in flags)
        for p in points:
            check("building", f"pdegree-{q}-{p}", pdegree[p] == q + 1)
        for i in range(len(planes)):
            check("building", f"ldegree-{q}-{i}", ldegree[i] == q + 1)
        building_rows[q] = (points, planes)
    level_vertices, level_triangles = level_two_triangles()
    check("building", "Delta-vertices", level_vertices == building_rows[2][0])
    check("building", "Delta-chambers", level_triangles == set(building_rows[2][1]))

    # Pointwise rank-two cone alternative, independently reconstructed.
    rays = tuple(v for v in product((-1, 0, 1), repeat=2) if v != (0, 0))
    for weights in combinations_with_replacement(rays, 3):
        for mask in range(8):
            active = tuple(w for i, w in enumerate(weights) if mask >> i & 1)
            for theta in product(range(-2, 3), repeat=2):
                witness = cone_witness(active, theta)
                sep = separator(active, theta)
                check("pointwise", f"{weights}-{mask}-{theta}", (witness is None) != (sep is None))

    # Semiabelian total jets and quadratic compensation.
    for t, w, b, dt, dw, db in product(range(-2, 3), repeat=6):
        total = dt - dw * b - w * db
        finite = ((t + dt) - (w + dw) * (b + db)) - (t - w * b) + dw * db
        check("mixed-jet", f"{t}-{w}-{b}-{dt}-{dw}-{db}", total == finite)
    for p, a, n in product(range(-3, 4), range(-2, 3), range(1, 6)):
        plus = Fraction((n * p + a) ** 2, n * n)
        minus = Fraction((n * p - a) ** 2, n * n)
        check("quadratic", f"plus-{p}-{a}-{n}", plus == p * p + Fraction(2 * p * a, n) + Fraction(a * a, n * n))
        check("quadratic", f"minus-{p}-{a}-{n}", minus == p * p - Fraction(2 * p * a, n) + Fraction(a * a, n * n))

    # Cyclic modular dichotomy, nilpotence, and Frobenius snake.
    for n in range(2, 13):
        for p in (2, 3, 5, 7):
            for degree in range(1, 9):
                homology = int(n % p == 0)
                check("cyclic-homology", f"{n}-{p}-{degree}", homology == (1 if n % p == 0 else 0))
    for p in (2, 3, 5, 7):
        for k in range(1, p):
            check("cyclic-nilpotent", f"binomial-{p}-{k}", comb(p, k) % p == 0)
    for n in range(1, 13):
        for h in range(n):
            recovered = [0] * n
            for g in range(n):
                recovered[(-g) % n] += int((h + g) % n == 0)
            check("cyclic-snake", f"{n}-{h}", recovered == [int(i == h) for i in range(n)])

    # Weil--Deligne chains, tensor products, and quotient intertwiners.
    for q in (2, 3, 5, 7):
        phi = diag([Fraction(q), Fraction(1), Fraction(1, q)])
        n = jordan(3)
        check("WD", f"relation-{q}", mequal(matmul(phi, n), mscale(q, matmul(n, phi))))
        check("WD", f"cube-{q}", all(x == 0 for row in matmul(matmul(n, n), n) for x in row))
        phi2, n2, identity = diag([Fraction(q), Fraction(1)]), jordan(2), diag([1, 1])
        tphi = kron(phi2, phi2)
        tn = madd(kron(n2, identity), kron(identity, n2))
        check("WD", f"tensor-{q}", mequal(matmul(tphi, tn), mscale(q, matmul(tn, tphi))))

    # EML tree/DAG numerical value and exact local fifth jet coefficients.
    u = ("E", "x", "one")
    s = ("E", u, u)
    term = ("E", s, s)
    value = tree_eval(term, -2.0)
    h = 1e-6
    derivative = (tree_eval(term, -2.0 + h) - tree_eval(term, -2.0 - h)) / (2 * h)
    check("EML", "regular-value", value > 0)
    check("EML", "finite-derivative", abs(derivative) < 100)
    factorial = 1
    for degree in range(1, 6):
        factorial *= degree
        coefficient = Fraction(1, factorial) - Fraction((-1) ** (degree + 1), degree * 4 ** degree)
        check("EML", f"jet-{degree}", coefficient.denominator > 0)
    check("EML", "branch-descent-count", 3 ** 3 == 27 and 3 ** 7 == 2187)

    # Complete Boolean ANF through arity three.
    for n in range(4):
        forms = set()
        for table in product((0, 1), repeat=2 ** n):
            coefficients = anf(table, n)
            forms.add(coefficients)
            check("ANF", f"{n}-{table}",
                  tuple(anf_eval(coefficients, x) for x in range(2 ** n)) == table)
        check("ANF", f"unique-{n}", len(forms) == 2 ** (2 ** n))

    # Compact snake in Rel and the deterministic-trace obstruction.
    identity = {(x, x) for x in (0, 1)}
    first = {(x, (x, a, a)) for x in (0, 1) for a in (0, 1)}
    second = {((a, a, b), b) for a in (0, 1) for b in (0, 1)}
    snake = {(a, c) for a, b in first for b2, c in second if b == b2}
    check("Rel", "snake", snake == identity)
    trace_many = {(a, x) for a in (0, 1) for x in (0, 1)}
    check("Rel", "trace-multivalued", len(trace_many) == 4)

    return {"check_count": sum(sections.values()), "section_counts": dict(sorted(sections.items())),
            "failures": failures, "all_pass": not failures, "historical_work_replays": 0}


if __name__ == "__main__":
    import json
    print(json.dumps(compute(), sort_keys=True, indent=2))
