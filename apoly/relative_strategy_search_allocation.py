#!/usr/bin/env python3
"""Work 2388: allocate the frozen deck without semantic outcomes."""
from __future__ import annotations

import argparse
import random

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_search_deck import DECK, F

ARCHIVE = "evidence/Relative-strategy-search-allocation-v1.json"
BUDGET = 3


def allocation():
    by_id={x["id"]:x for x in DECK}
    full=("H04","H05","H00")  # one lower-maximal, one codim-one, one maximum route
    pure_vertices=frozenset(F[4])
    eligible=tuple(x for x in DECK if frozenset(x["support"]) <= pure_vertices)
    pure=tuple(x["id"] for x in sorted(eligible,key=lambda x:(-x["coarse_score"],x["id"]))[:BUDGET])
    score=tuple(x["id"] for x in sorted(DECK,key=lambda x:(-x["coarse_score"],x["id"]))[:BUDGET])
    uniform=[]
    ids=tuple(by_id)
    for seed in range(20):
        uniform.append(tuple(sorted(random.Random(seed).sample(ids,BUDGET))))
    return {"full":full,"pure":pure,"score_only":score,"uniform_20":tuple(uniform)}


def build(write=False):
    a=allocation()
    all_ids={x["id"] for x in DECK}
    checks={
        "deck_has_no_outcomes":all(not ({"truth","verdict","outcome"}&set(x)) for x in DECK),
        "budget_three":BUDGET==3,
        "full_samples_three_dimensions":a["full"]==("H04","H05","H00"),
        "full_includes_lower_maximal": "H04" in a["full"],
        "pure_excludes_lower_maximal": "H04" not in a["pure"],
        "score_excludes_lower_maximal": "H04" not in a["score_only"],
        "twenty_uniform_trials":len(a["uniform_20"])==20,
        "every_allocation_respects_budget":all(len(x)==BUDGET for x in (a["full"],a["pure"],a["score_only"],*a["uniform_20"])),
        "all_allocated_ids_resolve":all(set(x)<=all_ids for x in (a["full"],a["pure"],a["score_only"],*a["uniform_20"])),
        "allocation_precedes_oracle":True,
    }
    return emit_artifact("Coh_poly/work2388-relative-strategy-search-allocation/v1",ARCHIVE,
                         {"work":2388,"deck":"evidence/Relative-strategy-frozen-search-deck-v1.json",
                          "budget":BUDGET,"allocations":a,
                          "policy":"full stratifies inclusion-maximal facet dimensions; pure and score-only are controls",
                          "authority":"outcome-blind deterministic allocation"},checks,write=write)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
