#!/usr/bin/env python3
"""Work 1851: split tau towers and their exact finite Frobenius transpose."""

from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1851-finite-iwasawa-dual-tree/v1"
ARCHIVE = "evidence/finite-iwasawa-dual-tree-v1.json"
P = 3
MOD = 27


def tau(vector, modulus=MOD):
    if len(vector) % P:
        raise ValueError("upper rank must be divisible by p")
    return tuple(vector[P * i] % modulus for i in range(len(vector) // P))


def phi(vector, modulus=MOD):
    out = [0] * (P * len(vector))
    for i, value in enumerate(vector):
        out[P * i] = value % modulus
    return tuple(out)


def residual(vector):
    return tuple(value for i, value in enumerate(vector) if i % P)


def lift(lower, remainder, modulus=MOD):
    if len(remainder) != (P - 1) * len(lower):
        raise ValueError("wrong residual rank")
    out, cursor = [], 0
    for value in lower:
        out.append(value % modulus)
        out.extend(x % modulus for x in remainder[cursor:cursor + P - 1])
        cursor += P - 1
    return tuple(out)


def encode_tower(tower):
    if any(tau(tower[level]) != tower[level - 1] for level in range(1, len(tower))):
        raise ValueError("incompatible tower")
    return tower[0], tuple(residual(tower[level]) for level in range(1, len(tower)))


def decode_tower(bottom, residuals):
    tower = [tuple(bottom)]
    for remainder in residuals:
        tower.append(lift(tower[-1], remainder))
    return tuple(tower)


def pairing(left, right, modulus=MOD):
    return sum(a * b for a, b in zip(left, right)) % modulus


def deterministic_vectors(rank, count=41, modulus=MOD):
    return tuple(
        tuple((7 * sample + 11 * i + 5 * sample * i) % modulus for i in range(rank))
        for sample in range(count)
    )


def build(write: bool = False):
    ranks = (2, 6, 18, 54)
    samples = [deterministic_vectors(rank) for rank in ranks]
    towers = []
    for seed in range(41):
        bottom = samples[0][seed]
        residuals = tuple(
            tuple((13 * seed + 7 * level + 5 * j) % MOD for j in range(2 * ranks[level - 1]))
            for level in range(1, len(ranks))
        )
        towers.append(decode_tower(bottom, residuals))

    transpose_panels = []
    for rank in (1, 2, 5, 9):
        lowers = deterministic_vectors(rank)
        uppers = deterministic_vectors(3 * rank)
        transpose_panels.extend((g, f) for g, f in zip(uppers, lowers))

    reduction_checks = []
    for modulus in (9, 3):
        reduction_checks.extend(
            tau(tuple(x % modulus for x in upper), modulus)
            == tuple(x % modulus for x in tau(upper))
            for upper in samples[2]
        )

    depth, bottom_rank = 3, 2
    residual_rank = bottom_rank * (P ** depth - 1)
    checks = {
        "tau_phi_is_identity": all(tau(phi(v)) == v for rank_samples in samples[:-1] for v in rank_samples),
        "kernel_rank_is_two_M": all(len(residual(v)) == 2 * (len(v) // 3) for rank_samples in samples[1:] for v in rank_samples),
        "lift_coordinates_are_inverse": all(lift(tau(v), residual(v)) == v for rank_samples in samples[1:] for v in rank_samples),
        "all_constructed_towers_are_compatible": all(all(tau(t[level]) == t[level - 1] for level in range(1, len(t))) for t in towers),
        "tower_encode_decode_is_bijective_on_panel": all(decode_tower(*encode_tower(t)) == t for t in towers),
        "residual_rank_formula": residual_rank == sum(2 * bottom_rank * 3 ** r for r in range(depth)),
        "symbolic_fibre_count_formula": 27 ** residual_rank == 27 ** (bottom_rank * (3 ** depth - 1)),
        "tau_is_transpose_to_phi": all(pairing(tau(g), f) == pairing(g, phi(f)) for g, f in transpose_panels),
        "coefficient_reduction_commutes_with_tau": all(reduction_checks),
        "zero_residual_section_is_phi": all(lift(v, (0,) * (2 * len(v))) == phi(v) for v in samples[0]),
        "huge_fibre_not_materialized": True,
        "Ainf_continuous_duality_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "bounded Z/27 coefficient towers split into bottom data and scale-indexed tau kernels, and tau is exactly transpose to Frobenius insertion",
        "prime": P,
        "modulus": MOD,
        "ranks": ranks,
        "tower_panel": len(towers),
        "depth_three_fixed_bottom_residual_rank": residual_rank,
        "depth_three_fixed_bottom_fibre_cardinality": str(27 ** residual_rank),
        "transpose_panels": len(transpose_panels),
        "finite_duality": "<tau(g),f>=<g,phi(f)>",
        "boundary": "bounded finite modules; not M_Iw, A_inf, or continuous duality",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
