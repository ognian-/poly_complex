#!/usr/bin/env python3
"""Condition the fresh blind benchmark packet on Theory238 evidence."""
from __future__ import annotations

import argparse, json
from collections import Counter

from theory238_common import ROOT, finalize_panel, seal, write_json


ADVANCES={
 "HODGE-CYCLE-CLASS-PASSAGE":("strict-restricted-family-advance","an executable rational inverse exists for the explicit rank-343 cycle lattice on each very-general split-octic fibre"),
 "HODGE-GLOBAL-CYCLE-SPAN":("strict-restricted-family-advance","rank 343 equals the source-computed primitive Hodge rank; with h^2 the explicit cycles span the 344-dimensional middle Hodge group"),
 "LIE-APARTMENT-GLOBALIZATION":("interface-sharpening","the finite C2(F3) residue is exact and the affine-building source names overlap/opposition/action inputs, but no lift connects them"),
 "COND-FINITE-FREE-COMPARISON":("strict-receiver-local-advance","K_syn(3)=cofib(3:O->O) is a native perfect object in a named solid-syntomic receiver"),
 "COND-SOLID-BASE-CHANGE":("strict-receiver-local-advance","exact pullback to F3 gives O direct-sum O[1], retaining the degree-one class in a native square"),
 "COND-TENSOR-LIMIT-EXCHANGE":("strict-receiver-local-advance","dualizability plus the Theory231 adjunction yields all-tower exchange inside the named complete receiver"),
}


def build(write=False):
    blind=json.loads((ROOT/"theory238-blind.json").read_text())
    rows=[]
    for row in blind["obligations"]:
        status,gain=ADVANCES.get(row["obligation"],("unchanged-open","no receiver-local construction changed the normalized residual"))
        rows.append({**row,"conditioned_status":status,"Theory238_gain":gain,
                     "hard_discharge":False,"normalized_residual_after":"missing-native-output" if status=="unchanged-open" else "missing-global-or-benchmark-wide-output"})
    result=seal({"schema":"Theory238-conditioned-benchmark-halo-v1","blind_parent":blind["digest"],
        "obligations":rows,"status_counts":dict(Counter(r["conditioned_status"] for r in rows)),
        "deep_trigger_outcomes":[
          {"trigger":"HODGE-RESTRICTED-CYCLE-CLASS","outcome":"successful restricted full-span composition","remaining":"outside very-general split locus, labelled descent, filtered period"},
          {"trigger":"COND-KPI-SOLID-DUALIZABLE-SQUARE","outcome":"successful named receiver-local square and tower exchange","remaining":"benchmark-wide comparison/coefficient class and perfectoid descent"}],
        "hard_discharges":0,"automatic_promotions":0,
        "verdict":"two blind triggers produced strict local residual reductions; none widens to the standing global benchmark"})
    checks={"fifteen_obligations":len(rows)==15,"all_blind_rows_retained":all(r["obligation"] in {b["obligation"] for b in blind["obligations"]} for r in rows),
            "six_nontrivial_advances":sum(r["conditioned_status"]!="unchanged-open" for r in rows)==6,
            "two_trigger_outcomes":len(result["deep_trigger_outcomes"])==2,
            "restricted_Hodge_not_global":all(not r["hard_discharge"] for r in rows if r["obligation"].startswith("HODGE")),
            "perfectoid_unchanged":next(r for r in rows if r["obligation"]=="COND-PERFECTOID-REALIZATION")["conditioned_status"]=="unchanged-open",
            "Kahler_all_open":all(r["conditioned_status"]=="unchanged-open" for r in rows if r["obligation"].startswith("KAHLER")),
            "zero_hard_discharges":result["hard_discharges"]==0,"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-halo-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-halo.json",result);write_json(ROOT/"theory238-halo-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"statuses":result["status_counts"],"hard_discharges":result["hard_discharges"]},indent=2));raise SystemExit(bool(panel["failures"]))
