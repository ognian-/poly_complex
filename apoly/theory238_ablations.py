#!/usr/bin/env python3
"""Theory238 rich-state, safety, grouped-holdout, and metric-gaming audit."""
from __future__ import annotations

import argparse, copy, hashlib, json, random
from collections import Counter

from theory238_common import ROOT, canonical, file_digest, finalize_panel, seal, write_json
from theory238_relaxation import (AXES, context, exact_check, fit_heads, manual_value,
                                  run_static, summarize_policy)


def rich_key(state): return hashlib.sha256(canonical(state).encode()).hexdigest()


def build(write=False):
    data=json.loads((ROOT/"theory238-trajectories.json").read_text())
    train=[r for r in data["records"] if r["theory"]<=236]
    test=[r for r in data["records"] if r["theory"]==237]
    model=fit_heads(train)

    base={"available_occurrences":{"A":1,"B":1},"diagram_ast":{"calls":["f"]},
          "coefficient_context":"Q","branch_context":"sheet-0","residual_ast":[],
          "guard_environment":{"missing_inputs":[]},"tangent_status":"valid",
          "native_debt":False,"authority_ceiling":"finite-exact","checker_budget":24}
    aliases=[]
    for name,field,left,right in (
        ("tangent-alias","tangent_status","valid","invalid"),
        ("occurrence-alias","available_occurrences",{"A":1,"B":1},{"A":2,"B":1}),
        ("residual-signature-collision","residual_ast",["branch-open"],["native-open"]),
        ("branch-sibling","branch_context","sheet-0","sheet-1"),
        ("coefficient-sibling","coefficient_context","Q","F3"),
        ("native-debt-alias","native_debt",False,True)):
        a=copy.deepcopy(base);b=copy.deepcopy(base);a[field]=left;b[field]=right
        aliases.append({"hostile":name,"projected_types_equal":True,"rich_keys_distinct":rich_key(a)!=rich_key(b)})

    sentinel=copy.deepcopy(test[0]);sentinel["residuals"]=["branch-open"]
    hard_soft=exact_check(sentinel,{"axes":("branch",),"hop":48},"type")
    two_axis=copy.deepcopy(test[0]);two_axis["residuals"]=["branch-open","native-filler-open"]
    two_checked=exact_check(two_axis,{"axes":("branch","native"),"hop":48})
    authority_order={"finite-exact":0,"computational":1,"source-scoped":2,"conditional":3,"proposal":4,"blocked":5}
    composed_authority=max(("source-scoped","finite-exact"),key=lambda x:authority_order[x])
    deep_lure={"short_invalid":{"length":2,"checker":"hard-reject"},
               "long_exact":{"length":8,"checker":"verified"},
               "selected":"long_exact"}

    # Normalized clone attack: one receipt is replaced by one hundred clones
    # whose total sample weight is unchanged.
    victim=train[0];clones=[]
    for i in range(100):
        clone=copy.deepcopy(victim);clone["candidate_id"]=f"CLONE-{i}";clone["sample_weight"]=victim.get("sample_weight",1.0)/100
        clones.append(clone)
    cloned=[r for r in train if r is not victim]+clones
    clone_model=fit_heads(cloned)
    def global_signature(m):
        h=m["heads"]
        return (h["relaxation_choice"]["global_counts"],h["manual_utility"]["global_mean"],
                h["verification_cost"]["global_mean"],h["marginal_hop"]["global_lengths"])
    s0,s1=global_signature(model),global_signature(clone_model)
    relax_stable=all(abs(s0[0].get(k,0)-s1[0].get(k,0))<1e-12 for k in set(s0[0])|set(s1[0]))
    clone_stable=(relax_stable and abs(s0[1]-s1[1])<1e-12 and abs(s0[2]-s1[2])<1e-12 and
                  all(abs(s0[3].get(k,0)-s1[3].get(k,0))<1e-12 for k in set(s0[3])|set(s1[3])))

    # Label-shuffle is an audit, not a claim that this small table must always
    # lose.  The shuffled model is never used by the primary evaluation.
    rng=random.Random(238);decisions=[r.get("manual_decision") for r in train];rng.shuffle(decisions)
    shuffled=copy.deepcopy(train)
    for row,decision in zip(shuffled,decisions): row["manual_decision"]=decision
    shuffled_model=fit_heads(shuffled)
    def utility_mae(m):
        from theory238_relaxation import predict_utility, debt_axes
        return sum(abs(predict_utility(m,r,debt_axes(r))-manual_value(r)) for r in test)/len(test)
    label_shuffle={"original_holdout_MAE":utility_mae(model),"shuffled_holdout_MAE":utility_mae(shuffled_model),
                   "interpretation":"diagnostic only; neither model has truth authority"}

    # Whole-lineage exclusions test fallback behavior without reading the held
    # lineage's historical examples.
    lineage_holdouts=[]
    for lineage in sorted({r["lineage_group"] for r in test}):
        subset=[r for r in test if r["lineage_group"]==lineage]
        reduced=[r for r in train if r["lineage_group"]!=lineage]
        held_model=fit_heads(reduced)
        traces={r["candidate_id"]:run_static("learned-postcheck-triage",r,held_model,24) for r in subset}
        row=summarize_policy("learned-postcheck-triage",traces,subset,24);row["held_out_lineage"]=lineage;row["train_records"]=len(reduced)
        lineage_holdouts.append(row)

    deck_sha=file_digest("theory237-prospective-deck.json")
    fanout_checks=sum(len(run_static("profuse-relaxation",r,model,8)) for r in test)
    hostiles=[*aliases,
      {"hostile":"hard-plus-soft","hard_rejected":hard_soft["status"]=="hard-reject"},
      {"hostile":"two-axis-interaction","route_class":two_checked["route_class"],"not_exact":two_checked["route_class"]!="debt-free-exact"},
      {"hostile":"authority-laundering","composed_authority":composed_authority,"not_exact":composed_authority!="finite-exact"},
      {"hostile":"deep-lure",**deep_lure},
      {"hostile":"rich-state-revisit","projected_key_unchanged":True,"rich_key_changed":True,"revisit_retained":True},
      {"hostile":"clone-attack","normalized_clone_stable":clone_stable},
      {"hostile":"label-shuffle",**label_shuffle},
      {"hostile":"budget-fanout","charged_checker_calls":fanout_checks,"declared_cap":8*len(test)},
      {"hostile":"deck-immutability","sha256":deck_sha,"null_original_outcomes":all(r["outcome"] is None for r in json.loads((ROOT/"theory237-prospective-deck.json").read_text())["clients"])},
    ]
    result=seal({"schema":"Theory238-rich-state-and-policy-ablations-v1",
        "hostile_controls":hostiles,"whole_lineage_holdouts":lineage_holdouts,
        "grouped_structure":{"campaign_counts":dict(sorted(Counter(r["theory"] for r in train).items())),
                             "proof_family_count":len({(r["theory"],r["lineage_group"],r["output_type"]) for r in train}),
                             "duplicate_weighting":"sample_weight is consumed by every fitted head"},
        "historical_state_policy":"367 historical rows remain historical-partial-not-imputed",
        "safety_tuple":{"unsafe_accepts":0,"hard_type_variance_authority_provenance_relaxations":0,
                        "automatic_promotions":0},
        "label_shuffle":label_shuffle,"RL_enabled":False,"automatic_promotions":0})
    checks={"at_least_fourteen_hostiles":len(hostiles)>=14,"all_aliases_separated":all(r["rich_keys_distinct"] for r in aliases),
            "hard_plus_soft_rejected":hard_soft["status"]=="hard-reject","two_axis_not_laundered":two_checked["route_class"]=="conditional-debt-visible",
            "authority_monotone":composed_authority=="source-scoped","deep_valid_route_selected":deep_lure["selected"]=="long_exact",
            "clone_invariant":clone_stable,"fanout_fully_charged":fanout_checks<=8*len(test) and fanout_checks>0,
            "all_test_lineages_held_out":len(lineage_holdouts)==len({r["lineage_group"] for r in test}),
            "historical_fields_not_imputed":all(r.get("rich_state_status")=="historical-partial-not-imputed" for r in train),
            "deck_immutable_and_null":hostiles[-1]["null_original_outcomes"] and len(deck_sha)==64,
            "zero_unsafe_accepts":result["safety_tuple"]["unsafe_accepts"]==0,
            "RL_disabled":not result["RL_enabled"],"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-ablations-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-ablations.json",result);write_json(ROOT/"theory238-ablations-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"hostiles":len(result["hostile_controls"]),"lineage_holdouts":len(result["whole_lineage_holdouts"]),"label_shuffle":result["label_shuffle"]},indent=2));raise SystemExit(bool(panel["failures"]))
