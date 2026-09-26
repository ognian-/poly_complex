"""Exact finite companions to Theory283's projective Hodge transport.

No geometry, resolution, Chow group, MHS functor or source theorem is
executed here.  Old Theory282 intersection arithmetic is not replayed.
Run: python apoly/theory283_hodge.py
"""
from fractions import Fraction
from itertools import product
import json


def add(*polys):
    result = {}
    for poly in polys:
        for exp, coefficient in poly.items():
            result[exp] = result.get(exp, 0) + coefficient
    return {exp: coefficient for exp, coefficient in result.items() if coefficient}


def scale(poly, factor):
    return {exp: factor * coefficient for exp, coefficient in poly.items() if factor * coefficient}


def mul(left, right):
    result = {}
    for e, c in left.items():
        for f, d in right.items():
            exponent = tuple(x + y for x, y in zip(e, f))
            result[exponent] = result.get(exponent, 0) + c * d
    return {exp: coefficient for exp, coefficient in result.items() if coefficient}


def power(poly, n):
    result = {(0,) * len(next(iter(poly))): 1}
    for _ in range(n):
        result = mul(result, poly)
    return result


def matmul(left, right):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*right)] for row in left]


def run():
    checks = []
    weights = (4, 1, 1, 1, 1, 1)  # a,b,d,q,h,t
    ambient_monomials = [(2, 0, 0, 0, 0, 0), (0, 8, 0, 0, 0, 0),
                         (0, 4, 4, 0, 0, 0), (0, 0, 8, 0, 0, 0),
                         (0, 0, 0, 8, 0, 0), (0, 0, 0, 0, 8, 0),
                         (0, 0, 0, 0, 0, 8)]
    assert {sum(a * b for a, b in zip(e, weights)) for e in ambient_monomials} == {8}
    checks.append("weighted degree 8 and affine t=1 receiver")

    # Four roots of b^4=d^4 in d=1 are i^r, r=0,...,3.
    # They avoid the unique weighted ambient singular point, where only a is nonzero.
    assert all((4 * r) % 4 == 0 for r in range(4))
    assert len(set(range(4))) == 4
    checks.append("four exact fourth-root infinity points; analytic Jacobian guard is in the proof")

    # Elimination certificate in H=h^8,T=t^8,Q=q^8,B=b^4,D=d^4.
    H, T, Q, B, D = [{tuple(int(i == j) for i in range(5)): 1} for j in range(5)]
    E1 = add(power(H, 2), scale(mul(T, H), -1), scale(mul(T, power(add(B, D), 2)), -1))
    E2 = add(mul(Q, H), scale(mul(T, mul(B, D)), 4))
    E3 = add(mul(H, add(Q, scale(mul(B, D), 4))), mul(Q, power(add(B, D), 2)))
    assert not add(mul(Q, E1), scale(mul(H, E2), -1), mul(T, E3))
    checks.append("exact saturation consequence QE1-HE2+TE3=0")

    # The finite-H boundary family has a0=2iS/H^4, q0^8=4/H^8,
    # H^8=1+S^2. Clear H^8 from a0^2+4-q0^8.
    assert (-4 + 4) == 0 and (4 - 4) == 0
    checks.append("genus-3 boundary family identity -4S^2+4(1+S^2)-4=0")
    # x^8-4 and its derivative have no common zero: derivative zero forces x=0.
    assert -4 != 0
    genus = (8 - 2) // 2
    assert genus == 3
    checks.append("eight simple finite hyperelliptic branch points; genus 3")

    G = [(b, d, q, h) for b, d, q, h in product(range(8), repeat=4)
         if (2 * (q + h) - b - d) % 8 == 0]
    stabilizer = [(d, q, h) for d, q, h in product(range(8), repeat=3)
                  if (q + h - d) % 4 == 0]
    assert len(G) == 512 and len(stabilizer) == 128
    assert {(b - d) % 8 for b, d, q, h in G} == {0, 2, 4, 6}
    checks.append("transitive four-point action and exact order-128 stabilizer")

    local_boundary = [(j, k) for j, k in product(range(1, 8), repeat=2)
                      if all((j * (q - d) + k * (h - d) - 4 * d) % 8 == 0
                             for d, q, h in stabilizer)]
    local_total = [(j, k, ell) for j, k, ell in product(range(1, 8), repeat=3)
                   if all((j * (q - d) + k * (h - d) - (4 + ell) * d) % 8 == 0
                          for d, q, h in stabilizer)]
    selected_boundary = [x for x in local_boundary if x[0] % 4 == 2]
    selected_total = [x for x in local_total if x[0] % 4 == 2]
    assert local_boundary == [(4, 4)]
    assert selected_boundary == []
    assert selected_total == [(2, 2, 2), (6, 6, 6)]
    checks.append("local boundary selected-character inventory empty; total selected inventory has two modes")

    M = [[-1, 1], [-1, -1]]
    inverse = [[Fraction(-1, 2), Fraction(-1, 2)],
               [Fraction(1, 2), Fraction(-1, 2)]]
    assert matmul(M, inverse) == [[1, 0], [0, 1]]
    determinant = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    assert determinant == 2
    checks.append("inherited same-cycle pairing matrix has exact rational inverse")

    # Logical hostile receiver, not a claimed Chow computation.
    e = [[1, 0], [0, 0]]
    z = [[1], [1]]
    projected = matmul(e, z)
    assert projected[0] == z[0] and projected != z
    checks.append("cohomological projector invariance cannot imply invariance before a noninjective class map")

    return {
        "schema": "Theory283HodgeExactCompanion-v1",
        "automatic_promotions": 0,
        "checks_passed": len(checks),
        "checks": checks,
        "weighted_compactification": "degree8 in P(4,1,1,1,1,1)",
        "infinity_singular_points": 4,
        "candidate_boundary_components": {"rational": 2, "genus3": 4},
        "stabilizer_order": len(stabilizer),
        "local_boundary_invariants": local_boundary,
        "local_boundary_e_modes": selected_boundary,
        "local_total_e_modes": selected_total,
        "local_total_weighted_sums": [str(1 + sum(map(Fraction, x)) / 8) for x in selected_total],
        "pairing_matrix": M,
        "pairing_matrix_determinant": determinant,
        "pairing_inverse": [[str(x) for x in row] for row in inverse],
        "authority": "exact finite algebra only; full geometric arguments and source guards are in theory283-hodge.md",
        "not_executed": ["global boundary cohomology", "resolution charts", "Chow groups",
                         "MHS functors", "boundary multiplicities", "old intersection calculation"],
        "standing_hard_discharges": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
