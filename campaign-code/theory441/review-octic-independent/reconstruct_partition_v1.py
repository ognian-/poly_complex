"""Independent fixed-lattice reconstruction; no author implementation imports.

Run with the repository Sage wrapper. Coordinates use recursive Chow splitting,
and saturation is certified by integer duals plus independently averaged traces.
"""
from pathlib import Path
from itertools import product
from functools import lru_cache
import json
import hashlib
from sage.all import ZZ, QQ, matrix, vector, prod

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "octic"
raw = (BASE / "partition-arithmetic-output-v1.json").read_bytes()
packet = json.loads(raw)
small = list(product(range(7), repeat=3))
triples = list(product(range(8), repeat=3))
pos = {t: i for i, t in enumerate(small)}
h = vector(ZZ, [0]*343 + [1])


@lru_cache(None)
def split(t):
    if 7 not in t:
        v = vector(ZZ, 344)
        v[pos[t]] = 1
        return v
    j = t.index(7)
    return h - sum((split(t[:j] + (u,) + t[j+1:]) for u in range(7)), vector(ZZ, 344))


units = list(range(1, 16, 2))
signs = (1, 1, -1, 1, 1, -1)
results = []
for row in packet["cases"]:
    p = tuple(int(signs[i] == signs[j]) for i, j in row["partition"])
    # Derive permutations by multiplying literal slope exponents in Z/16.
    maps = {}
    for g in units:
        lookup = []
        for parity in p:
            exponents = [2*t + parity for t in range(8)]
            lookup.append([exponents.index(g*e % 16) for e in exponents])
        maps[g] = {t: tuple(lookup[j][t[j]] for j in range(3)) for t in triples}
    for t in triples:
        assert all(signs[i] * (-1)**p[k] + signs[j] == 0
                   for k, (i, j) in enumerate(row["partition"]))
        assert len({maps[g][t] for g in units}) == 8
    visited = set()
    orbits = []
    for t in triples:
        if t not in visited:
            orbit = sorted({maps[g][t] for g in units})
            orbits.append(orbit)
            visited.update(orbit)
    O = matrix(ZZ, [sum((split(t) for t in o), vector(ZZ, 344)) for o in orbits])
    F = matrix(ZZ, row["fixed_basis"])
    V = matrix(ZZ, row["integral_fixed_coordinate_duals"])
    C = matrix(ZZ, row["orbit_coordinates_in_fixed_basis"])
    assert O == C*F
    assert F*V.transpose() == matrix.identity(ZZ, F.nrows())
    traces = []
    for g in units:
        A = matrix(ZZ, [split(maps[g][t]) for t in small] + [h])
        assert F*A == F
        traces.append(int(A.trace()))
    assert sum(traces) == 8*F.nrows()
    # The integral coordinate dual proves F is primitive in Z^344.
    # Its fixed rank equals the independently computed rational fixed dimension.
    assert traces == [row["trace_by_galois_unit"][str(g)] for g in units]
    actual_image = C.row_module().basis_matrix()
    factors = [int(x) for x in actual_image.elementary_divisors()]
    assert factors == row["orbit_image_smith_factors"]
    assert prod(factors) == row["orbit_image_index"]
    supplied_image = matrix(ZZ, row["orbit_image_basis"])
    lifts = matrix(ZZ, row["orbit_image_basis_lifts"])
    assert lifts*C == supplied_image
    assert supplied_image.row_module() == actual_image.row_module()
    hc = h*V.transpose()
    assert hc*F == h
    image_coordinates = hc*actual_image.change_ring(QQ).inverse()
    order = image_coordinates.denominator()
    enlarged = C.stack(matrix(ZZ, [hc])).row_module().basis_matrix()
    plus_factors = [int(x) for x in enlarged.elementary_divisors()]
    results.append({
        "partition": row["partition"], "slope_parities": p,
        "plane_count": len(triples), "actual_orbits": len(orbits),
        "fixed_rank": F.nrows(), "trace_list": traces,
        "recursive_Chow_coordinates_match_all_orbits": True,
        "fixed_saturated_by_integer_dual_and_trace_dimension": True,
        "orbit_image_smith": factors, "orbit_image_index": int(prod(factors)),
        "h_square_order_in_quotient": int(order),
        "orbit_plus_h_square_smith": plus_factors,
        "orbit_plus_h_square_index": int(prod(plus_factors)),
        "source_primitivity_dependency": "DS2016 Corollary1.6, smooth three-binary-form receiver",
        "ambient_full_Chow_descent_claim": False
    })
assert [(r["fixed_rank"], r["orbit_image_index"], r["orbit_plus_h_square_index"])
        for r in results] == [(35, 1, 1), (43, 16, 2)]
out = {"schema": "Theory441IndependentOcticPartitionReview-v1",
       "status": "PASS", "automatic_promotions": 0, "cases": results,
       "input_sha256": hashlib.sha256(raw).hexdigest(),
       "author_code_imports": 0, "new_groebner_replays": 0}
(HERE / "partition-reconstruction-output-v1.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({"status": "PASS", "results": [
    {k: r[k] for k in ("fixed_rank", "orbit_image_index", "h_square_order_in_quotient",
                      "orbit_plus_h_square_index")} for r in results]}))
