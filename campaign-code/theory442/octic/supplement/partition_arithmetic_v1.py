"""Actual arithmetic plane lattices for the two sign types of a Fermat octic.

Source: Degtyarev--Shimada, JMSJ68 (2016), Cor1.6 and Thm2.2.
New receiver: the partition (01)(25)(34), with three same-sign pairs.
Run with: bash campaign-code/theory361/run-python.sh THIS_FILE
"""
from itertools import product
from pathlib import Path
import hashlib
import json
import time
from sage.all import ZZ, QQ, CyclotomicField, PolynomialRing, matrix, vector, prod

P = Path(__file__).resolve().parent
started = time.time()
E = CyclotomicField(16, "eta")
eta = E.gen()
R = PolynomialRing(E, names=tuple("x%d" % j for j in range(6)))
x = R.gens()
signs = (1, 1, -1, 1, 1, -1)
F = sum(signs[j] * x[j] ** 8 for j in range(6))
units = tuple(range(1, 16, 2))
triples = tuple(product(range(8), repeat=3))
small = tuple(product(range(7), repeat=3))
positions = {t: i for i, t in enumerate(small)}
h = vector(ZZ, [0] * 343 + [1])


def coordinates(t):
    """Actual Chow splitting: sum over any one slope equals h^2."""
    k = sum(a == 7 for a in t)
    v = vector(ZZ, 344)
    for u in product(*(range(7) if a == 7 else [a] for a in t)):
        v[positions[u]] = (-1) ** k
    v[343] = (1 - (-7) ** k) // 8
    return v


C = {t: coordinates(t) for t in triples}
for j in range(3):
    for tail in product(range(8), repeat=2):
        ts = [tuple(list(tail[:j]) + [k] + list(tail[j:])) for k in range(8)]
        assert sum((C[t] for t in ts), vector(ZZ, 344)) == h


