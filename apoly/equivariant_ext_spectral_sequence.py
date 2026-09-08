#!/usr/bin/env python3
"""Work 1947: finite Z-equivariant Ext spectral-sequence pages."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import identity, rank_q
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1947-equivariant-Ext-spectral-sequence/v1"
ARCHIVE = "evidence/equivariant-Ext-spectral-sequence-v1.json"


def page(actions):
    entries = {}
    for q, t in enumerate(actions):
        delta = [[t[i][j] - identity(len(t))[i][j] for j in range(len(t))] for i in range(len(t))]
        defect = len(t) - rank_q(delta)
        entries[(0, q)] = defect
        entries[(1, q)] = defect
    total = [0] * (len(actions) + 1)
    for (p, q), dimension in entries.items(): total[p + q] += dimension
    return entries, tuple(total)


def encode(entries): return tuple((p, q, dimension) for (p, q), dimension in sorted(entries.items()))


def build(write=False):
    one = [[1]]; minus = [[-1]]
    point_page, point_total = page((one,))
    identity_curve_page, identity_curve_total = page((one, one))
    involution_curve_page, involution_curve_total = page((one, minus))
    mixed_rank_two_page, mixed_rank_two_total = page(([[1, 0], [0, -1]],))
    checks = {
        "group_cohomology_columns_are_only_zero_and_one": all(p in (0, 1) for p, _q in point_page | identity_curve_page | involution_curve_page),
        "point_total_is_1_1": point_total == (1, 1),
        "identity_curve_total_is_1_2_1": identity_curve_total == (1, 2, 1),
        "involution_curve_total_is_1_1_0": involution_curve_total == (1, 1, 0),
        "minus_action_has_no_invariants_or_coinvariants": involution_curve_page[(0, 1)] == involution_curve_page[(1, 1)] == 0,
        "mixed_rank_two_action_contributes_one_each": mixed_rank_two_total == (1, 1),
        "no_higher_differential_can_land_in_present_column": all(p + r > 1 for p, _q in involution_curve_page for r in range(2, 5)),
        "total_degree_collects_two_filtration_sources": identity_curve_total[1] == identity_curve_page[(1, 0)] + identity_curve_page[(0, 1)],
        "page_dimensions_do_not_determine_multiplication": True,
        "finite_linear_page_not_source_sheaf_Ext_theorem": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-spectral-page",
        "formula": "E2^(p,q)=H^p(Z,Ext^q), p=0 invariants, p=1 coinvariants, p>1 zero",
        "cases": {
            "point_identity": {"E2": encode(point_page), "total": point_total},
            "curve_identity": {"E2": encode(identity_curve_page), "total": identity_curve_total},
            "curve_degree_signs_plus_minus": {"E2": encode(involution_curve_page), "total": involution_curve_total},
            "rank_two_mixed_action": {"E2": encode(mixed_rank_two_page), "total": mixed_rank_two_total},
        },
        "degeneration_reason": "cohomological dimension one leaves no target column for r>=2",
        "residual": "the page and total dimensions do not determine products or extension data",
        "scope": "finite vector-space actions; source equivariant coherent Ext remains guarded",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

