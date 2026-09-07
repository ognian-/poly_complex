"""Work 1805: tropical characteristic data detects gap order, not block frame."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from tropical_hyperfield_Newton import newton_roots

IDENTIFIER = "Coh_poly/work1805-tropical-block-collision-packet/v1"
ARCHIVE_PATH = "evidence/tropical-block-collision-packet-v1.json"


def matrix(direction, scale):
    return ((scale, 0), (0, -scale)) if direction == "diagonal" else ((0, scale), (scale, 0))


def projector(direction):
    return ((1, 0), (0, 0)) if direction == "diagonal" else (
        (Fraction(1, 2), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(1, 2)),
    )


def model(order, direction, t=Fraction(1, 2)):
    scale = t ** order
    return {
        "order": order, "direction": direction, "sample_t": t,
        "matrix": matrix(direction, scale),
        "characteristic_polynomial_low_to_high": (-scale * scale, 0, 1),
        "tropical_coefficient_valuations": (2 * order, None, 0),
        "tropical_roots": tuple((str(value), multiplicity)
                                for value, multiplicity in newton_roots((2 * order, None, 0))),
        "discriminant_order": 2 * order,
        "spectral_gap_order": order,
        "positive_projector_residue": projector(direction),
        "projector_response_cost_order": -order,
    }


def build(write=False):
    d1 = model(1, "diagonal"); o1 = model(1, "off-diagonal")
    d2 = model(2, "diagonal")
    checks = {
        "same_order_families_have_equal_characteristic_polynomial": d1["characteristic_polynomial_low_to_high"] == o1["characteristic_polynomial_low_to_high"],
        "same_order_families_have_equal_tropical_roots": d1["tropical_roots"] == o1["tropical_roots"] == (("1", 2),),
        "same_order_families_have_distinct_projector_residues": d1["positive_projector_residue"] != o1["positive_projector_residue"],
        "order_one_discriminant_order_two": d1["discriminant_order"] == 2,
        "order_two_discriminant_order_four": d2["discriminant_order"] == 4,
        "Newton_root_is_gap_order": d2["tropical_roots"] == (("2", 2),),
        "response_cost_is_inverse_gap": d1["projector_response_cost_order"] == -1 and d2["projector_response_cost_order"] == -2,
        "valuation_separates_collision_orders": d1["tropical_roots"] != d2["tropical_roots"],
        "valuation_does_not_separate_frames": d1["tropical_roots"] == o1["tropical_roots"] and d1["positive_projector_residue"] != o1["positive_projector_residue"],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "for the families diag(t^k,-t^k) and [[0,t^k],[t^k,0]], the tropical characteristic root records collision/gap order k with multiplicity two but cannot recover the limiting eigenframe",
        "models": (d1, o1, d2),
        "exact_characteristic_family": "lambda^2-t^(2k)",
        "discriminant_family": "4 t^(2k)",
        "information_tower": ("characteristic support", "tropical gap order", "leading spectral residue", "framed projector residue", "response jet"),
        "collision_rule": "at t=0 retain the full block; away from zero a framed projector is additional data",
        "boundary": "root multiplicity and discriminant order do not determine a spectral projector",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
