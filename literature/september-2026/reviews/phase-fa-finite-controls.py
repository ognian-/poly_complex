"""Exact local controls, not verification of PDE or slice-surface theorems."""
import itertools
import json


def q(v):
    x, y, z = v
    return (x * y + x + y + z) % 2


def add(a, b):
    return tuple((x + y) % 2 for x, y in zip(a, b))


def polar(a, b):
    return (q(add(a, b)) - q(a) - q(b)) % 2


u, w, v = (1, 0, 0), (0, 1, 0), (0, 0, 1)
vectors = list(itertools.product(range(2), repeat=3))
assert all(polar(v, t) == 0 for t in vectors)
assert all(q(add(t, v)) == (q(t) + 1) % 2 for t in vectors)
assert polar(u, w) == polar(u, add(w, v)) == 1
assert q(u) * q(w) == 1
assert q(u) * q(add(w, v)) == 0

# E={(x,y) in Z²:x+y even} has basis (1,1),(0,2), index2, rank2.
representatives = [(a, a + 2 * b) for a, b in itertools.product(range(2), repeat=2)]
def in_twice_even_lattice(t):
    x, y = t
    return x % 2 == y % 2 == 0 and (x // 2 + y // 2) % 2 == 0
assert len(representatives) == 4
assert all(not in_twice_even_lattice((a[0]-b[0], a[1]-b[1]))
           for i, a in enumerate(representatives) for b in representatives[i+1:])
images = {tuple(x % 2 for x in t) for t in representatives}
assert len(images) == 2
assert not in_twice_even_lattice((0, 2))
assert (0 % 2, 2 % 2) == (0, 0)

# Extremal coupled ODE: W'=2yW for the coefficient2K, not K.
K, c, rho, y = 2, 1, 3, 4
dy, drho = y*y - K*rho - c*c, rho*y
W = y*y - 2*K*rho - c*c
assert W > 0 and y > c
assert 2*y*dy - 2*K*drho == 2*y*W
wrong_W = y*y - K*rho - c*c
assert 2*y*dy - K*drho != 2*y*wrong_W
print(json.dumps({
    "schema": "SeptemberBoundedAlgebraControl-v1", "phase": "PhaseFA",
    "passed": True, "radical_vectors_checked": len(vectors),
    "arf_before": 1, "arf_after": 0,
    "even_lattice": {"index": 2, "rank": 2, "E_mod_2E_size": 4,
                     "image_E_in_M_mod_2M_size": 2,
                     "lost_nonzero_E_mod_2E_class": [0, 2]},
    "compression_invariant": {"W": W, "derivative": 2*y*W,
                              "wrong_coefficient_rejected": True},
    "nonclaims": ["No geometric theorem disproof or certification",
                  "No completed two-adic lifting theorem",
                  "No PDE existence or blow-up certification"],
    "automatic_promotions": 0
}, indent=2))
