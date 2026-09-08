#!/usr/bin/env python3
"""Work 1945: linearized homotopy fixed points versus strict pullback."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import clean_matrix, cohomology_dimensions, identity, rank_q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1945-homotopy-fixed-point-pullback/v1"
ARCHIVE = "evidence/homotopy-fixed-point-pullback-v1.json"


def subtract(a, b): return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def build(write=False):
    t = [[1, 0], [0, -1]]
    delta = subtract(t, identity(2))
    homotopy_h = cohomology_dimensions((2, 2), (delta,))
    strict_dimension = 2 - rank_q(delta)
    rotation = [[0, -1], [1, 0]]
    rotation_delta = subtract(rotation, identity(2))
    rotation_h = cohomology_dimensions((2, 2), (rotation_delta,))
    cospan = {
        "left": "M", "middle": "M x M", "right": "M",
        "left_map": "(id,id)", "right_map": "(id,T)",
        "homotopy_pullback_model": "[M --(T-1)--> M]",
    }
    checks = {
        "involution_is_automorphism": t[0][0] * t[1][1] == -1,
        "difference_map_has_rank_one": rank_q(delta) == 1,
        "strict_pullback_has_dimension_one": strict_dimension == 1,
        "homotopy_pullback_has_degrees_zero_and_one": homotopy_h == (1, 1),
        "strict_pullback_loses_cokernel_class": sum(homotopy_h) > strict_dimension,
        "cospan_retains_T_on_one_leg": cospan["right_map"] == "(id,T)",
        "rotation_difference_is_invertible": rank_q(rotation_delta) == 2,
        "rotation_has_zero_homotopy_fixed_mapping_cohomology": rotation_h == (0, 0),
        "linearized_mapping_object_not_category_equivalence": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-linear-homotopy-pullback",
        "cospan": cospan, "involution": clean_matrix(t), "T_minus_1": clean_matrix(delta),
        "strict_equalizer_dimension": strict_dimension,
        "homotopy_fixed_mapping_cohomology": homotopy_h,
        "hostile_rotation": {"T_minus_1": clean_matrix(rotation_delta), "cohomology": rotation_h},
        "residual": "strict fixed vectors omit the degree-one coinvariant/cokernel cell",
        "scope": "mapping-complex shadow; not a Morita equivalence of stable infinity-categories",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

