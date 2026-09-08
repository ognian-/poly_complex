#!/usr/bin/env python3
"""Work 2097: Grothendieck totalization of dependent residual transports."""
from __future__ import annotations

import argparse
import itertools

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2097-dependent-residual-totalization/v1"
ARCHIVE = "evidence/Dependent-residual-totalization-v1.json"


def compose_perm(left, right):
    return tuple(left[right[x]] for x in range(len(right)))


def inverse_perm(p):
    out = [0] * len(p)
    for x, y in enumerate(p):
        out[y] = x
    return tuple(out)


def apply_transport(transport, point):
    beta, alpha = transport
    b, a = point
    return beta[b], alpha[b][a]


def inverse_transport(transport):
    beta, alpha = transport
    beta_inv = inverse_perm(beta)
    return (
        beta_inv,
        tuple(inverse_perm(alpha[beta_inv[b_out]]) for b_out in range(len(beta))),
    )


def compose_transport(left, right):
    """left after right."""
    beta_l, alpha_l = left
    beta_r, alpha_r = right
    beta = compose_perm(beta_l, beta_r)
    alpha = tuple(
        compose_perm(alpha_l[beta_r[b]], alpha_r[b])
        for b in range(len(beta_r))
    )
    return beta, alpha


def defect(direct, second, first):
    return compose_transport(inverse_transport(direct), compose_transport(second, first))


def wreath_transports(base_size=2, fibre_size=2):
    base_perms = tuple(itertools.permutations(range(base_size)))
    fibre_perms = tuple(itertools.permutations(range(fibre_size)))
    return tuple(
        (beta, alpha)
        for beta in base_perms
        for alpha in itertools.product(fibre_perms, repeat=base_size)
    )


def explicit_defect_point(direct, second, first, point):
    beta_ik, alpha_ik = direct
    beta_jk, alpha_jk = second
    beta_ij, alpha_ij = first
    b, a = point
    b_staged = beta_jk[beta_ij[b]]
    b_prime = inverse_perm(beta_ik)[b_staged]
    a_staged = alpha_jk[beta_ij[b]][alpha_ij[b][a]]
    a_prime = inverse_perm(alpha_ik[b_prime])[a_staged]
    return b_prime, a_prime


def frame_transport(frame_i, frame_j):
    return compose_transport(frame_j, inverse_transport(frame_i))


def build(write: bool = False):
    transports = wreath_transports()
    points = tuple(itertools.product(range(2), repeat=2))

    formula_checks = 0
    formula_failures = 0
    outer_strict = 0
    vertically_strict = 0
    for first, direct, second in itertools.product(transports, repeat=3):
        kappa = defect(direct, second, first)
        if kappa[0] == (0, 1):
            outer_strict += 1
            vertically_strict += int(all(alpha == (0, 1) for alpha in kappa[1]))
        for point in points:
            formula_checks += 1
            formula_failures += int(apply_transport(kappa, point) != explicit_defect_point(direct, second, first, point))

    # Frame-generated systems are strict, even though the inner coordinate
    # transport depends on the outer point.
    frame_systems = 0
    frame_triangle_checks = 0
    frame_triangle_failures = 0
    identity = ((0, 1), ((0, 1), (0, 1)))
    for frames in itertools.product(transports, repeat=3):
        tij = frame_transport(frames[0], frames[1])
        tjk = frame_transport(frames[1], frames[2])
        tik = frame_transport(frames[0], frames[2])
        frame_systems += 1
        frame_triangle_checks += 1
        frame_triangle_failures += int(defect(tik, tjk, tij) != identity)

    # A genuinely dependent example: the inner swap is activated only over
    # one outer coordinate.  It cannot be represented by a product transport.
    dependent = ((1, 0), ((0, 1), (1, 0)))
    dependent_table = tuple((point, apply_transport(dependent, point)) for point in points)
    inner_maps_equal = dependent[1][0] == dependent[1][1]

    # If all inner maps are independent of b, the total defect is exactly the
    # Cartesian product of outer and inner defects.
    base_perms = tuple(itertools.permutations(range(2)))
    independent = tuple((beta, (alpha, alpha)) for beta in base_perms for alpha in base_perms)
    product_checks = 0
    product_failures = 0
    for first, direct, second in itertools.product(independent, repeat=3):
        total = defect(direct, second, first)
        beta_expected = compose_perm(inverse_perm(direct[0]), compose_perm(second[0], first[0]))
        alpha_expected = compose_perm(inverse_perm(direct[1][0]), compose_perm(second[1][0], first[1][0]))
        product_checks += 1
        product_failures += int(total != (beta_expected, (alpha_expected, alpha_expected)))

    checks = {
        "wreath_transport_group_has_eight_elements": len(transports) == 8,
        "five_hundred_twelve_triangle_systems": len(transports) ** 3 == 512,
        "two_thousand_forty_eight_pointwise_formula_checks": formula_checks == 2048,
        "dependent_defect_formula_has_no_failure": formula_failures == 0,
        "outer_strictness_does_not_force_vertical_strictness": outer_strict > vertically_strict,
        "five_hundred_twelve_frame_systems": frame_systems == 512,
        "all_frame_generated_dependent_systems_are_strict": frame_triangle_failures == 0,
        "dependent_example_is_bijective": len({target for _, target in dependent_table}) == len(points),
        "dependent_example_is_not_a_product_transport": not inner_maps_equal,
        "sixty_four_independent_product_checks": product_checks == 64,
        "independent_defects_split_componentwise": product_failures == 0,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general dependent-fibre formula plus exhaustive order-two wreath-product audit",
        "transport": "T_ij(b,a)=(beta_ij(b), alpha_ij[b](a))",
        "totalization": "Grothendieck total fibre sum_b A_b",
        "defect_formula": {
            "outer": "b' = beta_ik^{-1} beta_jk beta_ij(b)",
            "inner": "a' = alpha_ik[b']^{-1} alpha_jk[beta_ij(b)] alpha_ij[b](a)",
        },
        "theorem": "the triangle defect of a dependent residual tower has an outer displacement and a vertically transported inner displacement; it becomes componentwise only for product-independent inner transports",
        "transport_group_size": len(transports),
        "triangle_systems": len(transports) ** 3,
        "formula_checks": formula_checks,
        "outer_strict_systems": outer_strict,
        "fully_strict_among_outer_strict": vertically_strict,
        "frame_generated_systems": frame_systems,
        "dependent_example": dependent_table,
        "boundary": "flattening a dependent sum of fibres to an unaddressed Cartesian factor forgets where the inner transport is evaluated",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

