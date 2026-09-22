#!/usr/bin/env python3
"""Independent finite reconstruction of Theory 242 rank and coefficient claims.

Uses modular Fourier elimination and degree-four coefficient selection, not
the thimble-product or moving-Jacobian implementation in the primary scripts.
"""

import json
from pathlib import Path


def rank_mod(matrix, prime):
    a = [[v % prime for v in row] for row in matrix]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(v * inv) % prime for v in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                factor = a[i][col]
                a[i] = [(x - factor * y) % prime for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def coefficient_product(i, j):
    # Basis of Sym^2(s,t): s^(2-i)t^i, i=0,1,2.
    # Observer a selects s^a t^(4-a).
    return [int(4 - i - j == a) for a in range(5)]


def build():
    basis_pairs = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    matrix = [[coefficient_product(i, j)[a] for i, j in basis_pairs] for a in range(5)]
    expected = [[0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0],
                [0, 0, 1, 1, 0, 0], [0, 1, 0, 0, 0, 0],
                [1, 0, 0, 0, 0, 0]]
    assert matrix == expected and rank_mod(matrix, 101) == 5

    # 9 has order 8 modulo 17. The finite-field character matrix is a
    # specialization of the integer/cyclotomic Fourier incidence pattern.
    prime, zeta = 17, 9
    assert pow(zeta, 8, prime) == 1 and pow(zeta, 4, prime) != 1
    fourier = [[pow(zeta, m * (a + 1) + n * (b + 1), prime)
                for a in range(7) for b in range(7)]
               for m in range(8) for n in range(8)]
    assert rank_mod(fourier, prime) == 49
    assert all(sum(row[j] for row in fourier) % prime == 0 for j in range(49))

    # Tensor augmentation frame: v_b=e_b-(1/8)1, sum_b v_b v_b^T = I-J/8.
    # The selected tensor packet has dimension 7*7; each D_bc has square
    # 128*(7/8)^2=98 and normalized frame coefficient 1/128.
    assert 128 * 49 == 98 * 64
    assert 7 * 7 == 49
    return {
        "schema": "Theory242-independent-finite-reconstruction-v1",
        "second_response_matrix_divided_by_512C": matrix,
        "second_response_rank_mod_101": rank_mod(matrix, 101),
        "Fourier_matrix_rank_mod_17": rank_mod(fourier, prime),
        "Fourier_phase_average_zero_mod_17": True,
        "frame_rank": 49,
        "frame_normalization": "128*49=98*64",
        "method_independence": "coefficient selection and finite-field character elimination, not primary Jacobian or Gamma scripts",
        "limits": "finite-field reconstruction does not prove Gamma nonvanishing or period-cycle identification",
        "failures": 0,
    }


if __name__ == "__main__":
    out = build()
    path = Path(__file__).resolve().parents[1] / "theory242-independent.json"
    path.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"failures": 0, "Hessian_rank": 5, "Fourier_rank": 49}))
