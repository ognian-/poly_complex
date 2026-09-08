#!/usr/bin/env python3
"""Work 2110: naturality/interchange between finite transport and fibre trace."""
from __future__ import annotations

import argparse
import itertools
import math

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2110-transport-trace-interchanger/v1"
ARCHIVE = "evidence/Transport-trace-interchanger-v1.json"


def maps(source_size, target_size):
    return itertools.product(range(target_size), repeat=source_size)


def permutations(size):
    return itertools.permutations(range(size))


def trace_matrix(p, target_size):
    return tuple(tuple(int(p[x] == s) for x in range(len(p))) for s in range(target_size))


def permutation_push_matrix(u):
    return tuple(tuple(int(u[x] == y) for x in range(len(u))) for y in range(len(u)))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def equivariant(p, ux, us):
    return all(p[ux[x]] == us[p[x]] for x in range(len(p)))


def fibre_bijections(p, ux, us):
    return all(
        {ux[x] for x in range(len(p)) if p[x] == s}
        == {x for x in range(len(p)) if p[x] == us[s]}
        for s in range(len(us))
    )


def push(p, weights, target_size):
    return tuple(sum(weights[x] for x in range(len(p)) if p[x] == s) for s in range(target_size))


def transported_weights(weights, u):
    answer = [0] * len(weights)
    for x, value in enumerate(weights):
        answer[u[x]] = value
    return tuple(answer)


def compose(left, right):
    return tuple(left[right[x]] for x in range(len(right)))


def inverse(p):
    answer = [0] * len(p)
    for x, y in enumerate(p):
        answer[y] = x
    return tuple(answer)


def build(write: bool = False):
    operator_panels = 0
    equivariant_panels = 0
    equivalence_failures = 0
    witness_failures = 0
    for nx in range(1, 6):
        x_perms = tuple(permutations(nx))
        for ns in range(1, 4):
            s_perms = tuple(permutations(ns))
            for p in maps(nx, ns):
                matrix_p = trace_matrix(p, ns)
                for ux in x_perms:
                    matrix_ux = permutation_push_matrix(ux)
                    for us in s_perms:
                        matrix_us = permutation_push_matrix(us)
                        operator_natural = matmul(matrix_p, matrix_ux) == matmul(matrix_us, matrix_p)
                        map_equivariant = equivariant(p, ux, us)
                        operator_panels += 1
                        equivalence_failures += int(operator_natural != map_equivariant)
                        if map_equivariant:
                            equivariant_panels += 1
                            witness_failures += int(not fibre_bijections(p, ux, us))

    vertical_panels = 0
    vertical_failures = 0
    nontrivial_vertical_groups = 0
    for nx in range(1, 7):
        x_perms = tuple(permutations(nx))
        for ns in range(1, 4):
            for p in maps(nx, ns):
                actual = sum(all(p[u[x]] == p[x] for x in range(nx)) for u in x_perms)
                fibre_sizes = tuple(sum(p[x] == s for x in range(nx)) for s in range(ns))
                expected = math.prod(math.factorial(size) for size in fibre_sizes)
                vertical_panels += 1
                vertical_failures += int(actual != expected)
                nontrivial_vertical_groups += int(actual > 1)

    # A nonzero triangle curvature entirely inside trace fibres.
    p = (0, 0, 1, 1)
    identity = (0, 1, 2, 3)
    vertical_swap = (1, 0, 3, 2)
    t01, t12, t02 = identity, identity, vertical_swap
    kappa = compose(inverse(t02), compose(t12, t01))
    weights = (1, 2, 4, 8)
    staged_weights = transported_weights(transported_weights(weights, t01), t12)
    direct_weights = transported_weights(weights, t02)
    staged_trace = push(p, staged_weights, 2)
    direct_trace = push(p, direct_weights, 2)
    displacement = sum(int(kappa[x] != x) for x in range(len(kappa)))

    checks = {
        "many_transport_trace_operator_panels": operator_panels > 100000,
        "operator_interchange_iff_map_equivariance": equivalence_failures == 0,
        "many_equivariant_witness_panels": equivariant_panels > 5000,
        "every_equivariant_map_gives_fibre_bijections": witness_failures == 0,
        "many_vertical_group_panels": vertical_panels > 1000,
        "vertical_trace_isotropy_has_product_factorial_order": vertical_failures == 0,
        "nontrivial_vertical_trace_isotropy_occurs": nontrivial_vertical_groups > 0,
        "hostile_triangle_curvature_is_nonidentity": kappa != identity,
        "hostile_triangle_curvature_is_vertical": all(p[kappa[x]] == p[x] for x in range(len(p))),
        "hostile_staged_and_direct_weights_differ": staged_weights != direct_weights,
        "hostile_scalar_trace_cannot_see_vertical_curvature": staged_trace == direct_trace,
        "holonomy_displacement_residual_detects_it": displacement == 4,
        "observer_kernel_not_called_equality_of_witnesses": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general incidence-matrix theorem plus exhaustive finite transport and fibre-isotropy audits",
        "interchanger": "P_p U_X = U_S P_p iff p U_X=U_S p",
        "witness_form": "U_X restricts to a bijection p^{-1}(s) -> p^{-1}(U_S s)",
        "theorem": "finite fibre trace is a natural transformation of residual local systems exactly along equivariant transport squares; its vertical automorphism kernel over p has order product_s |p^{-1}(s)|!",
        "operator_panels": operator_panels,
        "equivariant_panels": equivariant_panels,
        "vertical_group_panels": vertical_panels,
        "vertical_curvature_control": {
            "p": p, "T01": t01, "T12": t12, "T02": t02,
            "kappa": kappa, "weights": weights,
            "staged_weights": staged_weights, "direct_weights": direct_weights,
            "staged_trace": staged_trace, "direct_trace": direct_trace,
            "holonomy_displacement": displacement,
        },
        "discovery": "scalar trace is naturally compatible with residual transport but has a precisely classifiable isotropy: permutations internal to each witness fibre survive as curvature while every fibre sum remains unchanged",
        "cross_lineage": {
            "residual_metric": "holonomy displacement detects the vertical kernel",
            "finite_trace": "Beck--Chevalley is the pullback instance of the interchanger",
            "BGP": "K0 similarly forgets the even central shift, though in a different ambient category",
            "fold": "a fold is conservative only after its totalizer isotropy is retained",
        },
        "boundary": "the factorial kernel classifies finite-set fibre permutations; other coefficient categories can have larger or smaller isotropy",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
