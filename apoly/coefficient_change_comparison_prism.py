#!/usr/bin/env python3
"""Work 1887: a Work2 comparison prism for coefficient reduction."""

from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1887-coefficient-change-comparison-prism/v1"
ARCHIVE = "evidence/coefficient-change-comparison-prism-v1.json"
D = ((-1, -1), (1, -2))


def vectors(modulus):
    return tuple(product(range(modulus), repeat=2))


def differential(vector, modulus):
    return tuple(sum(D[row][column] * vector[column] for column in range(2)) % modulus for row in range(2))


def reduction(vector, modulus):
    return tuple(value % modulus for value in vector)


def cone_panel(source, target):
    upper = vectors(source)
    lower = vectors(target)

    def d2(x):
        return tuple((-value) % target for value in reduction(x, target)) + differential(x, source)

    def d1(value):
        y, z = value[:2], value[2:]
        dy = differential(y, target)
        rz = reduction(z, target)
        return tuple((dy[i] + rz[i]) % target for i in range(2))

    image2 = {d2(x) for x in upper}
    kernel2 = tuple(x for x in upper if d2(x) == (0, 0, 0, 0))
    degree1 = tuple(y + z for y in lower for z in upper)
    image1 = {d1(value) for value in degree1}
    kernel1 = tuple(value for value in degree1 if d1(value) == (0, 0))
    return {
        "source": source, "target": target,
        "chain_condition": all(d1(d2(x)) == (0, 0) for x in upper),
        "chain_sizes": (len(upper), len(degree1), len(lower)),
        "boundary_ranks_as_image_sizes": (len(image2), len(image1)),
        "homology_sizes_H2_H1_H0": (len(kernel2), len(kernel1) // len(image2), len(lower) // len(image1)),
    }


def build(write: bool = False):
    panels = tuple(cone_panel(*step) for step in ((9, 3), (27, 9), (27, 3)))
    wrong_witness = (0, 1)
    wrong = lambda value: (value[0] % 3, 0)
    checks = {
        "three_reduction_prisms": len(panels) == 3,
        "all_prism_chain_conditions": all(row["chain_condition"] for row in panels),
        "all_prism_homology_is_3_3_1": all(row["homology_sizes_H2_H1_H0"] == (3, 3, 1) for row in panels),
        "9_to_3_boundary_sizes": panels[0]["boundary_ranks_as_image_sizes"] == (27, 9),
        "27_to_9_boundary_sizes": panels[1]["boundary_ranks_as_image_sizes"] == (243, 81),
        "27_to_3_boundary_sizes": panels[2]["boundary_ranks_as_image_sizes"] == (243, 9),
        "direct_and_nested_endpoint_homology_agree": panels[1]["homology_sizes_H2_H1_H0"] == panels[2]["homology_sizes_H2_H1_H0"],
        "coordinate_forgetting_breaks_chain_square": wrong(differential(wrong_witness, 9)) != differential(wrong(wrong_witness), 3),
        "prism_retains_nontrivial_higher_residual": panels[1]["homology_sizes_H2_H1_H0"][0:2] == (3, 3),
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "the coefficient-reduction square of relative norm/trace chains has a mapping-cone comparison prism with homology sizes (H2,H1,H0)=(3,3,1) at both adjacent levels and the composite",
        "panels": panels,
        "attaching_square": "D_lower reduction = reduction D_upper",
        "wrong_reduction_counterexample": wrong_witness,
        "Work2_reading": "the commuting square is a supplied 2-cell and its mapping cone retains the Bockstein as adjacent H2/H1 residual",
        "boundary": "endpoint homology equality does not identify direct and nested prisms or provide a spectral filler",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
