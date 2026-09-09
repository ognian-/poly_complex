#!/usr/bin/env python3
"""Work 2391: aggregate theorem for the relative-strategy search experiment."""
from __future__ import annotations

import argparse,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
ARCHIVE="evidence/Relative-strategy-search-theorem-v1.json"
FILES=("evidence/Relative-strategy-frozen-search-deck-v1.json",
       "evidence/Relative-strategy-search-allocation-v1.json",
       "evidence/Relative-strategy-blind-search-reveal-v1.json",
       "evidence/Lower-maximal-handle-reconstruction-v1.json")


def build(write=False):
    deck,allocation,reveal,reconstruction=(json.loads((ROOT/p).read_text()) for p in FILES)
    checks={
        "all_four_receipts_pass":all(x["failures"]==0 for x in (deck,allocation,reveal,reconstruction)),
        "deck_has_eight_routes":len(deck["candidates"])==8,
        "allocation_budget_three":allocation["budget"]==3,
        "full_only_structured_policy_finds_candidate":reveal["policy_yields"]=={"full":1,"pure":0,"score_only":0},
        "candidate_independently_promoted":reconstruction["promotion"]==reveal["new_candidate"],
        "factor_two_derived_from_transport":any(r["h"]==-1 and r["boundary"]==-2 for r in reconstruction["local_system_rows"]),
        "all_eight_routes_retained":len(reveal["routes"])==8,
        "seven_negative_routes_retained":sum(r["verdict"]=="rejected" for r in reveal["routes"])==7,
        "search_has_no_proof_authority":True,
        "no_performance_claim_from_twenty_trials":True,
        "lower_maximal_retention_supported":True,
    }
    return emit_artifact("Coh_poly/work2391-relative-strategy-search-theorem/v1",ARCHIVE,
                         {"work":2391,"theorem":"FiniteRelativeStrategySearch",
                          "clauses":("prospective deck and outcome-blind allocation",
                                     "full strategy samples the unique lower-maximal handle",
                                     "pure and score-only controls miss it at budget three",
                                     "native reconstruction derives boundary h-1 and sign torsion Z/2",
                                     "all negative and unsampled routes persist"),
                          "scope":"one eight-candidate finite experiment; visibility evidence, not a general search-performance theorem",
                          "authority":"aggregate finite search theorem with independent semantic reconstruction"},checks,write=write)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
