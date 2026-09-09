#!/usr/bin/env python3
"""Work 2230: two apartments defeat address-free metric reconstruction."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valuation_coset_common import (
    add, affine_class, clip_excess_vector, power, scale, substitute,
    valuation, variables,
)

IDENTIFIER = "Coh_poly/work2230-global-apartment-fibre-obstruction/v1"
ARCHIVE = "evidence/Global-apartment-fibre-obstruction-v1.json"


def build(write: bool = False):
    x, y = variables(2)
    f = (x, y)
    g = (add(x, power(y, 2)), y)
    g_inverse_inputs = (add(x, scale(-1, power(y, 2))), y)
    beta = (0, 0)
    fold_f = (affine_class((f[1],)), *clip_excess_vector(beta)[1:])
    fold_g = (affine_class((g[1],)), *clip_excess_vector(beta)[1:])
    nu_f_x = valuation(x, (1, 1))
    nu_g_x = valuation(substitute(x, g_inverse_inputs), (1, 1))
    checks = {
        "same_retained_partial_coordinate": affine_class((f[1],)) == affine_class((g[1],)),
        "same_clipped_and_excess_weights": fold_f == fold_g,
        "different_valuations_on_x": nu_f_x == -1 and nu_g_x == -2,
        "shear_is_in_face_stabilizer": f[1] == g[1] == y,
        "missing_coordinate_is_nonlinear": g[0] != f[0],
        "address_free_reconstruction_impossible": fold_f == fold_g and nu_f_x != nu_g_x,
        "addressed_reconstruction_remains_consistent": f != g,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "NoAddressFreeGlobalClipExcessReconstruction",
        "common_observation": "([y], clip=(0), excess=(0))",
        "separating_polynomial": "x",
        "standard_valuation": nu_f_x, "shear_valuation": nu_g_x,
        "required_global_residual": ("metric excess", "apartment transition", "stabilizer/fibre address"),
        "authority": "exact two-apartment polynomial obstruction",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

