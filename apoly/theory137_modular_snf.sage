#!/usr/bin/env sage
"""Exact Smith certificates for the Theory-137 Hessian/star lattice."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path("/home/ogi-agent/github/poly_complex")
sys.path.insert(0, str(ROOT / "apoly"))

from sage.all import ZZ, matrix
from theory134_lorentzian import local_hessian_map, vectorize_field
from theory136_quartet_factorization import star_switch_field


def digest(value):
    return hashlib.sha256(str(value.list()).encode()).hexdigest()


def smith_certificate(value):
    diagonal, left, right = value.smith_form()
    entries = [int(diagonal[i, i]) for i in range(min(diagonal.nrows(), diagonal.ncols()))
               if diagonal[i, i]]
    return {
        "shape": [value.nrows(), value.ncols()],
        "rank": int(value.rank()),
        "diagonal": entries,
        "identity_verified": left * value * right == diagonal,
        "left_unimodular": abs(int(left.det())) == 1,
        "right_unimodular": abs(int(right.det())) == 1,
        "matrix_sha256": digest(value),
        "diagonal_sha256": digest(diagonal),
        "left_sha256": digest(left),
        "right_sha256": digest(right),
    }


_simplex, bases, pairs, raw_hessian = local_hessian_map(3, 4)
hessian = matrix(ZZ, raw_hessian)
fields = [vectorize_field(bases, pairs, star_switch_field(a, b, bases))
          for a in range(4) for b in range(4) if a != b]
star = matrix(ZZ, 24, 12, lambda i, j: fields[j][i])
augmented = hessian.augment(star)
hessian_diagonal, hessian_left, hessian_right = hessian.smith_form()
smith_star = hessian_left * star
torsion_residues = [[int(smith_star[i, j] % 2) for j in range(star.ncols())]
                    for i in range(12, 16)]
free_coordinates_even = all(smith_star[i, j] % 2 == 0
                            for i in range(16, 24) for j in range(star.ncols()))
half_free = matrix(ZZ, 8, 12,
                   lambda i, j: smith_star[16 + i, j] // 2)
half_diagonal, half_left, half_right = half_free.smith_form()

panel = {
    "hessian": smith_certificate(hessian),
    "hessian_plus_star": smith_certificate(augmented),
    "star_shape": [star.nrows(), star.ncols()],
    "star_rank": int(star.rank()),
    "half_star_free": {
        "shape": [half_free.nrows(), half_free.ncols()],
        "matrix": [[int(value) for value in row] for row in half_free.rows()],
        "all_original_free_coordinates_even": free_coordinates_even,
        "all_torsion_residues_zero": all(value == 0 for row in torsion_residues for value in row),
        "torsion_residues": torsion_residues,
        "rank": int(half_free.rank()),
        "diagonal": [int(half_diagonal[i, i]) for i in range(8)],
        "identity_verified": half_left * half_free * half_right == half_diagonal,
        "left_unimodular": abs(int(half_left.det())) == 1,
        "right_unimodular": abs(int(half_right.det())) == 1,
        "matrix_sha256": digest(half_free),
    },
}
(ROOT / "theory137-modular-snf-certificate.json").write_text(
    json.dumps(panel, sort_keys=True, indent=2) + "\n"
)
print(json.dumps({"hessian": panel["hessian"]["diagonal"],
                  "augmented": panel["hessian_plus_star"]["diagonal"],
                  "half_star": panel["half_star_free"]["diagonal"]}))
