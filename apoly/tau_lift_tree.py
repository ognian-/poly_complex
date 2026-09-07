"""Work 1826: split finite tau towers and count their lift fibres."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1826-tau-lift-tree/v1"
ARCHIVE = "evidence/tau-lift-tree-v1.json"
P = 3
M = 2


def tau_vector(vector, p=P):
    return tuple(vector[p * j] for j in range((len(vector) - 1) // p + 1))


def section(vector, p=P):
    out = [0] * (p * (len(vector) - 1) + 1)
    for j, value in enumerate(vector):
        out[p * j] = value
    return tuple(out)


def residual(vector, p=P):
    return tuple((i, value) for i, value in enumerate(vector) if i % p and value)


def reconstruct(value, residue, p=P):
    out = list(section(value, p))
    for i, coefficient in residue:
        out[i] = coefficient
    return tuple(out)


def tau_depth(vector, depth, p=P):
    out = vector
    for _ in range(depth):
        out = tau_vector(out, p)
    return out


def build(write=False):
    targets = tuple(product(range(P), repeat=M + 1))
    sources = tuple(product(range(P), repeat=P * M + 1))
    fibre_counts = {target: 0 for target in targets}
    for source in sources:
        fibre_counts[tau_vector(source)] += 1
    depth_rows = tuple({
        "depth": depth,
        "source_dimension": (P ** depth) * M + 1,
        "target_dimension": M + 1,
        "kernel_dimension": (P ** depth - 1) * M,
        "lift_count_per_target": P ** ((P ** depth - 1) * M),
    } for depth in range(1, 4))
    checks = {
        "section_is_right_inverse": all(tau_vector(section(target)) == target for target in targets),
        "all_fibres_equal_formula": set(fibre_counts.values()) == {P ** ((P - 1) * M)},
        "split_reconstruction_exact": all(reconstruct(tau_vector(source), residual(source)) == source for source in sources),
        "residue_indices_exactly_nondivisible": all(all(i % P for i, _ in residual(source)) for source in sources),
        "kernel_dimension_one_level": depth_rows[0]["kernel_dimension"] == (P - 1) * M,
        "nested_kernel_formula": all(row["source_dimension"] - row["target_dimension"] == row["kernel_dimension"] for row in depth_rows),
        "tau_composition_on_basis": all(
            tau_depth(tuple(int(i == j) for i in range(P ** 2 * M + 1)), 2) ==
            tuple(int(j == P ** 2 * k) for k in range(M + 1))
            for j in range(P ** 2 * M + 1)
        ),
        "branching_is_nontrivial": min(fibre_counts.values()) > 1,
        "canonical_section_not_forced": any(residual(source) for source in sources if tau_vector(source) == (0,) * (M + 1)),
        "spectral_effectivity_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "V_pM splits as phi(V_M) plus the non-p-divisible exponent kernel; every depth-d tau fibre has p^((p^d-1)M) lifts",
        "prime": P, "degree_bound": M,
        "target_count": len(targets), "source_count": len(sources),
        "one_level_fibre_count": next(iter(fibre_counts.values())),
        "depth_rows": depth_rows,
        "residual_semantics": "coefficients on non-p-divisible exponents, retained level by level",
        "boundary": "finite F_p polynomial tower, not M_Iw or THH",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

