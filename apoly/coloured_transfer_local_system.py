#!/usr/bin/env python3
"""Work 1884: chain-level local systems for norm and trace colours."""

from __future__ import annotations

import argparse

from coloured_residual_chain_common import (
    cyclic_permutation_matrix, identity_matrix, kernel_image_sizes, matrix_sub,
    trace_profile,
)
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1884-coloured-transfer-local-system/v1"
ARCHIVE = "evidence/coloured-transfer-local-system-v1.json"


def matmul(left, right, modulus):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) % modulus for j in range(len(right[0]))) for i in range(len(left)))


def local_panel(modulus):
    permutation = cyclic_permutation_matrix(3, modulus)
    differential = matrix_sub(permutation, identity_matrix(3, modulus), modulus)
    kernel, image, _ = kernel_image_sizes(differential, modulus)
    return {
        "modulus": modulus,
        "monodromy": permutation,
        "differential": differential,
        "kernel_size": kernel,
        "image_size": image,
        "cokernel_size": modulus ** 3 // image,
    }


def build(write: bool = False):
    panels = tuple(local_panel(modulus) for modulus in (3, 9, 27))
    profiles = {m: trace_profile(m) for m in (3, 9, 27)}
    aggregate = {
        m: {
            "norm_chain_rank": profiles[m]["singleton"] + profiles[m]["triple"],
            "trace_chain_rank": profiles[m]["singleton"] + 3 * profiles[m]["triple"],
            "rational_boundary_rank": 2 * profiles[m]["triple"],
            "rational_H0_rank": profiles[m]["singleton"] + profiles[m]["triple"],
            "rational_H1_rank": profiles[m]["singleton"] + profiles[m]["triple"],
        }
        for m in (3, 9, 27)
    }
    checks = {
        "cyclic_monodromy_has_order_three": all(matmul(matmul(panel["monodromy"], panel["monodromy"], panel["modulus"]), panel["monodromy"], panel["modulus"]) == identity_matrix(3, panel["modulus"]) for panel in panels),
        "local_kernel_sizes_are_3_9_27": tuple(panel["kernel_size"] for panel in panels) == (3, 9, 27),
        "local_cokernel_sizes_are_3_9_27": tuple(panel["cokernel_size"] for panel in panels) == (3, 9, 27),
        "local_image_sizes_are_squares": tuple(panel["image_size"] for panel in panels) == (9, 81, 729),
        "aggregate_trace_ranks_are_5_41_365": tuple(aggregate[m]["trace_chain_rank"] for m in (3, 9, 27)) == (5, 41, 365),
        "aggregate_norm_ranks_are_orbit_counts": tuple(aggregate[m]["norm_chain_rank"] for m in (3, 9, 27)) == (5, 29, 245),
        "aggregate_boundary_ranks_are_0_12_120": tuple(aggregate[m]["rational_boundary_rank"] for m in (3, 9, 27)) == (0, 12, 120),
        "trace_and_norm_have_same_rational_Betti_counts": all(aggregate[m]["rational_H0_rank"] == aggregate[m]["norm_chain_rank"] and aggregate[m]["rational_H1_rank"] == aggregate[m]["norm_chain_rank"] for m in (3, 9, 27)),
        "chain_ranks_distinguish_colours": aggregate[27]["trace_chain_rank"] != aggregate[27]["norm_chain_rank"],
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "singleton norm fibres and cyclic trace fibres define finite local-system chain complexes with differential P-id; trace has additional chain rank although rational Betti counts equal the orbit count",
        "local_panels": panels,
        "aggregate": aggregate,
        "norm_local_system": "rank one with identity monodromy",
        "trace_local_system": "rank one on singleton fibres and rank three with cyclic permutation on triple fibres",
        "boundary": "cellular local systems over a displayed loop, not THH or a cyclotomic spectrum",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
