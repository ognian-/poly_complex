#!/usr/bin/env python3
"""Finite intersection controls for the smooth split-octic join lift.

The geometric proof is in theory245-global-join.md.  This module checks only
the exact numerical consequences; it does not manufacture Chow cycles.
"""
from __future__ import annotations

import argparse
from fractions import Fraction

from theory241_common import ROOT, seal, write_json


def same_root(degree: int, deg_z: int, deg_w: int, surface_intersection: int):
    return deg_z * deg_w - (degree - 1) * surface_intersection


def different_roots(surface_intersection: int):
    return surface_intersection


def difference_pairing(degree: int, deg_z: int, deg_w: int, surface_intersection: int):
    a = same_root(degree, deg_z, deg_w, surface_intersection)
    b = different_roots(surface_intersection)
    return 2 * (a - b)


def build(write=False):
    d = 8
    # Adjunction for a line on a smooth degree-eight surface in P^3.
    line_self = 2 - d
    same = same_root(d, 1, 1, line_self)
    off = different_roots(line_self)
    line_difference = difference_pairing(d, 1, 1, line_self)
    line_one_meeting = difference_pairing(d, 1, 1, 1)
    line_disjoint = difference_pairing(d, 1, 1, 0)
    hyperplane = difference_pairing(d, d, d, d)
    cross_pairing = [-14 if a == b else 2 for a in range(8) for b in range(8)]
    cross_projection_square = Fraction(sum(x * x for x in cross_pairing), 128)
    cross_residual_square = line_difference - cross_projection_square
    # Polarization with Z_0 = Z - deg(Z)/8 H, H^2=8.
    primitive_line_square = Fraction(line_self) - Fraction(1, d)
    result = seal({
        "schema": "Theory245-smooth-split-join-finite-controls-v1",
        "degree": d,
        "smooth_fibre": "X_s={f_s(u,v)+g(y)=0} in P^5; f_s squarefree and g Fermat octic",
        "root_sum_law": "sum_i [J(p_i,Z)] = deg(Z) h_X^2 in CH^2(X_s)",
        "different_root_law": "J(p_i,Z).J(p_j,W)=(Z.W)_S for i!=j",
        "same_root_law": "J(p_i,Z).J(p_i,W)=deg(Z)deg(W)-7(Z.W)_S",
        "difference_law": "Delta_ij(Z).Delta_ij(W)=2deg(Z)deg(W)-16(Z.W)_S=-16(Z_prim.W_prim)_S",
        "line_self": line_self,
        "root_pairing_line": {"same": same, "different": off,
                              "row_sum": same + 7 * off,
                              "constant_eigenvalue": same + 7 * off,
                              "augmentation_eigenvalue": same - off},
        "difference_line_gram": {"same": line_difference,
                                 "one_shared_root": line_one_meeting,
                                 "no_shared_root": line_disjoint},
        "hyperplane_difference_square": hyperplane,
        "cross_pair_witness": {"old_pairings": cross_pairing,
                               "projection_square": str(cross_projection_square),
                               "orthogonal_residual_square": str(cross_residual_square)},
        "primitive_line_square": str(primitive_line_square),
        "known_rational_ranks": {"surface_primitive": 301,
                                 "surface_hodge_divisors": 175,
                                 "line_span": 127,
                                 "selected_old_plane_packet": 49,
                                 "extra_line_directions": 78,
                                 "nonline_divisor_directions": 48,
                                 "root_augmentation": 7,
                                 "all_root_augmentation_times_divisors": 1225},
        "authority": "finite controls; geometry proved separately",
        "automatic_promotions": 0,
        "checks": {
            "line_self_adjunction": line_self == -6,
            "same_root_plane_square": same == 43,
            "different_root_plane_intersection": off == -6,
            "root_sum_consistency": same + 7 * off == 1,
            "root_aug_eigenvalue": same - off == 49,
            "line_difference_gram": (line_difference, line_one_meeting, line_disjoint) == (98, -14, 2),
            "matches_local_cone_formula": line_difference == 2 - 16 * line_self,
            "hyperplane_killed": hyperplane == 0,
            "primitive_polarization": -16 * primitive_line_square == line_difference,
            "rank_decomposition": 49 + 78 + 48 == 175 and 49 + 78 == 127,
            "all_root_rank": 7 * 175 == 1225,
            "cross_pair_row_column_zero": all(sum(cross_pairing[8*a:8*a+8]) == 0 for a in range(8))
                                          and all(sum(cross_pairing[8*a+b] for a in range(8)) == 0 for b in range(8)),
            "explicit_beyond_49": cross_projection_square == 14 and cross_residual_square == 84,
            "hostile_missing_mixed_intersection_rejected": 2 * same != line_difference,
            "hostile_wrong_contact_rejected": 2 - 4 * line_self != line_difference,
        },
    })
    assert all(result["checks"].values()), result["checks"]
    if write:
        write_json(ROOT / "theory245-global-join.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": len(row["checks"]), "passed": sum(row["checks"].values()),
           "line_gram": row["difference_line_gram"]})
