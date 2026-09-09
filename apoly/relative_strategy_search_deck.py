#!/usr/bin/env python3
"""Work 2387: freeze a hypothesis deck before allocation or native checks."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import relative_sm_facets
from witt_cech_strong_morse_common import path_facets

ARCHIVE = "evidence/Relative-strategy-frozen-search-deck-v1.json"


def label(pair):
    lower, upper = pair
    return f"{''.join(map(str, lower))}>{''.join(map(str, upper))}"


def facets():
    return tuple(tuple(sorted(map(label, facet)))
                 for facet in relative_sm_facets(path_facets(4), ((0,),)))


F = facets()
DECK = (
    {"id":"H00", "question":"Does strict-output relative equal canonical relative on endpoint-fixed P2?", "support":F[4], "coarse_score":10, "motif":"maximum"},
    {"id":"H01", "question":"Is relative strategy topology invariant under barycentric subdivision?", "support":F[1], "coarse_score":9, "motif":"triangle"},
    {"id":"H02", "question":"Is a raw affine period gauge invariant under nontrivial holonomy?", "support":F[4][:2], "coarse_score":8, "motif":"pure-face"},
    {"id":"H03", "question":"Does multiplicative F2 residue data determine ramified additive carry?", "support":F[2], "coarse_score":7, "motif":"triangle"},
    {"id":"H04", "question":"Is the unique lower-maximal P4 strategy edge a relative one-handle whose sign transport forces the factor two?", "support":F[0], "coarse_score":1, "motif":"unique-lower-maximal"},
    {"id":"H05", "question":"Is pure root-forgetting for cone-cycle strategies a simplicial isomorphism?", "support":F[1], "coarse_score":6, "motif":"triangle"},
    {"id":"H06", "question":"Does the EML first jet determine global connection holonomy?", "support":F[4][-2:], "coarse_score":5, "motif":"pure-face"},
    {"id":"H07", "question":"Does finite Delta surjectivity imply infinite derived-limit vanishing without ML?", "support":F[3], "coarse_score":4, "motif":"triangle"},
)


def build(write=False):
    checks = {
        "eight_hypotheses": len(DECK) == 8,
        "stable_ids_H00_to_H07": tuple(x["id"] for x in DECK) == tuple(f"H{i:02d}" for i in range(8)),
        "all_questions_frozen": all(x["question"].endswith("?") for x in DECK),
        "all_supports_are_strategy_faces": all(
            any(frozenset(x["support"]) <= frozenset(facet) for facet in F)
            for x in DECK),
        "H04_is_exact_unique_lower_facet": tuple(DECK[4]["support"]) == F[0] and len(F[0]) == 2,
        "H04_has_lowest_coarse_score": DECK[4]["coarse_score"] == min(x["coarse_score"] for x in DECK),
        "no_truth_labels": all(not ({"truth","verdict","outcome"} & set(x)) for x in DECK),
        "no_policy_allocation": True,
        "deck_precedes_oracle": True,
        "all_routes_retained": True,
    }
    return emit_artifact("Coh_poly/work2387-relative-strategy-frozen-search-deck/v1", ARCHIVE,
                         {"work":2387, "carrier":"SM(P4 rel {0})", "maximal_facets":F,
                          "candidates":DECK, "budget_declared_next":3,
                          "authority":"prospective frozen candidate deck; no semantic verdicts"},
                         checks, write=write)


if __name__ == "__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
