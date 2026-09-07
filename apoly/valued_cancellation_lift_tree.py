"""Work 1812: nested cancellation witnesses across the H3 -> H2 -> H1 tower."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_hyperfield_truncation_tower import shadow, project

IDENTIFIER = "Coh_poly/work1812-valued-cancellation-lift-tree/v1"
ARCHIVE_PATH = "evidence/valued-cancellation-lift-tree-v1.json"


def branch(representative):
    return {
        "right_representative": representative,
        "right_shadows_H1_H2_H3": tuple(shadow(representative, n) for n in (1, 2, 3)),
        "sum_with_one": representative + 1,
        "sum_shadows_H1_H2_H3": tuple(shadow(representative + 1, n) for n in (1, 2, 3)),
    }


def build(write=False):
    branches = tuple(branch(value) for value in (2, 8, 26, -1))
    H1_input = shadow(2, 1)
    H2_groups = {}
    H3_groups = {}
    for row in branches:
        H2_groups.setdefault(str(row["right_shadows_H1_H2_H3"][1]), []).append(row["right_representative"])
        H3_groups.setdefault(str(row["right_shadows_H1_H2_H3"][2]), []).append(row["right_representative"])
    checks = {
        "all_four_share_H1_input": all(row["right_shadows_H1_H2_H3"][0] == H1_input for row in branches),
        "H1_outputs_have_depths_1_2_3_and_zero": tuple(row["sum_with_one"] for row in branches) == (3, 9, 27, 0),
        "H2_splits_depth_one_from_deeper": branches[0]["right_shadows_H1_H2_H3"][1] != branches[1]["right_shadows_H1_H2_H3"][1],
        "H2_retains_8_26_minus1_together": len({row["right_shadows_H1_H2_H3"][1] for row in branches[1:]}) == 1,
        "H3_splits_depth_two_from_deeper": branches[1]["right_shadows_H1_H2_H3"][2] != branches[2]["right_shadows_H1_H2_H3"][2],
        "H3_retains_26_and_minus1_together": branches[2]["right_shadows_H1_H2_H3"][2] == branches[3]["right_shadows_H1_H2_H3"][2],
        "all_projections_commute": all(project(row["right_shadows_H1_H2_H3"][2], 1) == row["right_shadows_H1_H2_H3"][0] for row in branches),
        "successive_refinement_is_strict": len(H2_groups) == 2 and len(H3_groups) == 3,
        "zero_lift_not_selected_at_any_displayed_level": all(branches[-1]["right_shadows_H1_H2_H3"][n-1] == shadow(3 ** n - 1, n) for n in (1, 2, 3)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "the cancellation witnesses for 1+[-1] form a strict nested lift tree: each added angular digit separates one finite cancellation depth while retaining a zero/deeper branch",
        "branches": branches,
        "H2_fibres_over_H1": H2_groups,
        "H3_fibres_over_H1": H3_groups,
        "general_branch": "at level n, -1 and 3^n-1 have the same input shadow while their sums are 0 and 3^n",
        "nested_fold_law": "forget H3->H1 equals forget H3->H2 followed by H2->H1, while the union of compatible witness lifts preserves every displayed branch",
        "inverse_limit_meaning": "an infinite compatible angular-digit branch selects a 3-adic unit; no finite truncation selects the exact representative -1",
        "lifting_boundary": "compatible finite shadows are necessary data for a lift but effectivity/completeness is an additional inverse-limit theorem",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
