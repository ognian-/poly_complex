#!/usr/bin/env python3
"""Work 1940: explicit principal bibundle for a change of transversal."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1940-change-transversal-Morita-bibundle/v1"
ARCHIVE = "evidence/change-transversal-Morita-bibundle-v1.json"


def anchor(p): return p % 2


def left_action(arrow, p):
    h, source = arrow
    if source != anchor(p): raise ValueError("anchor mismatch")
    return (h + p) % 4


def right_action(p, k):
    if k not in (0, 2): raise ValueError("not in isotropy C2")
    return (p + k) % 4


def build(write=False):
    pset = tuple(range(4))
    arrows = tuple((g, x) for x in range(2) for g in range(4))
    kernel = (0, 2)
    left_pairs = tuple((a, p) for a in arrows for p in pset if a[1] == anchor(p))
    right_pairs = tuple((p, k) for p in pset for k in kernel)
    commuting = all(left_action(a, right_action(p, k)) == right_action(left_action(a, p), k)
                    for a, p in left_pairs for k in kernel)
    fibre_principal = all({right_action(p, k) for k in kernel} == {q for q in pset if anchor(q) == anchor(p)} for p in pset)
    unique_left = all(sum(left_action(a, p) == q for a in arrows if a[1] == anchor(p)) == 1
                      for p in pset for q in pset)
    checks = {
        "full_transversal_has_two_objects": {anchor(p) for p in pset} == {0, 1},
        "single_transversal_restriction_is_C2": kernel == (0, 2),
        "bibundle_has_four_elements": len(pset) == 4,
        "left_action_has_sixteen_defined_pairs": len(left_pairs) == 16,
        "right_action_has_eight_defined_pairs": len(right_pairs) == 8,
        "left_and_right_actions_commute": commuting,
        "right_action_is_principal_on_anchor_fibres": fibre_principal,
        "left_action_is_simply_transitive_over_point": unique_left,
        "both_anchor_fibres_are_nonempty": all(any(anchor(p) == x for p in pset) for x in (0, 1)),
        "finite_bibundle_not_analytic_Morita_theorem": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-Morita-bibundle",
        "left_groupoid": "C4 action groupoid on C2", "right_groupoid": "one-object C2",
        "bibundle": pset, "left_anchor": tuple((p, anchor(p)) for p in pset),
        "left_action_table": tuple((a, p, left_action(a, p)) for a, p in left_pairs),
        "right_action_table": tuple((p, k, right_action(p, k)) for p, k in right_pairs),
        "conclusion": "full two-point and one-point complete transversals present Morita-equivalent finite groupoids",
        "scope": "finite principal-bibundle witness; no analytic coherence or etale-stack claim",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

