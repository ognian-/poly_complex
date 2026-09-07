"""Work 1809: endpoint BGP as rank-one Pluecker duality and its metric loss."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1809-BGP-hyperfield-rank-shadow/v1"
ARCHIVE_PATH = "evidence/BGP-hyperfield-rank-shadow-v1.json"


def sign(x): return 0 if x == 0 else (1 if x > 0 else -1)


def v2(x):
    if x == 0: return None
    x = abs(x); result = 0
    while x % 2 == 0:
        x //= 2; result += 1
    return result


def leading_mod2(x):
    value = v2(x)
    return None if value is None else (x // (2 ** value)) % 2


def dual(row): return (-row[1], row[0])
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def norm_sq(a): return dot(a, a)


def packet(row):
    kernel = dual(row)
    return {
        "row": row, "kernel_generator": kernel,
        "orthogonality": dot(row, kernel),
        "row_norm_sq": norm_sq(row), "kernel_norm_sq": norm_sq(kernel),
        "sign_shadow": tuple(sign(x) for x in row),
        "kernel_sign_shadow": tuple(sign(x) for x in kernel),
        "Krasner_support": tuple(int(x != 0) for x in row),
        "kernel_Krasner_support": tuple(int(x != 0) for x in kernel),
        "v2_shadow": tuple(v2(x) for x in row),
        "kernel_v2_shadow": tuple(v2(x) for x in kernel),
        "first_residue_mod2": tuple(leading_mod2(x) for x in row),
        "parameter_shift_p": norm_sq(row),
    }


def build(write=False):
    first, second = packet((1, 1)), packet((1, 3))
    boundary = packet((1, 0))
    checks = {
        "kernel_vectors_are_exact": all(row["orthogonality"] == 0 for row in (first, second, boundary)),
        "reflection_preserves_norm": all(row["row_norm_sq"] == row["kernel_norm_sq"] for row in (first, second, boundary)),
        "projective_involution": dual(dual(first["row"])) == tuple(-x for x in first["row"]),
        "sign_duality_is_negate_swap": first["kernel_sign_shadow"] == (-1, 1),
        "valuation_duality_is_swap": first["kernel_v2_shadow"] == tuple(reversed(first["v2_shadow"])),
        "support_boundary_is_swapped": boundary["Krasner_support"] == (1, 0) and boundary["kernel_Krasner_support"] == (0, 1),
        "hostile_rows_have_same_enriched_coarse_shadow": all(first[key] == second[key] for key in ("sign_shadow", "Krasner_support", "v2_shadow", "first_residue_mod2")),
        "hostile_rows_have_different_metric_shift": first["parameter_shift_p"] == 2 and second["parameter_shift_p"] == 10,
        "coefficient_shadow_has_no_Lyapunov_authority": first["parameter_shift_p"] != second["parameter_shift_p"],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "rank-one endpoint BGP reflection is projective Pluecker duality (a,b)->(-b,a), descending to sign, Krasner, and tropical coordinate shadows, but these shadows do not determine its metric parameter shift",
        "models": (first, second, boundary),
        "matroid_view": "a nonzero 1x2 row realizes a rank-one matroid; its kernel is the complementary rank-one dual",
        "hyperfield_transport": {"sign": "(-sign b, sign a)",
                                 "Krasner": "swap support coordinates",
                                 "tropical": "swap coordinate valuations"},
        "Coxeter_coherence": "J^2=-I, hence reflection is involutive after projectivizing",
        "strict_control": "rows (1,1) and (1,3) have equal sign, support, v2, and first residue shadows but p=2 and p=10",
        "boundary": "matroid/hyperfield reflection certifies rank and incidence transport only; it cannot supply the Hermitian norm, BGP parameter connection, or Lyapunov inequality",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
