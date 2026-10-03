"""Finite exact controls, not proofs of the unbounded source families."""
from itertools import combinations, product
import json


def phase_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def phase_mul(a, b):
    # w=zeta_6 satisfies w^2=w-1.
    return (a[0]*b[0]-a[1]*b[1],
            a[0]*b[1]+a[1]*b[0]+a[1]*b[1])


def phase_conj(a):
    return (a[0]+a[1], -a[1])


def convolution_norm(packet):
    result = {}
    for tx, ty in product(range(3), repeat=2):
        value = (0, 0)
        for x, y in product(range(3), repeat=2):
            term = phase_mul(packet[x, y],
                             phase_conj(packet[(x-tx) % 3, (y-ty) % 3]))
            value = phase_add(value, term)
        result[tx, ty] = value
    return result


def hadamard_control():
    quadratic = [0, 1, -1]
    packet = {}
    for x, y in product(range(3), repeat=2):
        if x == y == 0:
            value = (1, 0)
        elif y == 0:
            value = (0, 1)
        elif x == 0:
            value = (1, -1)
        else:
            value = (quadratic[x]*quadratic[y], 0)
        packet[x, y] = value
    norm = convolution_norm(packet)
    assert norm[0, 0] == (9, 0)
    assert all(value == (0, 0) for index, value in norm.items()
               if index != (0, 0))
    wrong = dict(packet)
    for y in (1, 2):
        wrong[0, y] = (0, 1)
    wrong_norm = convolution_norm(wrong)
    failed_offsets = [list(index) for index, value in wrong_norm.items()
                      if index != (0, 0) and value != (0, 0)]
    assert failed_offsets
    return {"q": 3, "coefficient_ring": "Z[w]/(w^2-w+1)",
            "norm_identity_coefficient": list(norm[0, 0]),
            "off_identity_zero_count": 8,
            "erased_border_phase_failed_offsets": failed_offsets}


def native_stabilizer_control(m):
    q = 3
    xs = list(product(range(q), repeat=m))
    points = [x+(z,) for x in xs for z in range(q)]
    zero = (0,)*(m+1)
    elements = [(s, b) for s in (1, -1) for b in xs]

    def fixes(element, point):
        s, b = element
        x, z = point[:-1], point[-1]
        return (all((s*a) % q == a for a in x)
                and (s*(z+sum(bi*xi for bi, xi in zip(b, x)))) % q == z)

    tested = 0
    for k in range(1, m+1):
        for other in combinations([p for p in points if p != zero], k-1):
            fixed_points = (zero,) + other
            intersection = [e for e in elements
                            if all(fixes(e, p) for p in fixed_points)]
            assert len(intersection) > 1
            tested += 1
    basis = tuple(tuple(int(i == j) for i in range(m))+(0,)
                  for j in range(m))
    intersection = [e for e in elements
                    if all(fixes(e, p) for p in (zero,)+basis)]
    assert intersection == [(1, (0,)*m)]
    return {"q": q, "m": m, "normalized_lower_bound_point_sets": tested,
            "basis_upper_witness_point_count": m+1,
            "upper_witness_intersection_order": len(intersection)}


def run():
    return {"schema": "SeptemberFiniteAlgebraControl-v1", "phase": "PhaseES",
            "paired_BJ": hadamard_control(),
            "native_stabilizer": [native_stabilizer_control(m)
                                   for m in (1, 2, 3)],
            "scope": "Exact phase convolution and normalized stabilizer enumeration for q=3,m<=3; not purity, Frattini subgroup, or unbounded theorem certification.",
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
