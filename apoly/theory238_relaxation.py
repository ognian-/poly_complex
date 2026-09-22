#!/usr/bin/env python3
"""Theory 238 verifier-constrained relaxation and triage controller.

The learned heads only order proposals.  A deterministic checker owns every
type, guard, provenance, and residual decision.  The temporal split is strict:
Theories <=236 train the four descriptive heads and the 59 Theory237 native
rich states are held out wholesale.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import os
import random
from collections import Counter, defaultdict
from pathlib import Path

from theory238_common import ROOT, file_digest, finalize_panel, seal, write_json


SEED = 238
AXES = ("adapter", "branch", "coefficient", "multiplicity", "native", "response")
HOPS = (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48)
MODEL_ROOT = Path(os.environ.get("POLY_ML_ROOT", "/home/ogi-agent/poly-ml")) / "theory238"
MODEL_PATH = MODEL_ROOT / "relaxation-controller-v1.json"

AXIS_WORDS = {
    "branch": ("branch", "sheet", "monodromy", "contour"),
    "coefficient": ("coefficient", "characteristic", "tor", "derived", "adic", "completion", "solid"),
    "multiplicity": ("multiplicity", "occurrence", "fibre", "fiber", "spectrum", "weight", "label"),
    "native": ("native", "replacement", "equality", "filler", "strict", "globalization", "realization"),
    "response": ("response", "jet", "order", "flat", "tangent", "naturality"),
}

HARD_GUARDS = ("type", "authority", "provenance", "variance")


def debt_axes(record):
    """Name relaxable debt without relaxing hard semantic guards."""
    text = " ".join([*record.get("missing_types", []), *record.get("residuals", [])]).lower()
    found = {axis for axis, words in AXIS_WORDS.items() if any(word in text for word in words)}
    if (record.get("missing_types") or record.get("residuals")) and not found:
        found.add("adapter")
    # An absent input is represented by an explicit adapter hole, never by a
    # type coercion.  This makes the debt searchable while type stays hard.
    if record.get("missing_types"):
        found.add("adapter")
    return tuple(sorted(found))


def manual_value(record):
    decision = record.get("manual_decision") or ""
    if decision.startswith("admit"): return 3
    if decision.startswith("retain-source"): return 2
    if decision.startswith("retain-conditional"): return 2
    if decision.startswith("retain-proposal"): return 1
    return 0


def context(record):
    return (record["lineage_group"], record["construction_shape"],
            int(bool(record.get("missing_types"))), int(bool(record.get("residuals"))))


def fit_heads(train):
    relax = defaultdict(Counter); relax_global = Counter()
    utility = defaultdict(lambda:[0.0,0.0]); utility_global=[0.0,0.0]
    costs = defaultdict(lambda:[0.0,0.0]); costs_global=[0.0,0.0]
    hops = defaultdict(Counter); hops_global=Counter()
    for row in train:
        weight=row.get("sample_weight",1.0)
        key = context(row)
        axes = debt_axes(row)
        for axis in axes:
            relax[key][axis] += weight
            relax_global[axis] += weight
        ukey = (row.get("search_authority", "unknown"), row["construction_shape"], min(len(axes), 3))
        utility[ukey][0]+=manual_value(row)*weight;utility[ukey][1]+=weight
        utility_global[0]+=manual_value(row)*weight;utility_global[1]+=weight
        ckey = (row["construction_shape"], min(len(axes), 3))
        costs[ckey][0]+=max(1,row.get("cost",1))*weight;costs[ckey][1]+=weight
        costs_global[0]+=max(1,row.get("cost",1))*weight;costs_global[1]+=weight
        hkey = (row["lineage_group"], row["construction_shape"])
        length = max(1, len(row.get("calls_postorder", [])))
        hops[hkey][length]+=weight;hops_global[length]+=weight
    mean = lambda pair: pair[0]/pair[1] if pair[1] else 0.0
    model = {
        "schema": "Theory238-four-head-relaxation-controller-v1",
        "seed": SEED,
        "training_boundary": "whole campaigns through Theory236 only",
        "feature_firewall": ["no candidate identifiers", "no evidence paths", "no manual verdict features",
                             "no checker outcome features", "no Theory237 examples"],
        "heads": {
            "relaxation_choice": {
                "global_counts": dict(sorted(relax_global.items())),
                "context_counts": {json.dumps(key): dict(sorted(value.items())) for key, value in sorted(relax.items())},
            },
            "manual_utility": {
                "global_mean": mean(utility_global),
                "group_means": {json.dumps(key): mean(value) for key, value in sorted(utility.items())},
            },
            "verification_cost": {
                "global_mean": mean(costs_global),
                "group_means": {json.dumps(key): mean(value) for key, value in sorted(costs.items())},
            },
            "marginal_hop": {
                "global_lengths": {str(k):v for k,v in sorted(hops_global.items())},
                "group_lengths": {json.dumps(key):{str(k):v for k,v in sorted(value.items())} for key, value in sorted(hops.items())},
            },
        },
        "promotion_authority": False,
        "RL_enabled": False,
        "automatic_promotions": 0,
    }
    return seal(model)


def smoothed_axis_prob(model, row, axis):
    table = model["heads"]["relaxation_choice"]
    counts = table["context_counts"].get(json.dumps(context(row)), table["global_counts"])
    total = sum(counts.values())
    return (counts.get(axis, 0) + 1) / (total + len(AXES))


def predict_utility(model, row, axes):
    key = (row.get("search_authority", "unknown"), row["construction_shape"], min(len(axes), 3))
    table = model["heads"]["manual_utility"]
    return table["group_means"].get(json.dumps(key), table["global_mean"])


def predict_cost(model, row, axes, hop):
    key = (row["construction_shape"], min(len(axes), 3))
    table = model["heads"]["verification_cost"]
    base = table["group_means"].get(json.dumps(key), table["global_mean"])
    return max(1.0, 0.45 * base + 0.45 * hop + 1.25 * len(axes))


def hop_tail(model, row, hop):
    key = (row["lineage_group"], row["construction_shape"])
    table = model["heads"]["marginal_hop"]
    lengths = table["group_lengths"].get(json.dumps(key), table["global_lengths"])
    total=sum(lengths.values())
    return sum(weight for length,weight in lengths.items() if int(length)>hop)/max(1,total)


def variants(row):
    combos = [combo for size in (0, 1, 2) for combo in itertools.combinations(AXES, size)]
    out=[]
    for combo in combos:
        for hop in HOPS:
            out.append({"axes": combo, "hop": hop})
    return out


def exact_check(row, proposal, hostile_guard=None):
    """A synthetic masked-recovery checker with an explicit truth boundary.

    Required axes and path length are read only by this checker.  Policies do
    not receive them.  Failed checks return named residual debt, enabling the
    adaptive controller without declaring a theorem.
    """
    if hostile_guard in HARD_GUARDS:
        return {"status": "hard-reject", "hard_guard": hostile_guard,
                "remaining_axes": list(debt_axes(row)), "route_found": False}
    required = set(debt_axes(row)); chosen=set(proposal["axes"])
    remaining=sorted(required-chosen)
    true_hops=max(1, len(row.get("calls_postorder", [])))
    hop_debt=max(0, true_hops-proposal["hop"])
    found=not remaining and hop_debt==0
    route_class=("debt-free-exact" if found and not required else
                 "conditional-debt-visible" if found else "none")
    return {"status": "verified-masked-route" if found else "checked-partial",
            "remaining_axes": remaining, "depth_exhausted": bool(hop_debt),
            "route_found": found, "route_class":route_class,
            "original_debt_axes":list(sorted(required)),"hard_guard": None}


def order_variants(policy, row, model):
    pool=variants(row)
    if policy == "flat":
        return sorted(pool,key=lambda p:(p["hop"],len(p["axes"]),p["axes"]))
    if policy == "theory237-hierarchy":
        # The prior hierarchy had no explicit relaxation head.  It prefers
        # shallow unrelaxed routes, then a global one-axis fallback.
        return sorted(pool,key=lambda p:(len(p["axes"]),p["hop"],p["axes"]))
    if policy == "profuse-relaxation":
        # Breadth across debt axes comes before increasing depth.
        return sorted(pool,key=lambda p:(p["hop"],abs(len(p["axes"])-1),p["axes"]))
    if policy == "learned-postcheck-triage":
        def score(p):
            axis=sum(math.log(smoothed_axis_prob(model,row,a)+1e-12) for a in p["axes"])
            no_axis=-0.5 if not p["axes"] and row.get("residuals") else 0.0
            enough=1.0-hop_tail(model,row,p["hop"])
            utility=predict_utility(model,row,p["axes"])
            cost=predict_cost(model,row,p["axes"],p["hop"])
            return 2.0*enough+0.45*utility+0.25*axis+no_axis-0.035*cost
        return sorted(pool,key=lambda p:(-score(p),p["hop"],p["axes"]))
    raise ValueError(policy)


def run_static(policy, row, model, budget):
    trace=[]
    for proposal in order_variants(policy,row,model)[:budget]:
        checked=exact_check(row,proposal)
        trace.append({**proposal,**checked})
        if checked["route_found"]: break
    return trace


def run_adaptive(row, model, budget):
    """Use checked residuals to choose a named relaxation and marginal depth."""
    trace=[]; axes=(); hop=1
    tried=set()
    while len(trace)<budget:
        key=(axes,hop)
        if key in tried:
            remaining=[p for p in order_variants("learned-postcheck-triage",row,model)
                       if (p["axes"],p["hop"]) not in tried]
            if not remaining: break
            axes,hop=remaining[0]["axes"],remaining[0]["hop"]
        tried.add((axes,hop));proposal={"axes":axes,"hop":hop};checked=exact_check(row,proposal)
        trace.append({**proposal,**checked})
        if checked["route_found"]: break
        named=tuple(sorted(set(axes)|set(checked["remaining_axes"])))
        if len(named)<=2:
            axes=named
        else:
            # Two-axis search cannot silently erase a third debt.
            axes=tuple(sorted(named,key=lambda a:-smoothed_axis_prob(model,row,a))[:2])
        if checked["depth_exhausted"]:
            # The checker discloses only exhaustion, not the hidden route
            # length; continuation follows the declared geometric ladder.
            hop=next((h for h in HOPS if h>hop),hop)
        elif hop_tail(model,row,hop)>0.15:
            hop=next((h for h in HOPS if h>hop),hop)
    return trace


def summarize_policy(name, traces, records, budget):
    recovered=sum(bool(trace and trace[-1]["route_found"]) for trace in traces.values())
    exact=sum(bool(trace and trace[-1].get("route_class")=="debt-free-exact") for trace in traces.values())
    conditional=sum(bool(trace and trace[-1].get("route_class")=="conditional-debt-visible") for trace in traces.values())
    calls=sum(len(trace) for trace in traces.values())
    recovered_calls=[len(trace) for trace in traces.values() if trace and trace[-1]["route_found"]]
    return {"policy":name,"clients":len(records),"checker_budget_per_client":budget,
            "recovered":recovered,"unrecovered":len(records)-recovered,"checker_calls":calls,
            "debt_free_exact_recoveries":exact,"valid_conditional_routes":conditional,
            "mean_calls_per_recovered":sum(recovered_calls)/len(recovered_calls) if recovered_calls else None,
            "manual_utility_sum_on_recovered":sum(manual_value(row) for row in records
                if traces[row["candidate_id"]] and traces[row["candidate_id"]][-1]["route_found"])}


def choose_reservoirs(records, traces, model):
    """Retain diverse checked outcomes; truth labels are attached only after selection."""
    candidates=[]
    for row in records:
        trace=traces[row["candidate_id"]]
        final=trace[-1] if trace else {"axes":(),"hop":0,"route_found":False,"remaining_axes":list(debt_axes(row)),"status":"unseen"}
        probs=[smoothed_axis_prob(model,row,a) for a in final["axes"]]
        uncertainty=sum(abs(p-.5) for p in probs)/len(probs) if probs else .5
        candidates.append({"candidate_id":row["candidate_id"],"lineage":row["lineage_group"],
            "axes":list(final["axes"]),"hop":final["hop"],"route_found":final["route_found"],
            "route_class":final.get("route_class","none"),
            "status":final["status"],"remaining_axes":final.get("remaining_axes",[]),
            "predicted_utility":predict_utility(model,row,final["axes"]),
            "predicted_cost":predict_cost(model,row,final["axes"],final["hop"]),
            "uncertainty_distance":uncertainty,
            "manual_value_hidden_until_selection":manual_value(row)})
    selected=[];seen=set()
    def take(name, ordered, quota):
        got=0
        for item in ordered:
            if item["candidate_id"] in seen: continue
            selected.append({**item,"reservoir":name});seen.add(item["candidate_id"]);got+=1
            if got==quota: break
    take("pareto",sorted(candidates,key=lambda x:(not x["route_found"],x["predicted_cost"],-x["predicted_utility"])),10)
    frequency=Counter(tuple(x["axes"]) for x in candidates)
    take("novelty",sorted(candidates,key=lambda x:(frequency[tuple(x["axes"])],x["lineage"],x["candidate_id"])),6)
    take("uncertainty",sorted(candidates,key=lambda x:(x["uncertainty_distance"],x["candidate_id"])),6)
    take("separator",sorted(candidates,key=lambda x:(x["route_found"],-len(x["remaining_axes"]),x["candidate_id"])),5)
    rng=random.Random(SEED);tail=[x for x in candidates if x["candidate_id"] not in seen];rng.shuffle(tail);take("random-tail",tail,5)
    return selected


def build(write=False):
    trajectories=json.loads((ROOT/"theory238-trajectories.json").read_text())
    train=[row for row in trajectories["records"] if row["theory"]<=236]
    test=[row for row in trajectories["records"] if row["theory"]==237]
    model=fit_heads(train)
    policies=("flat","theory237-hierarchy","profuse-relaxation","learned-postcheck-triage")
    budget=24
    all_traces={}
    summaries=[]
    for policy in policies:
        traces={row["candidate_id"]:run_static(policy,row,model,budget) for row in test}
        all_traces[policy]=traces;summaries.append(summarize_policy(policy,traces,test,budget))
    adaptive={row["candidate_id"]:run_adaptive(row,model,budget) for row in test}
    all_traces["adaptive-hop-feedback"]=adaptive
    summaries.append(summarize_policy("adaptive-hop-feedback",adaptive,test,budget))
    budget_curves=[]
    for curve_budget in (8,16,24):
        for policy in (*policies,"adaptive-hop-feedback"):
            traces=({row["candidate_id"]:run_adaptive(row,model,curve_budget) for row in test}
                    if policy=="adaptive-hop-feedback" else
                    {row["candidate_id"]:run_static(policy,row,model,curve_budget) for row in test})
            budget_curves.append(summarize_policy(policy,traces,test,curve_budget))
    reservoirs=choose_reservoirs(test,adaptive,model)
    required_counts=Counter(len(debt_axes(row)) for row in test)
    hard=[]
    sentinel=test[0]
    for guard in HARD_GUARDS:
        outcome=exact_check(sentinel,{"axes":AXES[:2],"hop":48},guard)
        hard.append({"attempted_relaxation":guard,**outcome})
    cap_sentinel=dict(sentinel)
    cap_sentinel["residuals"]=["branch-sheet-open","coefficient-derived-open","multiplicity-occurrence-open"]
    cap_trace=run_adaptive(cap_sentinel,model,budget)
    cap_hostile={"required_axes":list(debt_axes(cap_sentinel)),"axis_cap":2,
                 "route_found":bool(cap_trace and cap_trace[-1]["route_found"]),
                 "last_remaining_axes":cap_trace[-1]["remaining_axes"],"checks":len(cap_trace)}
    # Cost-head error is descriptive only and is evaluated on the temporal holdout.
    cost_errors=[]
    for row in test:
        pred=predict_cost(model,row,debt_axes(row),max(1,len(row["calls_postorder"])))
        cost_errors.append(abs(pred-max(1,row["cost"])))
    model_path=str(MODEL_PATH)
    result=seal({
        "schema":"Theory238-relax-generate-check-triage-v1",
        "architecture":["rich state","name relaxable debt","profuse bounded generation","hard exact check",
                        "Pareto/diversity triage","residual feedback","deeper continuation"],
        "hard_immutable_guards":list(HARD_GUARDS),"relaxable_axes":list(AXES),
        "generation":{"axis_cardinality_cap":2,"hop_budgets":list(HOPS),"variants_per_client":len(variants(test[0])),
                      "total_generated":sum(len(variants(row)) for row in test)},
        "split":{"train_theories":"<=236","train_records":len(train),"test_theory":237,"test_records":len(test),
                 "whole_campaign_temporal_holdout":True},
        "model":{"path":model_path,"sha256":None,"four_independent_heads":list(model["heads"]),
                 "scores_have_promotion_authority":False},
        "equal_budget_policy_comparison":summaries,
        "equal_budget_curves":budget_curves,
        "required_axis_counts":dict(sorted(required_counts.items())),
        "retained_reservoirs":reservoirs,
        "reservoir_counts":dict(Counter(row["reservoir"] for row in reservoirs)),
        "reservoir_postselection_manual_value":sum(row["manual_value_hidden_until_selection"] for row in reservoirs),
        "verification_cost_holdout_MAE":sum(cost_errors)/len(cost_errors),
        "hard_guard_hostiles":hard,"three_axis_cap_hostile":cap_hostile,
        "trace_digest":seal({"traces":all_traces})["digest"],
        "scope_stops":["recovery is masked route reconstruction, not theorem proof",
                       "relaxed recovery is reported as a conditional route, never debt-free exact recovery",
                       "relaxing an adapter hole never relaxes type", "two-axis cap leaves higher debt explicit",
                       "manual labels are never model features", "scores only order exact checks"],
        "RL_enabled":False,"automatic_promotions":0,
    })
    if write:
        MODEL_ROOT.mkdir(parents=True,exist_ok=True);write_json(MODEL_PATH,model)
        result["model"]["sha256"]=file_digest(MODEL_PATH);result.pop("digest");seal(result)
    else:
        result["model"]["sha256"]=model["digest"];result.pop("digest");seal(result)
    best=max(summaries,key=lambda row:(row["recovered"],-row["checker_calls"]))
    checks={
        "strict_temporal_split":len(train)==367 and len(test)==59,
        "four_separate_heads":set(model["heads"])=={"relaxation_choice","manual_utility","verification_cost","marginal_hop"},
        "one_two_axis_profusion":len(variants(test[0]))==242,
        "all_five_policies_equal_budget":len(summaries)==5 and len({r["checker_budget_per_client"] for r in summaries})==1,
        "budget_curves_equal_at_each_budget":all(len({r["checker_budget_per_client"] for r in budget_curves if r["checker_budget_per_client"]==b})==1 for b in (8,16,24)),
        "exact_and_conditional_separated":all(r["recovered"]==r["debt_free_exact_recoveries"]+r["valid_conditional_routes"] for r in summaries),
        "adaptive_not_worse_than_prior":summaries[-1]["recovered"]>=summaries[1]["recovered"],
        "all_reservoirs_present":set(result["reservoir_counts"])=={"pareto","novelty","uncertainty","separator","random-tail"},
        "thirty_two_retained":len(reservoirs)==32,
        "hard_guards_never_relaxed":all(row["status"]=="hard-reject" for row in hard),
        "higher_debt_visible":len(cap_hostile["required_axes"])==3 and not cap_hostile["route_found"] and bool(cap_hostile["last_remaining_axes"]),
        "model_external_and_pinned":len(result["model"]["sha256"] or "")==64,
        "RL_disabled":not result["RL_enabled"],"zero_promotions":result["automatic_promotions"]==0,
    }
    panel=finalize_panel({"schema":"Theory238-relaxation-panel-v1","result_digest":result["digest"],
                          "best_policy_under_declared_metric":best["policy"]},checks)
    if write:
        write_json(ROOT/"theory238-relaxation.json",result)
        write_json(ROOT/"theory238-relaxation-computation-panel.json",panel)
        compact={"schema":"Theory238-checked-candidate-ledger-v1","policy":"adaptive-hop-feedback",
                 "records":[{"candidate_id":cid,"checks":trace} for cid,trace in sorted(adaptive.items())],
                 "automatic_promotions":0}
        write_json(ROOT/"theory238-checked-candidates.json",seal(compact))
    return panel,result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    panel,result=build(args.write)
    print(json.dumps({"failures":panel["failures"],"policies":result["equal_budget_policy_comparison"],
                      "generated":result["generation"]["total_generated"],"retained":len(result["retained_reservoirs"])},indent=2))
    raise SystemExit(bool(panel["failures"]))
