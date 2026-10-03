"""Bounded exact local algebra controls; not certification of source theorems."""
import json


def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def neg(a):
    return {k: -v for k, v in a.items()}


def mul(a, b, order):
    out = {}
    for (i, j, s), v in a.items():
        for (k, l, t), w in b.items():
            if s + t < order:
                key = (i + k, j + l, s + t)
                out[key] = out.get(key, 0) + v * w
    return {k: v for k, v in out.items() if v}


def e(a):
    return {k: (k[0] + k[1]) * v for k, v in a.items() if k[0] + k[1]}


def r(a):
    return {k: (k[1] - k[0]) * v for k, v in a.items() if k[1] != k[0]}


def d1(f, p, order):
    return r(f), neg(mul(p, e(f), order))


def d2(pair, p, order):
    a, b = pair
    return add(mul(p, e(a), order), r(b))


one = {(0, 0, 0): 1}
checks = 0
for order in range(1, 6):
    u = {(k, k, k): 1 for k in range(order)}
    ui = add(one, {(1, 1, 1): -1}) if order > 1 else one
    assert mul(u, ui, order) == one
    assert not r(u)
    for i in range(6):
        for j in range(6):
            f = {(i, j, 0): 1}
            g = {(j, i + 1, 0): 2}
            old = d1(f, one, order)
            assert (old[0], mul(u, old[1], order)) == d1(f, u, order)
            assert d2((f, mul(u, g, order)), u, order) == mul(u, d2((f, g), one, order), order)
            assert not d2(d1(f, u, order), u, order)
            checks += 1

# Finite product-ring control: equality of star-observed products is not zero.
a, b = (3, 0), (3, 2)
ab = tuple(x * y % 9 for x, y in zip(a, b))
ab_star = tuple(x * y % 9 for x, y in zip(a, reversed(b)))
b_star_a = tuple(x * y % 9 for x, y in zip(reversed(b), a))
assert ab == (0, 0)
assert ab_star == b_star_a == (6, 0)
print(json.dumps({
    "schema": "SeptemberBoundedAlgebraControl-v1",
    "phase": "PhaseEZ", "passed": True,
    "truncated_formal_unit_cases": checks,
    "orders": [1, 2, 3, 4, 5],
    "coefficient_ring": "Z[x,y,s]/(s^N), exact integer dictionaries",
    "verified": ["u inverse modulo s^N", "R(u)=0", "both cochain squares", "d2 d1=0"],
    "product_ring_hostile": {"ab": ab, "ab_star": ab_star, "b_star_a": b_star_a},
    "nonclaims": ["No completed-cohomology theorem", "No general source theorem verification", "No analytic import or atlas binding"],
    "automatic_promotions": 0
}, indent=2))
