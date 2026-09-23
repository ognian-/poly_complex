#!/usr/bin/env sage
"""Independent Sage lattice reconstruction for Theory244.

This deliberately does not import the Python finite checkers.
"""

import json
import os
from pathlib import Path


R = QQ
I = identity_matrix(R, 8)
J = matrix(R, 8, 8, lambda i, j: 1)
P = I - J / 8
B = matrix(ZZ, 8, 8, lambda i, j: (1 if i == j else 0) -
           (1 if i == (j + 1) % 8 else 0))
L = B * B.transpose()
raw_gram = 128 * P.tensor_product(P)
E = B.tensor_product(B)
edge_gram = E.transpose() * raw_gram * E
assert edge_gram == 128 * L.tensor_product(L)

first7 = matrix(ZZ, 8, 7, lambda i, j: 1 if i == j else 0)
F = first7.tensor_product(first7)
GN = matrix(ZZ, F.transpose() * raw_gram * F)
SN = sorted(abs(x) for x in GN.elementary_divisors())
assert SN == [2] + [16] * 12 + [128] * 36
assert GN.det() == 2 ** 301

T = matrix(ZZ, 64, 49)
for i in range(7):
    for j in range(7):
        T[8*i+j, 7*i+j] = 1
GE = matrix(ZZ, T.transpose() * edge_gram * T)
SE = sorted(abs(x) for x in GE.elementary_divisors())
assert SE == [128] * 36 + [1024] * 12 + [8192]
assert GE.det() == 2 ** 385

# In the first-seven raw-D basis, total coefficient modulo 8 is
# coordinate sum.  N0=ker(total mod 8) has this index-eight basis.
N0 = matrix(ZZ, 49, 49)
N0[0, 0] = 8
for j in range(1, 49):
    N0[0, j] = -1
    N0[j, j] = 1
assert abs(N0.det()) == 8
Ghalf_only_numer = N0.transpose() * GN * N0
assert all(x % 4 == 0 for x in Ghalf_only_numer.list())
# (1/2)N0 alone does not contain N: N+(1/2)N0 is the actual enlargement.
# A basis consists of e0 and the 48 half-differences (ei-e0)/2.
M = matrix(QQ, 49, 49)
M[0, 0] = 1
for j in range(1, 49):
    M[0, j] = -QQ(1) / 2
    M[j, j] = QQ(1) / 2
assert abs(M.det()) == QQ(1) / (2 ** 48)
Ghalf = M.transpose() * GN * M
assert all(x.denominator() == 1 for x in Ghalf.list())
assert Ghalf.det() == 2 ** 205

result = {
    "schema": "Theory244-independent-Sage-lattice-reconstruction-v1",
    "raw_smith": {"2": 1, "16": 12, "128": 36},
    "edge_smith": {"128": 36, "1024": 12, "8192": 1},
    "raw_determinant_v2": 301,
    "edge_determinant_v2": 385,
    "total_kernel_index": 8,
    "half_difference_index_v2": 48,
    "half_difference_determinant_v2": 205,
    "edge_to_half_index_v2": 90,
    "all_checks_pass": True,
    "authority": "independent finite exact lattice reconstruction; geometric pullback in note",
    "automatic_promotions": 0,
}
repo = Path(os.environ["POLY_COMPLEX_ROOT"]).resolve()
assert (repo / "apoly/theory244_independent.sage").is_file()
path = repo / "theory244-independent.json"
path.write_text(json.dumps(result, sort_keys=True, indent=2, default=int) + "\n")
print(json.dumps(result, sort_keys=True, default=int))
