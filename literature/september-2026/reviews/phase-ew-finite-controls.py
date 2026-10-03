"""Named finite algebra controls; no analytic source theorem certification."""
import json
from fractions import Fraction as F
from itertools import product

balanced = 0
for a, b, c in product((F(1, 2), F(1), F(2)), repeat=3):
    x = (a, b, c, 1 / (a * b * c))
    bmat = (
        (F(1), x[2]/x[3], x[3]/x[1], x[1]/x[2]),
        (x[3]/x[2], F(1), x[0]/x[3], x[2]/x[0]),
        (x[1]/x[3], x[3]/x[0], F(1), x[0]/x[1]),
        (x[2]/x[1], x[0]/x[2], x[1]/x[0], F(1)),
    )
    p = tuple(v + 1/v for v in x)
    kappa = p[0]*p[1]*p[2]*p[3]
    for i in range(4):
        assert all(bmat[i][j]*bmat[j][i] == 1 for j in range(4))
        rowproduct = F(1)
        for entry in bmat[i]:
            rowproduct *= entry
        assert rowproduct == 1
        assert sum(bmat[i][j]*p[j] for j in range(4)) == kappa/p[i]
        assert sum(bmat[j][i]*p[j] for j in range(4)) == kappa/p[i]
        assert sum(p[i]*bmat[i][j]*p[j]/kappa for j in range(4)) == 1
        assert sum(p[j]*bmat[j][i]*p[i]/kappa for j in range(4)) == 1
    balanced += 1

local_distances = (F(1, 2), F(1, 2), F(2, 3))
assert local_distances[2] > max(local_distances[:2])
n, sigma, projection_sum = 4, F(1, 2), F(3)
correct_projection = 2*projection_sum/(n*sigma)
extra_n_projection = correct_projection/n
assert correct_projection == 3 and extra_n_projection == F(3, 4)

print(json.dumps({
    "schema": "SeptemberFiniteControlReceipt-v1", "phase": "PhaseEW",
    "four_by_four_source_parametrizations_checked": balanced,
    "reciprocity_rowproducts_balancing_and_two_marginals": "pass",
    "shared_scale_local_distance_factors": [str(v) for v in local_distances],
    "strong_triangle_on_these_three_factors": "fails",
    "projection_with_native_normalization": str(correct_projection),
    "projection_with_extra_n_denominator": str(extra_n_projection),
    "automatic_promotions": 0, "native_checker_calls": 0,
    "claim": "Finite rational identities only. No general parametrization, global ultrametric disproof, PDE, probability calibration or receiver binding is certified.",
}, indent=2))
