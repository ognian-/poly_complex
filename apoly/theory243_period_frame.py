#!/usr/bin/env python3
"""Exact finite checks and numerical Gamma sanity for Theory243 period frame."""

import json
import math
from fractions import Fraction
from pathlib import Path


def rank_mod(matrix, prime):
    a = [[v % prime for v in row] for row in matrix]
    r = 0
    for c in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][c]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        inv = pow(a[r][c], -1, prime)
        a[r] = [(v * inv) % prime for v in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                t = a[i][c]
                a[i] = [(x - t * y) % prime for x, y in zip(a[i], a[r])]
        r += 1
    return r


def inverse_rational(matrix):
    n = len(matrix)
    a = [[Fraction(v) for v in row] +
         [Fraction(int(i == j)) for j in range(n)]
         for i, row in enumerate(matrix)]
    for c in range(n):
        p = next(i for i in range(c, n) if a[i][c])
        a[c], a[p] = a[p], a[c]
        scale = a[c][c]
        a[c] = [v / scale for v in a[c]]
        for i in range(n):
            if i != c:
                scale = a[i][c]
                a[i] = [x-scale*y for x, y in zip(a[i], a[c])]
    return [row[n:] for row in a]


def build():
    lap = [[2 * int(i == j) - int((i-j) % 8 == 1) - int((j-i) % 8 == 1)
            for j in range(8)] for i in range(8)]
    assert rank_mod(lap, 101) == 7
    plus = [[Fraction(lap[i][j]) + Fraction(1, 8) for j in range(8)]
            for i in range(8)]
    inv = inverse_rational(plus)
    green = [[inv[i][j] - Fraction(1, 8) for j in range(8)] for i in range(8)]
    projection = [[Fraction(int(i == j)) - Fraction(1, 8)
                   for j in range(8)] for i in range(8)]
    assert all(sum(lap[i][k] * green[k][j] for k in range(8)) == projection[i][j]
               for i in range(8) for j in range(8))
    # Weighted finite Fourier diagonalization at a prime with eighth roots.
    prime, zeta = 17, 9
    assert pow(zeta, 8, prime) == 1 and pow(zeta, 4, prime) != 1
    eig = [(2 - pow(zeta, k, prime) - pow(zeta, -k, prime)) % prime
           for k in range(8)]
    assert all(sum(pow(zeta, (i-j)*k, prime) * eig[k] for k in range(8))
               * pow(8, -1, prime) % prime == lap[i][j] % prime
               for i in range(8) for j in range(8))
    phase = [(m, n) for m in range(8) for n in range(8)]
    gram = []
    for m, n in phase:
        row = []
        for p, q in phase:
            sm, sn = (7 if m == p else -1), (7 if n == q else -1)
            row.append(2 * sm * sn)
        gram.append(row)
    assert all(gram[i][i] == 98 for i in range(64))
    assert gram[0][1] == -14 and gram[0][8] == -14 and gram[0][9] == 2
    assert rank_mod(gram, 101) == 49
    # Since P^2=P, G^2=128G. This checks all entries without floating point.
    assert all(sum(gram[i][k] * gram[k][j] for k in range(64)) == 128 * gram[i][j]
               for i in range(64) for j in range(64))
    characters = [(k, ell) for k in range(1, 8) for ell in range(1, 8)]
    reversal_fixed = sum(k == 8-k and ell == 8-ell for k, ell in characters)
    assert reversal_fixed == 1
    reversal_pairs = (len(characters) - reversal_fixed) // 2
    assert reversal_pairs == 24
    max_error = 0.0
    for k in range(1, 8):
        theta = math.pi * k / 8
        raw = 4 * math.sin(theta)**2 * math.gamma(k / 8) * math.gamma(1-k/8)
        reflected = 4 * math.pi * math.sin(theta)
        max_error = max(max_error, abs(raw-reflected) / reflected)
    assert max_error < 1e-13
    assert math.isclose(math.gamma(0.5) / (8**4 * math.gamma(2.5)) * (4*math.pi)**2,
                        math.pi**2/192, rel_tol=1e-13)
    return {
        "schema": "Theory243-cyclotomic-period-Chow-frame-v1",
        "local_period_formula": "J_mn(p_ab;t)=pi^2/192*sin(pi*(a+1)/8)*sin(pi*(b+1)/8)*zeta8^(m*(a+1)+n*(b+1))*t^(3/2)",
        "Tate_normalized_field": "Q(zeta_16)",
        "amplitude_normalized_Gram": "F F*=64(P tensor P), P=I_8-J_8/8",
        "Chow_Gram": "G_D=128(P tensor P)=2 F F*",
        "raw_intersections": {"same": 98, "one_address_equal": -14, "neither_equal": 2},
        "rank": 49,
        "relations": 15,
        "projector_relation": "G_D^2=128 G_D",
        "cycle_laplacian_relation": "J J*=pi^4/9216*(L_C8 tensor L_C8)",
        "rational_Green_relation": "L_C8 L_C8^+=I_8-J_8/8",
        "bilinear_without_conjugation_signature": [25, 24],
        "metric_guard": "F F* is Hermitian in chosen monomial coordinates; Chow intersection is Q-bilinear, not an identified polarization",
        "root_phase_guard": "exceptional root labels have half-step exp(pi*i/8) relative to ray phases; Gram matching cannot detect its column phases",
        "whitening_guard": "rational Green matrix does not imply rational positive square root",
        "cycle_laplacian_rank": 7,
        "cycle_Green_denominators": sorted({v.denominator for row in green for v in row}),
        "Gamma_reflection_max_relative_numeric_error": max_error,
        "geometric_comparison_status": "structural proper filtered nearby bridge and selected labelled Chow square exist; explicit oriented rational ray-to-exceptional-class coordinate map remains unconstructed",
        "authority": "exact character/frame derivation and Euler reflection; numerical sanity is not proof",
        "automatic_promotions": 0,
        "failures": 0,
    }


if __name__ == "__main__":
    packet = build()
    target = Path(__file__).resolve().parents[1] / "theory243-period-frame.json"
    target.write_text(json.dumps(packet, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"rank": packet["rank"], "failures": 0,
                      "Gamma_error": packet["Gamma_reflection_max_relative_numeric_error"]}))
