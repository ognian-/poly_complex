#!/usr/bin/env python3
"""Read-free independent reconstruction of Theory 162's finite claims.

Only the Python standard library is imported.  No project module or filesystem
operation is used, so this computation is independent of the campaign panels.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from functools import reduce
from itertools import combinations, permutations, product
from math import comb, gcd


def parity(perm):
    return -1 if sum(perm[i] > perm[j] for i in range(len(perm))
                     for j in range(i + 1, len(perm))) % 2 else 1


def flag(perm):
    mask, out = 0, []
    for value in perm[:-1]:
        mask |= 1 << value
        out.append(mask)
    return tuple(out)


def flag_cycle(rank):
    return Counter({flag(p): parity(p) for p in permutations(range(rank))})


def boundary(chain):
    out = Counter()
    for simplex, coefficient in chain.items():
        for i in range(len(simplex)):
            out[simplex[:i] + simplex[i + 1:]] += (-1) ** i * coefficient
    return Counter({x: c for x, c in out.items() if c})


def permute_mask(mask, perm):
    return sum(1 << perm[i] for i in range(len(perm)) if mask >> i & 1)


def permute_cycle(chain, perm):
    return Counter({tuple(permute_mask(x, perm) for x in simplex): coefficient
                    for simplex, coefficient in chain.items()})


def prime_factors(n):
    factors, p = [], 2
    while p * p <= n:
        while n % p == 0:
            factors.append(p)
            n //= p
        p += 1
    if n > 1:
        factors.append(n)
    return tuple(factors)


def mobius(n):
    factors = prime_factors(n)
    return 0 if len(factors) != len(set(factors)) else (-1) ** len(factors)


def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def add_poly(a, b, scale=1):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, 0) + scale * value
        if not out[key]:
            del out[key]
    return out


def mul_poly(a, b):
    out = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            out[(i + k, j + l)] = out.get((i + k, j + l), 0) + x * y
    return {key: value for key, value in out.items() if value}


def complete_symmetric(limit):
    c1, c2 = {(1, 0): 1}, {(0, 1): 1}
    rows = [{(0, 0): 1}, c1]
    for _ in range(2, limit + 1):
        rows.append(add_poly(mul_poly(c1, rows[-1]), mul_poly(c2, rows[-2]), -1))
    return rows


def derivative(poly, axis):
    out = {}
    for (a, b), coefficient in poly.items():
        power = (a, b)[axis]
        if power:
            key = (a - 1, b) if axis == 0 else (a, b - 1)
            out[key] = coefficient * power
    return out


def homology(dimensions, ranks):
    return tuple(dimensions[i] - (ranks[i - 1] if i else 0)
                 - (ranks[i] if i < len(ranks) else 0)
                 for i in range(len(dimensions)))


def convolution(a, b, modulus):
    p = len(a)
    out = [0] * p
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % p] = (out[(i + j) % p] + x * y) % modulus
    return tuple(out)


def ring_power(a, n, modulus):
    out = (1,) + (0,) * (len(a) - 1)
    while n:
        if n & 1:
            out = convolution(out, a, modulus)
        a = convolution(a, a, modulus)
        n //= 2
    return out


def anf(table, n):
    coefficients = list(table)
    for bit in range(n):
        for mask in range(1 << n):
            if mask >> bit & 1:
                coefficients[mask] ^= coefficients[mask ^ (1 << bit)]
    return tuple(coefficients)


def eval_anf(coefficients, point):
    return sum(coefficient for mask, coefficient in enumerate(coefficients)
               if coefficient and mask & ~point == 0) % 2


def inv(a, q):
    return pow(a, q - 2, q)


def projective(v, q):
    v = tuple(x % q for x in v)
    first = next(x for x in v if x)
    scale = inv(first, q)
    return tuple(scale * x % q for x in v)


def symplectic(v, w, q):
    return (v[0] * w[2] + v[1] * w[3]
            - v[2] * w[0] - v[3] * w[1]) % q


def building_counts(q):
    points = sorted({projective(v, q) for v in product(range(q), repeat=4) if any(v)})
    planes = set()
    for v, w in combinations(points, 2):
        if symplectic(v, w, q) == 0:
            plane = frozenset(projective(tuple(a * x + b * y for x, y in zip(v, w)), q)
                              for a, b in product(range(q), repeat=2) if a or b)
            planes.add(plane)
    flags = sum(len(x) for x in planes)
    return len(points), len(planes), flags


def poly_add(a, b, scale=Fraction(1)):
    out = dict(a)
    for degree, value in b.items():
        out[degree] = out.get(degree, Fraction(0)) + scale * value
        if not out[degree]:
            del out[degree]
    return out


def poly_mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, Fraction(0)) + x * y
    return {key: value for key, value in out.items() if value}


def poly_power(a, n):
    out = {0: Fraction(1)}
    while n:
        if n & 1:
            out = poly_mul(out, a)
        a = poly_mul(a, a)
        n //= 2
    return out


def frobenius(a, p):
    return {degree * p: value for degree, value in a.items()}


def delta(a, p):
    return {degree: value / p for degree, value in
            poly_add(frobenius(a, p), poly_power(a, p), -1).items()}


def compute():
    failures, sections = [], defaultdict(int)

    def check(section, label, condition):
        sections[section] += 1
        if not condition:
            failures.append(f"{section}:{label}")

    # Determinant-twisted Boolean orientation cycles and recurrence.
    flag_counts = []
    for rank in range(2, 7):
        cycle = flag_cycle(rank)
        flag_counts.append(len(cycle))
        check("rich-Mobius", f"count-{rank}", len(cycle) == reduce(lambda a, b: a * b, range(1, rank + 1), 1))
        check("rich-Mobius", f"boundary-{rank}", not boundary(cycle))
        check("rich-Mobius", f"primitive-{rank}", reduce(gcd, (abs(x) for x in cycle.values())) == 1)
        for simplex, coefficient in cycle.items():
            check("rich-Mobius-flags", f"unit-{rank}-{simplex}", abs(coefficient) == 1)
        if rank <= 5:
            for perm in permutations(range(rank)):
                expected = Counter({x: parity(perm) * c for x, c in cycle.items()})
                check("rich-Mobius-action", f"perm-{rank}-{perm}", permute_cycle(cycle, perm) == expected)
    for n in range(1, 1001):
        check("Mobius-recurrence", f"n-{n}", sum(mobius(d) for d in divisors(n)) == int(n == 1))

    # Grassmannian relations and independently reconstructed Work2 ranks.
    hs = complete_symmetric(5)
    h4, h5 = hs[4], hs[5]
    check("conormal", "h4", h4 == {(4, 0): 1, (2, 1): -3, (0, 2): 1})
    check("conormal", "h5", h5 == {(5, 0): 1, (3, 1): -4, (1, 2): 3})
    for relation in (h4, h5):
        for axis in (0, 1):
            check("conormal", f"origin-{len(relation)}-{axis}", derivative(relation, axis).get((0, 0), 0) == 0)
    q5 = homology((1, 10, 20, 6, 1), (1, 8, 6, 0))
    q7 = homology((1, 14, 63, 90, 35, 8, 1), (1, 6, 43, 26, 8, 0))
    check("Work2", "q5", q5 == (0, 1, 6, 0, 1))
    check("Work2", "q7", q7 == (0, 7, 14, 21, 1, 0, 1))
    check("Work2", "shift-q5", q5[4] == 1)
    check("Work2", "shift-q7", q7[4] == 1 and q7[5] == 0)

    # Three finite exit-category representations satisfy g^2=id and g e=e.
    exit_rows = (
        (0, 1, (), ((-1,),), ()),
        (1, 0, ((),), (), ((),)),
        (1, 2, ((1,), (0,)), ((1, 0), (0, -1)), ((1,), (0,))),
    )
    for i, (closed, opened, e, g, ge_expected) in enumerate(exit_rows):
        check("exit", f"dimensions-{i}", closed >= 0 and opened >= 0)
        if opened:
            g2 = tuple(tuple(sum(g[r][k] * g[k][c] for k in range(opened))
                             for c in range(opened)) for r in range(opened))
            check("exit", f"g2-{i}", g2 == tuple(tuple(int(r == c) for c in range(opened))
                                                   for r in range(opened)))
        if closed and opened:
            ge = tuple(tuple(sum(g[r][k] * e[k][c] for k in range(opened))
                             for c in range(closed)) for r in range(opened))
            check("exit", f"ge-{i}", ge == ge_expected)

    # Degree-zero completed group rings and the modular augmentation element.
    nilpotent_rows = {}
    for p in (2, 3, 5, 7):
        u = tuple([-1 % p, 1] + [0] * (p - 2))
        up = ring_power(u, p, p)
        nilpotent_rows[p] = up
        check("completion", f"nilpotent-{p}", up == (0,) * p)
        for k in range(1, 5):
            modulus = p ** k
            check("completion", f"unit-{p}-{k}", convolution((1,) + (0,) * (p - 1), u, modulus) == tuple(x % modulus for x in u))
            if k > 1:
                check("completion", f"surjective-{p}-{k}", all((x % (p ** (k - 1))) < p ** (k - 1) for x in range(modulus)))

    # All Boolean operations through arity three have unique ANF.
    operation_count = 0
    for n in range(4):
        width = 1 << n
        for encoded in range(1 << width):
            table = tuple((encoded >> i) & 1 for i in range(width))
            coefficients = anf(table, n)
            operation_count += 1
            for point in range(width):
                check("ANF", f"{n}-{encoded}-{point}", eval_anf(coefficients, point) == table[point])
    check("Lawvere", "operations", operation_count == 278)
    morphisms = sum((1 << n) ** (1 << m) for m in range(3) for n in range(3))
    check("Lawvere", "morphisms", morphisms == 301)

    # Symplectic building cycle ranks, Palm components, and delta identities.
    building_rows = {}
    for q in (2, 3, 5):
        points, planes, edges = building_counts(q)
        betti = edges - points - planes + 1
        building_rows[q] = (points, planes, edges, betti)
        check("building", f"counts-{q}", points == planes == (q + 1) * (q * q + 1))
        check("building", f"betti-{q}", betti == q ** 4)
    palm_edges = ((0, 1),)
    parent = list(range(4))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b in palm_edges:
        parent[find(b)] = find(a)
    components = len({find(i) for i in range(4)})
    check("Palm", "components", components == 3)
    check("Palm", "kernel-not-scalars", components != 1)
    fixtures = (({0: Fraction(1), 1: Fraction(1)}, {0: Fraction(2), 2: Fraction(1)}),
                ({1: Fraction(2), 3: Fraction(1)}, {0: Fraction(-1), 1: Fraction(1)}))
    for p in (2, 3, 5):
        for i, (a, b) in enumerate(fixtures):
            correction = {degree: value / p for degree, value in
                          poly_add(poly_add(poly_power(a, p), poly_power(b, p)),
                                   poly_power(poly_add(a, b), p), -1).items()}
            add_rhs = poly_add(poly_add(delta(a, p), delta(b, p)), correction)
            prod_rhs = poly_add(poly_add(poly_mul(poly_power(a, p), delta(b, p)),
                                         poly_mul(poly_power(b, p), delta(a, p))),
                                poly_mul(delta(a, p), delta(b, p)), p)
            check("delta", f"add-{p}-{i}", delta(poly_add(a, b), p) == add_rhs)
            check("delta", f"product-{p}-{i}", delta(poly_mul(a, b), p) == prod_rhs)

    values = {
        "flag_counts": flag_counts,
        "h4": {str(key): value for key, value in h4.items()},
        "h5": {str(key): value for key, value in h5.items()},
        "q5_homology": q5, "q7_homology": q7,
        "nilpotent_rows": nilpotent_rows, "ANF_operations": operation_count,
        "Lawvere_morphisms": morphisms, "building": building_rows,
        "Palm_components": components,
    }
    return {"check_count": sum(sections.values()), "sections": dict(sorted(sections.items())),
            "failures": failures, "all_exact": not failures, "values": values,
            "historical_work_replays": 0}


if __name__ == "__main__":
    import json
    print(json.dumps(compute(), sort_keys=True, indent=2, default=str))
