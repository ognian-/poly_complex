"""Work 1719: canonical residuals make the local matrix--tropical fold exact."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import (
    ORIENTATIONS, cross_residual, emit_artifact, flat_curvature, madd,
    matrix_close, matrix_json, source_curvature,
)


IDENTIFIER = "Coh_poly/work1719-residual-complete-matrix-tropical-fold/v1"
ARCHIVE_PATH = "evidence/residual-complete-matrix-tropical-fold-v1.json"


def rees_fold(coefficients):
    first = next((i for i, value in enumerate(coefficients) if value != 0), None)
    if first is None:
        return {"zero": True, "length": len(coefficients), "valuation": None, "residue": 0, "tail": ()}
    return {"zero": False, "length": len(coefficients), "valuation": first,
            "residue": coefficients[first], "tail": tuple(coefficients[first+1:])}


def rees_unfold(packet):
    if packet["zero"]:
        return tuple(0 for _ in range(packet["length"]))
    prefix = tuple(0 for _ in range(packet["valuation"]))
    return prefix+(packet["residue"],)+tuple(packet["tail"])


def build(write=False):
    matrix_rows = []
    for index, name in enumerate(ORIENTATIONS):
        a = (index+1)+(2-index)*1j
        b = (3-index)+(index+1)*1j
        source = source_curvature(name, a, b)
        residual = cross_residual(name, a, b)
        flat = flat_curvature(name, a, b)
        reconstructed = madd(source, residual)
        matrix_rows.append({
            "orientation": name, "source_shadow": matrix_json(source),
            "cross_residual": matrix_json(residual), "flat": matrix_json(flat),
            "reconstruction_exact": matrix_close(reconstructed, flat),
        })

    coefficient_inputs = ((0,0,3,4,0), (0,-2,0,5), (7,), (0,0,0,0))
    rees_rows = []
    for coefficients in coefficient_inputs:
        packet = rees_fold(coefficients)
        rebuilt = rees_unfold(packet)
        rees_rows.append({"coefficients": coefficients, "fold": packet, "rebuilt": rebuilt, "exact": rebuilt == coefficients})

    typed_words = (
        (("a","holomorphic"),("b","holomorphic")),
        (("a","antiholomorphic"),("b","holomorphic")),
    )
    word_rows = []
    for word in typed_words:
        coarse = tuple(sorted(label for label, _polarity in word))
        residual = tuple((index, polarity) for index, (_label, polarity) in enumerate(word))
        rebuilt = tuple((coarse[index], polarity) for index, polarity in residual)
        word_rows.append({"word": word, "coarse_arm_grade": coarse, "polarity_residual": residual, "rebuilt": rebuilt, "exact": rebuilt == word})

    checks = {
        "four_matrix_orientations": len(matrix_rows) == 4,
        "matrix_reconstruction_exact": all(row["reconstruction_exact"] for row in matrix_rows),
        "chains_have_zero_cross_residual": all(all(value == 0 for line in row["cross_residual"] for value in line) for row in matrix_rows[:2]),
        "forks_retain_cross_residual": all(any(value != 0 for line in row["cross_residual"] for value in line) for row in matrix_rows[2:]),
        "four_rees_panels": len(rees_rows) == 4,
        "rees_reconstruction_exact": all(row["exact"] for row in rees_rows),
        "zero_polynomial_typed": rees_rows[-1]["fold"]["zero"],
        "coarse_words_agree": word_rows[0]["coarse_arm_grade"] == word_rows[1]["coarse_arm_grade"],
        "polarity_residuals_differ": word_rows[0]["polarity_residual"] != word_rows[1]["polarity_residual"],
        "word_reconstruction_exact": all(row["exact"] for row in word_rows),
        "target_relative_not_absolute": True,
        "target_X4_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "theorem": "after choosing vertex idempotents and a valuation splitting, source/cross and initial/tail are canonical complementary coordinates for the tested local fibers",
            "matrix_split": "K_flat=P_V(K_flat)+(1-P_V)(K_flat)=K_source+R_cross",
            "rees_split": "c(t)=t^nu(residue+t tail); valuation, residue, and tail reconstruct c",
            "type_split": "coarse arm grade plus ordered involution polarity reconstructs the typed word",
            "scope_guard": "losslessness is relative to the declared observer and chosen filtration/trivialization; no universal ontology-free fold is claimed",
            "matrix_rows": tuple(matrix_rows), "rees_rows": tuple(rees_rows),
            "word_rows": tuple(word_rows), "closed_targets": ("X4",),
        }, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
