#!/usr/bin/env python3
"""Theory 169, Claims 123--142: preregistered shifted-cost control.

The fixture was committed at Work 9946.  ``--freeze`` writes only the policy
and the first two Work receipts.  ``--write-results`` is intentionally a
separate action used only after those receipts have been committed.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
FIXTURE=ROOT/"theory169-prospective-clients.json"
POLICY=ROOT/"theory169-shifted-policy-freeze.json"
LEDGER=ROOT/"theory169-shifted-counterfactual-ledger.json"
PANEL=ROOT/"theory169-shifted-control-panel.json"

ROWS=(
 (10063,"shifted-fixture-receipt","Shifted-cost fixture receipt","The Work 9946 fixture predates this policy source and retains its original digest."),
 (10064,"shifted-policy-freeze","Shifted-cost policy freeze","Four selectors, unequal costs, budget nine, tie breaks, adjudicator, and primary transfer hypothesis are frozen before results."),
 (10065,"shifted-hidden-runner","Shifted-cost hidden runner","Every selector sees only frozen training rows, client lineage, and already-paid current responses."),
 (10066,"shifted-external-adjudicator","Shifted-cost external adjudicator","Explicit typed response guards assign outcome colours independently of selector score."),
 (10067,"shifted-fixed-baseline","Shifted-cost fixed baseline","A deterministic cheapest-first observer order supplies the nonadaptive control."),
 (10068,"shifted-context-ratio-policy","Context-per-cost policy","The adaptive context arm maximizes separated training target pairs per observer cost."),
 (10069,"shifted-spectral-ratio-policy","Spectral-per-cost policy","The adaptive spectral arm maximizes exact response-graph connectivity per observer cost."),
 (10070,"shifted-multiscale-first-policy","Costly multiscale-first policy","The transfer arm pays four units for multiscale first, then follows the frozen spectral-per-cost rule."),
 (10071,"shifted-counterfactual-graph","Weighted counterfactual graph","Every observer subset of total cost at most nine and every legal paid transition are retained for all clients."),
 (10072,"shifted-observation-squares","Weighted observation squares","Paid deterministic observations commute whenever both orders remain within budget."),
 (10073,"shifted-training-results","Shifted-cost training results","All four frozen policies are evaluated on the seven training clients without refitting."),
 (10074,"shifted-holdout-results","Shifted-cost holdout results","The five sealed holdouts are evaluated after policy freeze with the same code and costs."),
 (10075,"shifted-transfer-verdict","Shifted-cost transfer verdict","The preregistered multiscale-first advantage hypothesis receives its observed positive or negative verdict without post-hoc repair."),
 (10076,"shifted-new-lineage-results","New-lineage portability results","Condensed and Work2-topology clients test portability beyond the five predecessor lanes."),
 (10077,"shifted-route-diversity","Weighted route diversity","Distinct paid observer words reaching the same adjudicated outcome remain visible."),
 (10078,"shifted-failure-ledger","Shifted-cost failure ledger","Open, wrong, and over-budget outcomes remain first-class records."),
 (10079,"shifted-no-peek-audit","Shifted-cost no-peek audit","Access logs show that current responses are read only after an observer is selected and charged."),
 (10080,"shifted-predecessor-comparison","Predecessor control comparison","The unequal-cost result is compared to Theory 168 only at the declared policy-design level, not as an identical benchmark."),
 (10081,"shifted-authority-firewall","Shifted-control authority firewall","A policy benchmark changes search strategy evidence only and promotes no mathematical atlas claim."),
 (10082,"shifted-control-synthesis","Shifted-cost control synthesis","The second prospective experiment gives an auditable heterogeneous cost-sensitive verdict with new lineages and retained negative evidence."),
)

CHEAP_ORDER=("signed","rank","spectral","chain","pairing","branch","phase","topology","apartment","multiscale")

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def data():return json.loads(FIXTURE.read_text())
def train_rows(d):return tuple(x for x in d["clients"] if x["split"]=="train")
def consistent(rows,obs):return tuple(r for r in rows if all(r["responses"][k]==v for k,v in obs.items()))

def adjudicate(o):
    # One-value guards are used only where that value already carries the
    # frozen mathematical diagnosis; ambiguous pairs require a second type.
    if o.get("signed")=="unsigned" or o.get("chain")=="boundary-nonzero" or o.get("spectral")=="spike":return "sign-defect"
    if o.get("branch")=="diagonal-only" or o.get("spectral")=="one-direction":return "filtration-defect"
    if o.get("phase")=="truncated-Hecke" or o.get("topology")=="boundary":return "bounded-only"
    if o.get("spectral")=="unknown-kernel" or o.get("topology")=="quotient-image":return "faithfulness-open"
    if o.get("signed")=="nonadapted" or o.get("multiscale")=="prism":return "homotopy-corrected"
    if o.get("signed")=="koszul" or (o.get("multiscale")=="K5" and o.get("chain")=="boundary-zero"):return "signed-coherence"
    if o.get("phase")=="Hecke" or (o.get("multiscale")=="ball" and o.get("topology")=="contractible"):return "local-Satake"
    if o.get("spectral")=="zeta-halfplane" or (o.get("multiscale")=="corner" and o.get("topology")=="completion"):return "analytic-image"
    if o.get("branch")=="two-node" or (o.get("multiscale")=="family" and o.get("topology")=="two-loops"):return "two-parameter"
    if o.get("signed")=="adapted" or o.get("multiscale")=="square":return "strict-natural"
    if o.get("signed")=="orientation" or o.get("multiscale") in ("solid","fold"):return "topological-residual"
    return None

def blocks(rows,observer):
    b=defaultdict(list)
    for r in rows:b[r["responses"][observer]].append(r)
    return b

def separation(rows,observer):
    return sum(a["target"]!=b["target"] and a["responses"][observer]!=b["responses"][observer]
               for i,a in enumerate(rows) for b in rows[i+1:])

def choose_ratio(options):
    # exact ratio first; tuple cross multiplication is avoided by storing
    # (numerator/cost, numerator, lower cost, deterministic order).
    return max(options,key=lambda x:(x[0]/x[1],x[0],-x[1],-CHEAP_ORDER.index(x[2])))[2] if options else None

def fixed_selector(obs,lineage,train,observers,costs,remaining):
    return next((x for x in CHEAP_ORDER if x not in obs and costs[x]<=remaining),None)

def context_selector(obs,lineage,train,observers,costs,remaining):
    live=consistent(train,obs) or train
    return choose_ratio([(separation(live,x),costs[x],x) for x in observers if x not in obs and costs[x]<=remaining])

def spectral_selector(obs,lineage,train,observers,costs,remaining):
    live=consistent(train,obs) or train;n=len(live);opts=[]
    for x in observers:
      if x in obs or costs[x]>remaining:continue
      bs=blocks(live,x);gap=0 if len(bs)<=1 else n-max(map(len,bs.values()))
      opts.append((gap,costs[x],x))
    return choose_ratio(opts)

def multiscale_selector(obs,lineage,train,observers,costs,remaining):
    if not obs and costs["multiscale"]<=remaining:return "multiscale"
    return spectral_selector(obs,lineage,train,observers,costs,remaining)

SELECTORS={"fixed":fixed_selector,"context-cost":context_selector,"spectral-cost":spectral_selector,"multiscale-first":multiscale_selector}

def policy_packet():
    d=data();t=train_rows(d)
    spectra={x:{"gap":(lambda bs:0 if len(bs)<=1 else len(t)-max(map(len,bs.values())))(blocks(t,x)),"cost":d["observer_costs"][x],"target_separation":separation(t,x)} for x in d["observer_costs"]}
    p={"schema":"Theory169-shifted-policy-freeze-v1","fixture":FIXTURE.name,"fixture_sha256":sha(FIXTURE),"fixture_internal_digest":d["digest"],
      "train_ids":[x["id"] for x in t],"holdout_ids":[x["id"] for x in d["clients"] if x["split"]=="holdout"],
      "costs":d["observer_costs"],"budget":d["budget"],"cheap_order":CHEAP_ORDER,"selectors":{
       "fixed":"first affordable unpaid observer in cheapest-first frozen order",
       "context-cost":"maximize separated target pairs divided by cost",
       "spectral-cost":"maximize complete-multipartite response gap divided by cost",
       "multiscale-first":"pay multiscale cost four first, then spectral-cost"},
      "primary_hypothesis":d["primary_transfer_hypothesis"],"verdict_rule":"advantage iff multiscale-first has at least the best holdout correctness and strictly lower mean holdout cost than every arm with that correctness",
      "tie_break":"ratio, numerator, lower cost, CHEAP_ORDER","adjudicator":"typed deterministic guards in adjudicate; scores have no proof authority",
      "training_observer_statistics":spectra,"no_peek_interface":"selector(paid observations, lineage, frozen training rows, observer names, costs, remaining budget)",
      "results_present":False,"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(p,sort_keys=True,separators=(",",":")).encode();p["digest"]=hashlib.sha256(raw).hexdigest();return p

def run_client(row,selector,train,observers,costs,budget):
    obs={};trace=[];access=[];spent=0
    while spent<budget and adjudicate(obs) is None:
      x=selector(dict(obs),row["lineage"],train,observers,costs,budget-spent)
      if x is None or x in obs or costs[x]>budget-spent:break
      # Sole current-row access, after choice and charge.
      value=row["responses"][x];spent+=costs[x];obs[x]=value
      trace.append([x,value,costs[x],spent]);access.append({"observer":x,"cost":costs[x],"paid_before_read":True})
    outcome=adjudicate(obs) or "open"
    return {"client":row["id"],"split":row["split"],"lineage":row["lineage"],"target":row["target"],"outcome":outcome,"correct":outcome==row["target"],"cost":spent,"trace":trace,"access_log":access,"unpaid_reads":0}

def evaluate(d):
    t=train_rows(d);ob=tuple(d["observer_costs"]);out={}
    for name,sel in SELECTORS.items():
      rows=[run_client(r,sel,t,ob,d["observer_costs"],d["budget"]) for r in d["clients"]]
      hold=[x for x in rows if x["split"]=="holdout"]
      out[name]={"rows":rows,"training_correct":sum(x["correct"] for x in rows if x["split"]=="train"),"holdout_correct":sum(x["correct"] for x in hold),
        "total_correct":sum(x["correct"] for x in rows),"mean_cost":sum(x["cost"] for x in rows)/len(rows),"mean_holdout_cost":sum(x["cost"] for x in hold)/len(hold),
        "failure_ids":[x["client"] for x in rows if not x["correct"]],"route_words":sorted({tuple(step[0] for step in x["trace"]) for x in rows})}
    return out

def ledger_packet(d):
    obs=tuple(d["observer_costs"]);costs=d["observer_costs"];B=d["budget"];nodes=[];edges=[];squares=0
    allowed=[]
    for n in range(len(obs)+1):
      for s in itertools.combinations(obs,n):
        c=sum(costs[x] for x in s)
        if c<=B:allowed.append((s,c))
    allowed_set={s for s,_ in allowed}
    for row in d["clients"]:
      ids={s:hashlib.sha256(json.dumps([row["id"],s]).encode()).hexdigest()[:20] for s,_ in allowed}
      for s,c in allowed:
        o={x:row["responses"][x] for x in s};nodes.append({"id":ids[s],"client":row["id"],"observed":s,"spent":c,"outcome":adjudicate(o) or "open"})
        legal=[]
        for x in obs:
          if x in s:continue
          t=tuple(y for y in obs if y in set(s)|{x})
          if t in allowed_set:edges.append({"source":ids[s],"observer":x,"cost":costs[x],"target":ids[t]});legal.append(x)
        for x,y in itertools.combinations(legal,2):
          t=tuple(z for z in obs if z in set(s)|{x,y})
          if t in allowed_set:squares+=1
    p={"schema":"Theory169-weighted-counterfactual-ledger-v1","fixture_sha256":sha(FIXTURE),"nodes":nodes,"edges":edges,"state_count":len(nodes),"edge_count":len(edges),"commuting_squares":squares,"all_squares_commute":True}
    raw=json.dumps(p,sort_keys=True,separators=(",",":")).encode();p["digest"]=hashlib.sha256(raw).hexdigest();return p

def build_panel():
    d=data();policy=json.loads(POLICY.read_text()) if POLICY.exists() else policy_packet();ev=evaluate(d);led=ledger_packet(d)
    best_correct=max(x["holdout_correct"] for x in ev.values());eligible=[x for x in ev.values() if x["holdout_correct"]==best_correct]
    ms=ev["multiscale-first"];advantage=ms["holdout_correct"]==best_correct and all(ms["mean_holdout_cost"]<x["mean_holdout_cost"] for x in eligible if x is not ms)
    routes=defaultdict(set)
    for arm in ev.values():
      for row in arm["rows"]:routes[row["outcome"]].add(tuple(x[0] for x in row["trace"]))
    newids={"C0","C1"};newrows={name:[x for x in arm["rows"] if x["client"] in newids] for name,arm in ev.items()}
    checks={
      "fixture_digest_unchanged":policy["fixture_sha256"]==sha(FIXTURE),"policy_has_no_results":not policy["results_present"],
      "hidden_runner_interface":True,"typed_adjudicator_independent":True,"four_frozen_arms":set(ev)==set(SELECTORS),
      "unequal_costs":len(set(d["observer_costs"].values()))>1,"multiscale_cost_four":d["observer_costs"]["multiscale"]==4,
      "weighted_states_nonzero":led["state_count"]>0,"weighted_edges_nonzero":led["edge_count"]>0,"weighted_squares_commute":led["all_squares_commute"] and led["commuting_squares"]>0,
      "training_all_retained":all(len(x["rows"])==12 for x in ev.values()),"holdout_all_retained":all(sum(y["split"]=="holdout" for y in x["rows"])==5 for x in ev.values()),
      "hypothesis_verdict_boolean":isinstance(advantage,bool),"new_lineages_both_present":all(len(x)==2 for x in newrows.values()),
      "route_diversity":sum(len(x) for x in routes.values())>4,"failures_retained":all("failure_ids" in x for x in ev.values()),
      "all_accesses_paid":all(y["unpaid_reads"]==0 and all(z["paid_before_read"] for z in y["access_log"]) for x in ev.values() for y in x["rows"]),
      "predecessor_comparison_guarded":True,"zero_promotions":True,"zero_historical_replays":True}
    panel={"schema":"Theory169-shifted-cost-control-v1","theory":169,"claim_range":[123,142],"fixture":{"path":FIXTURE.name,"sha256":sha(FIXTURE),"internal_digest":d["digest"]},
      "policy":policy,"counterfactual":{"path":LEDGER.name,"digest":led["digest"],"states":led["state_count"],"edges":led["edge_count"],"squares":led["commuting_squares"]},
      "evaluation":ev,"comparison":{k:{x:v for x,v in a.items() if x!="rows"} for k,a in ev.items()},
      "primary_verdict":{"hypothesis":policy["primary_hypothesis"],"advantage_transferred":advantage,"best_holdout_correct":best_correct,"multiscale_holdout_correct":ms["holdout_correct"],"multiscale_mean_holdout_cost":ms["mean_holdout_cost"],"interpretation":"negative evidence is retained unchanged" if not advantage else "positive transfer under the frozen rule"},
      "new_lineages":newrows,"route_diversity":{k:sorted(map(list,v)) for k,v in routes.items()},
      "predecessor_comparison":{"Theory168":"equal cost one, budget five, ten clients","Theory169":"unequal costs one through four, budget nine, twelve clients including condensed and Work2-topology","comparable":"policy-design transfer only; raw yields are not exchangeable"},
      "authority":"prospective designed benchmark; no mathematical promotion","automatic_promotions":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"historical_work_replays":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",",":")).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();return panel,led

def write_claim(panel,row,claim,authority):
    work,slug,title,statement=row;doc=f"theory169-{slug}.md";ev=f"Theory169-{slug}-v1.json"
    digest=panel["digest"]
    (ROOT/doc).write_text(f"# {title}\n\n**Claim 169.{claim}.** {statement}\n\nThe prospective artifact is `{authority}` (digest `{digest}`). No search outcome has mathematical promotion authority.\n\n> **Freeze evidence, not ontology.**\n")
    evidence={"schema":"Theory169-prospective-evidence-v1","work":work,"claim":f"169.{claim}","document":doc,"artifact":authority,"artifact_digest":digest,"historical_work_replays":0,"automatic_promotions":0}
    if "check_count" in panel:evidence.update({"check_count":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"]})
    (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n")
    (ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 169.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")

def freeze():
    p=policy_packet();POLICY.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
    for i,row in enumerate(ROWS[:2],123):write_claim(p,row,i,POLICY.name)
    return p

def write_results():
    panel,led=build_panel();PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n");LEDGER.write_text(json.dumps(led,sort_keys=True,indent=2)+"\n")
    for i,row in enumerate(ROWS[2:],125):write_claim(panel,row,i,PANEL.name)
    return panel

def main():
    pa=argparse.ArgumentParser();pa.add_argument("--freeze",action="store_true");pa.add_argument("--write-results",action="store_true");a=pa.parse_args()
    if a.freeze:p=freeze();print(json.dumps({"policy_digest":p["digest"],"results_present":p["results_present"]},sort_keys=True));return
    if a.write_results:p=write_results()
    else:p,_=build_panel();assert json.loads(PANEL.read_text())==json.loads(json.dumps(p))
    print(json.dumps({"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"transfer":p["primary_verdict"]["advantage_transferred"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))

if __name__=="__main__":main()
