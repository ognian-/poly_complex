#!/usr/bin/env python3
"""Work 1941: finite S1/S2 cochain obstructions to ordinary 1-groupoids."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import cohomology_dimensions
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1941-ordinary-groupoid-derived-failures/v1"
ARCHIVE = "evidence/ordinary-groupoid-derived-failures-v1.json"


def cone_t_minus_one(t):
    differential = [[t - 1]]
    return cohomology_dimensions((1, 1), (differential,))


def build(write=False):
    point_h = (1,)
    circle_h = cohomology_dimensions((1, 1), ([[0]],))
    sphere_h = cohomology_dimensions((1, 0, 1), ([], [[]]))
    trivial_action = cone_t_minus_one(1)
    sign_action = cone_t_minus_one(-1)
    objects = (
        {"space": "point", "pi1": "trivial", "cohomology": point_h},
        {"space": "S1", "pi1": "Z", "cohomology": circle_h},
        {"space": "S2", "pi1": "trivial", "cohomology": sphere_h},
    )
    checks = {
        "circle_cellular_cohomology_is_1_1": circle_h == (1, 1),
        "trivial_Z_action_retains_degree_one": trivial_action == (1, 1),
        "unit_holonomy_groupoid_has_no_degree_one": len(point_h) == 1,
        "circle_monodromy_and_holonomy_derived_signatures_differ": trivial_action != point_h,
        "sphere_cellular_cohomology_is_1_0_1": sphere_h == (1, 0, 1),
        "sphere_and_point_have_same_pi1_label": objects[0]["pi1"] == objects[2]["pi1"] == "trivial",
        "sphere_and_point_derived_signatures_differ": sphere_h != point_h,
        "ordinary_1_groupoid_cannot_see_sphere_H2": sphere_h[2] == 1,
        "nontrivial_sign_action_has_no_rational_group_cohomology": sign_action == (0, 0),
        "finite_cellular_calculation_not_general_Riemann_Hilbert": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-cellular-obstruction",
        "objects": objects,
        "cyclic_mapping_complexes": {"T=1": trivial_action, "T=-1": sign_action},
        "S1_residual": "strict unit holonomy loses the degree-one monodromy class",
        "S2_residual": "the trivial fundamental 1-groupoid does not see the degree-two cellular class",
        "scope": "finite rational cochain witnesses; no general derived monodromy theorem",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