def compute(partition):
    # slope eta^(2t+parity); parity1 exactly when coefficients have equal sign.
    parity = tuple(int(signs[i] == signs[j]) for i, j in partition)

    def exponent(j, t):
        return 2 * t[j] + parity[j]

    def action(g, t):
        return tuple(((g * exponent(j, t) - parity[j]) // 2) % 8 for j in range(3))

    def equations(t):
        return tuple(x[i] - eta ** exponent(k, t) * x[j] for k, (i, j) in enumerate(partition))

    assert sum(parity) in (1, 3)
    for t in triples:
        substitution = {x[i]: eta ** exponent(k, t) * x[j] for k, (i, j) in enumerate(partition)}
        assert F.subs(substitution) == 0
        assert sum(action(g, t) == t for g in units) == 1
        for g in units:
            for g2 in units:
                assert action(g, action(g2, t)) == action(g * g2 % 16, t)
    # Deliberate wrong parity in the first same-sign pair gives a nonzero F.
    jwrong = next(j for j, p in enumerate(parity) if p)
    wrong = {x[i]: eta ** (parity[k] - int(k == jwrong)) * x[j]
             for k, (i, j) in enumerate(partition)}
    assert F.subs(wrong) != 0

    unused = set(triples)
    orbits = []
    while unused:
        t = min(unused)
        orbit = sorted({action(g, t) for g in units})
        assert len(orbit) == 8
        orbits.append(orbit)
        unused -= set(orbit)
    O = matrix(ZZ, [sum((C[t] for t in orbit), vector(ZZ, 344)) for orbit in orbits])
    image = O.row_module()
    fixed = image.saturation()
    FB = fixed.basis_matrix()
    Ocoordinates = matrix(ZZ, [fixed.coordinate_vector(r) for r in O.rows()])
    image_basis, image_lifts = Ocoordinates.hermite_form(transformation=True, include_zero_rows=False)
    assert image_lifts * Ocoordinates == image_basis
    factors = [int(a) for a in image_basis.elementary_divisors() if a]
    fixed_hnf, fixed_duals = FB.transpose().hermite_form(transformation=True, include_zero_rows=False)
    assert fixed_hnf == matrix.identity(ZZ, FB.nrows())
    assert FB * fixed_duals.transpose() == fixed_hnf

    traces = []
    for g in units:
        A = matrix(ZZ, [C[action(g, t)] for t in small] + [h])
        assert FB * A == FB
        slope_fixed = [sum(((g * (2 * u + p) - p) // 2) % 8 == u for u in range(8)) for p in parity]
        source_trace = 1 + prod(n - 1 for n in slope_fixed)
        assert A.trace() == source_trace
        traces.append(int(source_trace))
    assert sum(traces) // 8 == FB.nrows()

    # All 64 orbit schemes descend: intersection of distinct prime linear ideals.
    # One literal seed ideal is reconstructed, including its multiplicities.
    seed_orbit = orbits[0]
    I = R.ideal(equations(seed_orbit[0]))
    for t in seed_orbit[1:]:
        I = I.intersection(R.ideal(equations(t)))
    gb = I.groebner_basis()
    assert all(c in QQ for f in gb for c in f.coefficients())
    assert I.reduce(F) == 0
    hp = I.hilbert_polynomial()
    assert 2 * hp[2] == 8

    return {
        "partition": [list(p) for p in partition],
        "same_sign_pair_count": sum(parity),
        "slope_exponent_parity": list(parity),
        "literal_plane_count": 512,
        "arithmetic_orbit_count": 64,
        "all_scheme_stabilizers_trivial": True,
        "fixed_rank": int(FB.nrows()),
        "trace_by_galois_unit": dict(zip(map(str, units), traces)),
        "orbit_image_index": int(prod(factors)),
        "orbit_image_smith_factors": factors,
        "fixed_basis": [list(map(int, r)) for r in FB.rows()],
        "orbit_seeds": [list(o[0]) for o in orbits],
        "orbit_coordinates_in_fixed_basis": [list(map(int, r)) for r in Ocoordinates.rows()],
        "orbit_image_basis": [list(map(int, r)) for r in image_basis.rows()],
        "orbit_image_basis_lifts": [list(map(int, r)) for r in image_lifts.rows()],
        "integral_fixed_coordinate_duals": [list(map(int, r)) for r in fixed_duals.rows()],
        "seed_rational_ideal": [str(f) for f in gb],
        "seed_hilbert_polynomial": str(hp),
        "seed_degree": 8,
        "seed_reduced_by_distinct_prime_intersection": True,
        "wrong_parity_containment_rejected": True,
        "rational_fixed_span_is_orbit_span": "Reynolds averaging over Q",
        "integral_fixed_lattice_is_saturation": "Fixed kernel in a free integral lattice is saturated",
    }


out = {
    "schema": "Theory441OcticPartitionArithmetic-v1",
    "automatic_promotions": 0,
    "native_ports": 0,
    "source_known": "Primitive plane lattice of rank344 for each fixed partition",
    "receiver": "x0^8+x1^8-x2^8+x3^8+x4^8-x5^8=0 over Q",
    "arithmetic_field": "Q(zeta16)",
    "cases": [
        compute(((0, 1), (2, 3), (4, 5))),
        compute(((0, 1), (2, 5), (3, 4))),
    ],
    "nonclaims": [
        "No mixed Aoki+plane saturation.",
        "No classification of all integral Chow descent.",
        "No novelty certification.",
        "No arithmetic field result inferred solely from period coefficient Galois action.",
    ],
}
assert out["cases"][0]["fixed_rank"] == 35
assert out["cases"][0]["orbit_image_index"] == 1
out["elapsed_seconds"] = time.time() - started
out["producer_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
out["status"] = "PASS"
(P / "partition-arithmetic-output-v1.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({"status": "PASS", "cases": [
    {k: row[k] for k in ("partition", "fixed_rank", "orbit_image_index", "orbit_image_smith_factors")}
    for row in out["cases"]
], "seconds": out["elapsed_seconds"]}))
