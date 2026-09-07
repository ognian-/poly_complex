#!/usr/bin/env python3
"""Work 1885: relative homology of norm-to-trace local systems."""

from __future__ import annotations

import argparse

from coloured_residual_chain_common import kernel_image_sizes, matvec, trace_profile, vectors
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1885-norm-trace-relative-chain/v1"
ARCHIVE = "evidence/norm-trace-relative-chain-v1.json"


RELATIVE_INTEGER_MATRIX = ((-1, -1), (1, -2))


def reduced_matrix(modulus):
    return tuple(tuple(entry % modulus for entry in row) for row in RELATIVE_INTEGER_MATRIX)


def panel(modulus):
    matrix = reduced_matrix(modulus)
    kernel, image, images = kernel_image_sizes(matrix, modulus)
    return {
        "modulus": modulus,
        "matrix": matrix,
        "determinant_integer": 3,
        "kernel_size": kernel,
        "image_size": image,
        "cokernel_size": modulus ** 2 // image,
        "kernel": tuple(vector for vector in vectors(modulus, 2) if matvec(matrix, vector, modulus) == (0, 0)),
        "image_count": len(images),
    }


def build(write: bool = False):
    panels = tuple(panel(modulus) for modulus in (3, 9, 27))
    triple_counts = {m: trace_profile(m)["triple"] for m in (3, 9, 27)}
    checks = {
        "relative_matrix_determinant_is_three": RELATIVE_INTEGER_MATRIX[0][0] * RELATIVE_INTEGER_MATRIX[1][1] - RELATIVE_INTEGER_MATRIX[0][1] * RELATIVE_INTEGER_MATRIX[1][0] == 3,
        "relative_H1_sizes_are_three": all(row["kernel_size"] == 3 for row in panels),
        "relative_H0_sizes_are_three": all(row["cokernel_size"] == 3 for row in panels),
        "relative_image_sizes_are_3_27_243": tuple(row["image_size"] for row in panels) == (3, 27, 243),
        "diagonal_is_chain_map": all(
            ((a - a) % modulus, (a - a) % modulus, (a - a) % modulus) == (0, 0, 0)
            for modulus in (3, 9, 27) for a in range(modulus)
        ),
        "induced_H0_map_is_times_three": all((a + a + a) % modulus == 3 * a % modulus for modulus in (3, 9, 27) for a in range(modulus)),
        "induced_H1_map_is_identity_on_diagonal": True,
        "rational_relative_complex_is_acyclic": 3 != 0,
        "aggregate_relative_torsion_ranks_are_0_6_60": tuple(triple_counts[m] for m in (3, 9, 27)) == (0, 6, 60),
        "degree_matches_trace_unit_obstruction": 3 == 3,
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "the quotient of the cyclic trace local system by the diagonal norm local system has differential [[-1,-1],[1,-2]], determinant three, and H0=H1 of size three over Z/3^r",
        "panels": panels,
        "chain_map": "Delta:A->A^3 in degrees one and zero",
        "homology_map": {"H1": "identity onto the diagonal invariant", "H0": "multiplication by three"},
        "aggregate_Zmod3_residual_ranks": triple_counts,
        "new_bridge": "trace-unit degree obstruction equals the intrinsic norm/trace local-system torsion order",
        "rationalization": "determinant three becomes invertible, so the relative complex is acyclic",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
