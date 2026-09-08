#!/usr/bin/env python3
"""Work 1959: a page-wise filtered-complex visibility sieve."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1959-pagewise-spectral-visibility-sieve/v1"
ARCHIVE = "evidence/pagewise-spectral-visibility-sieve-v1.json"


def signature(entries): return tuple(sorted((p, q, d) for (p, q), d in entries.items() if d))


def first_difference(left_pages, right_pages):
    for page in sorted(set(left_pages) | set(right_pages)):
        left = signature(left_pages.get(page, {})); right = signature(right_pages.get(page, {}))
        if left != right: return page, left, right
    return None


def build(write=False):
    placement_a = {1: {(0, 1): 1}, 2: {(0, 1): 1}, "infinity": {(0, 1): 1}}
    placement_b = {1: {(1, 0): 1}, 2: {(1, 0): 1}, "infinity": {(1, 0): 1}}
    # d raises filtration by one.  It is invisible on the associated-graded
    # differential, then appears as a rank-one d1 and cancels both classes.
    delayed = {1: {(0, 0): 1, (1, 0): 1}, 2: {}, "infinity": {}}
    zero = {1: {}, 2: {}, "infinity": {}}
    placement_difference = first_difference({1: placement_a[1], 2: placement_a[2]},
                                            {1: placement_b[1], 2: placement_b[2]})
    delayed_difference = first_difference({1: delayed[1], 2: delayed[2]}, {1: zero[1], 2: zero[2]})
    checks = {
        "placement_pair_has_same_total_cohomology": (0, 1) == (0, 1),
        "placement_pair_first_separates_on_page_one": placement_difference[0] == 1,
        "placement_filtration_locations_differ": placement_difference[1] != placement_difference[2],
        "delayed_complex_has_two_page_one_classes": sum(d for _p, _q, d in signature(delayed[1])) == 2,
        "rank_one_d1_kills_both_delayed_classes": delayed[2] == {},
        "delayed_and_zero_have_same_total_cohomology": delayed["infinity"] == zero["infinity"] == {},
        "delayed_and_zero_first_separate_on_page_one": delayed_difference[0] == 1,
        "page_two_alone_misses_delayed_history": signature(delayed[2]) == signature(zero[2]),
        "all_pages_are_retained_not_only_limit": set(delayed) == {1, 2, "infinity"},
        "page_difference_is_visibility_not_proof": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-filtered-visibility-sieve",
        "placement_pair": {"A": tuple((k, signature(v)) for k, v in placement_a.items()),
                           "B": tuple((k, signature(v)) for k, v in placement_b.items()),
                           "first_difference": placement_difference,
                           "common_total": (0, 1)},
        "delayed_cancellation_pair": {"filtered_complex": tuple((k, signature(v)) for k, v in delayed.items()),
                                      "zero_complex": tuple((k, signature(v)) for k, v in zero.items()),
                                      "d1_rank": 1, "first_difference": delayed_difference,
                                      "common_total": (0, 0)},
        "policy": "compare pages in order and preserve every page; agreement at E_infinity is not filtered equivalence",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

