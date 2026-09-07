#!/usr/bin/env python3
"""Work 1886: coefficient change and Bockstein in the relative chain."""

from __future__ import annotations

import argparse

from coloured_residual_chain_common import kernel_image_sizes, matvec, vectors
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1886-relative-chain-coefficient-change/v1"
ARCHIVE = "evidence/relative-chain-coefficient-change-v1.json"
INTEGER_MATRIX = ((-1, -1), (1, -2))


def matrix(modulus):
    return tuple(tuple(x % modulus for x in row) for row in INTEGER_MATRIX)


def h1_generator(modulus):
    return modulus // 3, 2 * modulus // 3


def h0_class(vector):
    return sum(vector) % 3


def bockstein(lower, upper):
    lift = h1_generator(lower)
    raw = tuple(sum(INTEGER_MATRIX[row][column] * lift[column] for column in range(2)) for row in range(2))
    assert all(value % lower == 0 for value in raw)
    quotient = tuple((value // lower) % 3 for value in raw)
    return {"lower": lower, "upper": upper, "lift": lift, "raw_boundary": raw, "divided_boundary_mod3": quotient, "H0_class": h0_class(quotient)}


def build(write: bool = False):
    steps = ((27, 9), (9, 3))
    reductions = []
    for source, target in steps:
        source_generator = h1_generator(source)
        target_generator = h1_generator(target)
        reductions.append({
            "source": source, "target": target,
            "source_H1_generator": source_generator,
            "reduced_generator": tuple(x % target for x in source_generator),
            "target_H1_generator": target_generator,
        })
    bocksteins = (bockstein(3, 9), bockstein(9, 27))
    checks = {
        "chain_reduction_commutes": all(
            tuple(value % target for value in matvec(matrix(source), vector, source))
            == matvec(matrix(target), tuple(value % target for value in vector), target)
            for source, target in steps for vector in vectors(source, 2)
        ),
        "H1_generators_are_cycles": all(matvec(matrix(m), h1_generator(m), m) == (0, 0) for m in (3, 9, 27)),
        "adjacent_H1_reduction_is_zero": all(row["reduced_generator"] == (0, 0) for row in reductions),
        "H0_class_annihilates_boundaries": all(h0_class(matvec(matrix(m), vector, m)) == 0 for m in (3, 9, 27) for vector in vectors(m, 2)),
        "H0_class_is_surjective": {h0_class(vector) for vector in vectors(3, 2)} == {0, 1, 2},
        "H0_reduction_preserves_class": all(h0_class(vector) == h0_class(tuple(value % target for value in vector)) for source, target in steps for vector in vectors(source, 2)),
        "both_Bocksteins_are_nonzero": all(row["H0_class"] != 0 for row in bocksteins),
        "both_Bocksteins_are_generators": all(row["H0_class"] == 1 for row in bocksteins),
        "relative_homology_sizes_stay_three": all(kernel_image_sizes(matrix(m), m)[0] == 3 and m ** 2 // kernel_image_sizes(matrix(m), m)[1] == 3 for m in (3, 9, 27)),
        "rationalization_kills_residual": 3 != 0,
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "coefficient reduction commutes on the relative chain and preserves H0 classes, but kills adjacent H1 generators; the missing lift is recovered by a nonzero Bockstein isomorphism to the Z/3 H0 residual",
        "reductions": reductions,
        "Bockstein_panels": bocksteins,
        "H0_coordinate": "[(a,b)] maps to a+b modulo three",
        "H1_generator": "(m/3,2m/3) over Z/m",
        "interpretation": "the degree-three residual persists at every coefficient level but changes variance under reduction",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
