"""Work 1796: equal sign/tropical/first-residue shadows miss a collision."""
from __future__ import annotations

import argparse
from math import isqrt

from reflected_matrix_tropical_common import emit_artifact
from sign_descartes_multiplicity import hyper_multiplicity, sign
from tropical_hyperfield_Newton import newton_roots

IDENTIFIER = "Coh_poly/work1796-signed-tropical-collision-shadow/v1"
ARCHIVE_PATH = "evidence/signed-tropical-collision-shadow-v1.json"


def v2(value):
    if value == 0:
        return None
    answer = 0; value = abs(value)
    while value % 2 == 0:
        value //= 2; answer += 1
    return answer


def leading_residue_mod2(value):
    valuation = v2(value)
    return None if valuation is None else (value // (2 ** valuation)) % 2


def discriminant(coefficients):
    c, b, a = coefficients
    return b * b - 4 * a * c


def row(name, coefficients):
    signs = tuple(sign(c) for c in coefficients)
    valuations = tuple(v2(c) for c in coefficients)
    residues = tuple(leading_residue_mod2(c) for c in coefficients)
    disc = discriminant(coefficients)
    return {
        "name": name, "coefficients_low_to_high": coefficients,
        "sign_shadow": signs, "v2_shadow": valuations,
        "first_residue_shadow_mod2": residues,
        "sign_hypermultiplicity_at_positive": hyper_multiplicity(signs, 1),
        "tropical_roots": tuple((str(root), multiplicity)
                                for root, multiplicity in newton_roots(valuations)),
        "discriminant": disc, "discriminant_v2": v2(disc),
        "repeated_root": disc == 0,
    }


def build(write=False):
    repeated = row("repeated", (1, -2, 1))
    split = row("split", (1, -6, 1))
    rows = (repeated, split)
    checks = {
        "same_sign_shadow": repeated["sign_shadow"] == split["sign_shadow"] == (1, -1, 1),
        "same_v2_shadow": repeated["v2_shadow"] == split["v2_shadow"] == (0, 1, 0),
        "same_first_residue_shadow": repeated["first_residue_shadow_mod2"] == split["first_residue_shadow_mod2"] == (1, 1, 1),
        "same_sign_multiplicity": repeated["sign_hypermultiplicity_at_positive"] == split["sign_hypermultiplicity_at_positive"] == 2,
        "same_tropical_double_root": repeated["tropical_roots"] == split["tropical_roots"] == (("0", 2),),
        "first_discriminant_zero": repeated["discriminant"] == 0,
        "second_discriminant_32": split["discriminant"] == 32 and isqrt(32) ** 2 != 32,
        "collision_types_differ": repeated["repeated_root"] and not split["repeated_root"],
        "deeper_residual_is_required": repeated["discriminant_v2"] != split["discriminant_v2"],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "sign, coefficient valuation, first leading residue, sign multiplicity, and tropical root data can agree while exact collision type differs",
        "models": rows,
        "shared_shadow": {"sign": (1, -1, 1), "v2": (0, 1, 0), "leading_residue_mod2": (1, 1, 1)},
        "separator": "the discriminant is 0 for (T-1)^2 and 32 for T^2-6T+1",
        "typed_consequence": "collision analysis needs a discriminant/order or deeper residue packet above the signed tropical shadow",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
