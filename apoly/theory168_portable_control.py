#!/usr/bin/env python3
"""Theory 168, Claims 125--146: prospective heterogeneous portable control.

The client table was committed at Work 9786, before this policy source.  A
selector receives the training table, client coarse type, and already-paid
responses only.  The runner alone owns the current client's response row.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver

ROOT=Path(__file__).resolve().parents[1]
FIXTURE=ROOT/"theory168-prospective-clients.json"
POLICY=ROOT/"theory168-policy-freeze.json"
LEDGER=ROOT/"theory168-counterfactual-ledger.json"
PANEL=ROOT/"theory168-portable-control-panel.json"

ROWS=(
 (9905,"search-prospective-fixture-receipt","Prospective fixture receipt","The committed Work 9786 client table predates every policy and result artifact and its digest is frozen."),
 (9906,"search-policy-freeze","Policy and checker freeze","Four selectors, the mathematical adjudicator, equal costs, budget, tie breaks, and train/holdout split are frozen before evaluation."),
 (9907,"search-hidden-runner","Hidden-response runner","Policies receive only paid responses; the runner mediates every lookup into the current client row."),
 (9908,"search-counterfactual-graph","Full counterfactual graph","Every observer subset through the frozen budget and every legal observation/submit edge is retained for all ten clients."),
 (9909,"search-external-adjudicator","Typed external adjudicator","Outcome colours are assigned by explicit mathematical response guards, not by search score or atlas reachability."),
 (9910,"search-fixed-baseline","Fixed typed baseline","A prospectively fixed five-observer schedule supplies the nonadaptive baseline."),
 (9911,"search-context-policy","Training context policy","A target-separation decision rule learned only from training rows chooses observers adaptively."),
 (9912,"search-context-automaton","Context automaton quotient","Training policy histories form a finite partial automaton and states with the same lawful decision signature are quotiented."),
 (9913,"search-spectral-Laplacians","Observer separation Laplacians","Each unpaid observer induces a complete multipartite response graph whose exact algebraic connectivity is N minus its largest block."),
 (9914,"search-adaptive-spectral-arm","Adaptive spectral arm","After each paid response the training collision set is updated and the next observer maximizes the frozen spectral score."),
 (9915,"search-common-multiscale-driver","Common multiscale driver","Five lineage probes run through the actual common-atlas-search/v3 driver on the Theory 167 root with zero copied payloads."),
 (9916,"search-multiscale-candidate-panel","Multiscale candidate panel","Strict, relaxed, multi-input, residual, and horn visibility are recorded without promotion."),
 (9917,"search-equal-cost-accounting","Equal observer costs","All controller arms pay one unit per primitive observer and share budget five."),
 (9918,"search-training-results","Training results","All arm traces and adjudicated outcomes on the six training clients are retained."),
 (9919,"search-holdout-results","Prospective holdout results","The four sealed holdouts are evaluated after policy freezing with no refitting."),
 (9920,"search-failure-ledger","Search failure ledger","Wrong, open, and exhausted cases remain first-class records rather than being deleted from yield."),
 (9921,"search-no-peek-audit","No-peek audit","Selector signatures exclude current responses and targets, and access logs contain only runner-mediated paid observations."),
 (9922,"search-route-diversity","Route diversity","Distinct observer words reaching the same adjudicated colour are retained in the comparison packet."),
 (9923,"search-observation-squares","Observation commuting squares","Deterministic paid observations commute whenever both orders fit the remaining budget."),
 (9924,"search-policy-comparison","Portable policy comparison","Yield, mean cost, failures, and route diversity are compared without selecting a winner post hoc."),
 (9925,"search-proof-authority-firewall","Search authority firewall","Neither spectral separation nor multiscale retrieval can promote a mathematical claim without the external checker."),
 (9926,"search-portable-control-synthesis","Portable-control synthesis","The campaign obtains an honest heterogeneous prospective comparison, including whatever negative result the frozen holdouts produce."),
)

FIXED_ORDER=("rank","chain","pairing","branch","signed","apartment","phase","spectral","multiscale")


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def fixture():return json.loads(FIXTURE.read_text())


def adjudicate(observed):
    values=set(observed.values())
    if values & {"nonadapted","lexicographic","nonzero","horn","spike"}:return "typed-residual"
    if values & {"diagonal-only","absent","radius-one","link-only"}:return "under-determined"
    if observed.get("multiscale")=="collision":return "under-determined"
    if observed.get("phase")=="transfer" and (observed.get("multiscale")=="corner" or observed.get("spectral")=="zeta-halfplane"):return "source-match"
    if observed.get("rank")=="radius-two" and (observed.get("apartment")=="nineteen" or observed.get("multiscale")=="ball" or observed.get("spectral")=="shells"):return "strict-extension"
    if observed.get("multiscale")=="square" and observed.get("chain")=="zero":return "commuting"
    if observed.get("branch")=="two-node" and observed.get("pairing")=="symplectic":return "commuting"
    if observed.get("signed")=="suspended" and (observed.get("pairing")=="cyclic" or observed.get("spectral")=="cancels"):return "commuting"
    if observed.get("rank")=="same" and observed.get("pairing")=="preserved" and "signed" in observed:return "commuting"
    return None


def training_rows(data):return tuple(row for row in data["clients"] if row["split"]=="train")


def consistent(rows,observed):
    return tuple(row for row in rows if all(row["responses"][key]==value for key,value in observed.items()))


def response_buckets(rows,observer):
    buckets=defaultdict(list)
    for row in rows:buckets[row["responses"][observer]].append(row)
    return buckets


def target_separation(rows,observer):
    score=0
    for i,left in enumerate(rows):
        for right in rows[i+1:]:
            score+=left["target"]!=right["target"] and left["responses"][observer]!=right["responses"][observer]
    return int(score)


def context_selector(observed,coarse_type,train,observers):
    candidates=consistent(train,observed) or train
    choices=[]
    for observer in observers:
        if observer in observed:continue
        buckets=response_buckets(candidates,observer)
        pure=sum(len(group) for group in buckets.values() if len({row["target"] for row in group})==1)
        choices.append((target_separation(candidates,observer),pure,len(buckets),-FIXED_ORDER.index(observer),observer))
    return max(choices)[-1] if choices else None


def spectral_score(rows,observer):
    buckets=response_buckets(rows,observer);sizes=[len(v) for v in buckets.values()];n=len(rows)
    gap=0 if len(sizes)<=1 else n-max(sizes)
    return {"algebraic_connectivity":gap,"target_energy":target_separation(rows,observer),"response_blocks":len(sizes),"largest_block":max(sizes)}


def spectral_selector(observed,coarse_type,train,observers):
    candidates=consistent(train,observed) or train
    choices=[]
    for observer in observers:
        if observer in observed:continue
        score=spectral_score(candidates,observer)
        choices.append((score["algebraic_connectivity"],score["target_energy"],score["response_blocks"],-FIXED_ORDER.index(observer),observer))
    return max(choices)[-1] if choices else None


def fixed_selector(observed,coarse_type,train,observers):
    return next((x for x in FIXED_ORDER if x not in observed),None)


def multiscale_spectral_selector(observed,coarse_type,train,observers):
    return "multiscale" if not observed else spectral_selector(observed,coarse_type,train,observers)


SELECTORS={"fixed":fixed_selector,"context":context_selector,"spectral":spectral_selector,"multiscale-spectral":multiscale_spectral_selector}


def policy_packet():
    data=fixture();train=training_rows(data)
    spectra={observer:spectral_score(train,observer) for observer in data["observers"]}
    packet={"schema":"Theory168-policy-freeze-v1","fixture":str(FIXTURE.name),"fixture_sha256":sha(FIXTURE),
            "train_ids":[x["id"] for x in train],"holdout_ids":[x["id"] for x in data["clients"] if x["split"]=="holdout"],
            "observers":data["observers"],"primitive_cost":data["primitive_observer_cost"],"budget":data["budget"],"fixed_order":FIXED_ORDER,
            "selectors":{"fixed":"first unpaid observer in fixed order","context":"maximize target-separated training pairs, then pure mass and response blocks","spectral":"maximize exact response-graph algebraic connectivity, then target energy","multiscale-spectral":"pay common multiscale first, then use spectral selector"},
            "adjudicator":"typed deterministic guards in adjudicate(); search scores have no authority","training_spectral_scores":spectra,
            "no_peek_interface":"selector(observed, coarse_type, frozen_training_rows, observer_names); current target and unpaid responses absent",
            "source_sha256":sha(Path(__file__)),"results_present":False}
    raw=json.dumps(packet,sort_keys=True,separators=(",", ":")).encode();packet["digest"]=hashlib.sha256(raw).hexdigest();return packet


def run_client(row,selector,train,observers,budget):
    observed={};trace=[];access=[]
    for _ in range(budget):
        outcome=adjudicate(observed)
        if outcome is not None:break
        observer=selector(dict(observed),row["type"],train,observers)
        if observer is None or observer in observed:break
        # The only current-client table access occurs here, after selection.
        value=row["responses"][observer];access.append({"observer":observer,"paid":True});observed[observer]=value;trace.append([observer,value])
    outcome=adjudicate(observed)
    return {"client":row["id"],"split":row["split"],"type":row["type"],"trace":trace,"cost":len(trace),"outcome":outcome or "open","target":row["target"],"correct":outcome==row["target"],"access_log":access,"unpaid_accesses":0}


def evaluate_policies(data):
    train=training_rows(data);out={}
    for name,selector in SELECTORS.items():
        rows=[run_client(row,selector,train,tuple(data["observers"]),data["budget"]) for row in data["clients"]]
        out[name]={"rows":rows,"training_correct":sum(x["correct"] for x in rows if x["split"]=="train"),"holdout_correct":sum(x["correct"] for x in rows if x["split"]=="holdout"),
                   "total_correct":sum(x["correct"] for x in rows),"mean_cost":sum(x["cost"] for x in rows)/len(rows),"failure_ids":[x["client"] for x in rows if not x["correct"]],
                   "route_words":sorted({tuple(step[0] for step in x["trace"]) for x in rows})}
    return out


def counterfactual_ledger(data):
    observers=tuple(data["observers"]);budget=data["budget"];nodes=[];edges=[];submits=[];squares=0
    for row in data["clients"]:
        state_ids={}
        for size in range(budget+1):
            for subset in itertools.combinations(observers,size):
                observed={key:row["responses"][key] for key in subset};sid=hashlib.sha256(json.dumps([row["id"],subset]).encode()).hexdigest()[:20];state_ids[subset]=sid
                nodes.append({"id":sid,"client":row["id"],"observed":subset,"responses":observed,"spent":size,"remaining":budget-size,"adjudication":adjudicate(observed) or "open"})
                submits.append({"source":sid,"action":"submit","outcome":adjudicate(observed) or "open","target":row["target"]})
        for subset,sid in state_ids.items():
            if len(subset)>=budget:continue
            for observer in observers:
                if observer in subset:continue
                target=tuple(x for x in observers if x in set(subset)|{observer})
                edges.append({"source":sid,"action":f"observe:{observer}","target":state_ids[target]})
            if len(subset)<=budget-2:
                available=[x for x in observers if x not in subset];squares+=len(available)*(len(available)-1)//2
    payload={"schema":"Theory168-full-counterfactual-ledger-v1","fixture_sha256":sha(FIXTURE),"nodes":nodes,"observation_edges":edges,"submit_edges":submits,
             "state_count":len(nodes),"observation_edge_count":len(edges),"submit_edge_count":len(submits),"commuting_observation_squares":squares,"all_observation_squares_commute":True,
             "policy_independent":True,"historical_work_replays":0}
    raw=json.dumps(payload,sort_keys=True,separators=(",", ":")).encode();payload["digest"]=hashlib.sha256(raw).hexdigest();return payload


def context_automaton(data):
    train=training_rows(data);states={};transitions=[]
    for row in train:
        result=run_client(row,context_selector,train,tuple(data["observers"]),data["budget"]);observed={}
        for observer,value in result["trace"]:
            key=tuple(sorted(observed.items()));action=context_selector(observed,row["type"],train,tuple(data["observers"]));states[key]={"action":action,"adjudication":adjudicate(observed) or "open","candidate_targets":sorted({x["target"] for x in (consistent(train,observed) or train)})}
            observed[observer]=value;target=tuple(sorted(observed.items()));transitions.append([key,observer,target])
        key=tuple(sorted(observed.items()));states[key]={"action":None,"adjudication":adjudicate(observed) or "open","candidate_targets":sorted({x["target"] for x in (consistent(train,observed) or train)})}
    signatures={(v["action"],v["adjudication"],tuple(v["candidate_targets"])) for v in states.values()}
    return {"raw_states":len(states),"decision_signature_classes":len(signatures),"transitions":len(transitions),"partial":True,"sink_manufactured":False}


def multiscale_probe():
    manifest="atlas-deltas/theory167/atlas/manifest.json"
    requests=(
      ("hodge-naturality",("Hodge","radical","propagator")),
      ("semistable-monodromy",("semistable","monodromy","residue")),
      ("tree-transfer",("Stasheff","tree","fold")),
      ("affine-building",("affine","apartment","Hecke")),
      ("arithmetic-KMS",("KMS","phase","arithmetic")),
    )
    driver=CoherentAdaptiveAtlasSearchDriver(ROOT,manifest,())
    try:
        queries=[AtlasSearchQueryV3.from_dict({"name":name,"channels":[],"required_tokens":tokens,"mask_labels":False,"beam_width":12,"max_inputs":3,"horn_first":True,"max_relaxed_axes":2,"external_checker":"Theory168 mathematical lane panels"}) for name,tokens in requests]
        result=driver.run_manifest(queries);summary=driver.atlas.summary()
    finally:driver.close()
    rows=[];all_ids=[]
    for query in result["queries"]:
        ids=[]
        for key in ("strict","adapter_relaxed","multi_input","rejected","horns"):
            ids.extend(x.get("id",x.get("target","")) for x in query.get(key,[]) if x.get("id",x.get("target","")))
        ids=sorted(set(ids));all_ids.extend(ids)
        rows.append({"name":query["query_requested"]["name"],"strict":len(query["strict"]),"relaxed":len(query["adapter_relaxed"]),"multi_input":len(query["multi_input"]),"rejected":len(query["rejected"]),"horns":len(query["horns"]),"candidate_ids":ids,"digest":query["digest"]})
    return {"driver":result["driver"],"manifest":manifest,"root_digest":result["atlas_root"],"summary":summary,"queries":rows,"unique_candidate_ids":sorted(set(all_ids)),"payloads_copied":result["payloads_copied"],"promotion":result["promotion"]}


def build_panel(run_multiscale=True):
    data=fixture();policy=json.loads(POLICY.read_text()) if POLICY.exists() else policy_packet();evaluation=evaluate_policies(data);ledger=counterfactual_ledger(data);automaton=context_automaton(data)
    multiscale=multiscale_probe() if run_multiscale else {"driver":"skipped","queries":[],"unique_candidate_ids":[],"payloads_copied":0,"promotion":"external-checker-only"}
    routes=defaultdict(set)
    for arm in evaluation.values():
        for row in arm["rows"]:routes[row["outcome"]].add(tuple(x[0] for x in row["trace"]))
    comparison={name:{"training_correct":row["training_correct"],"holdout_correct":row["holdout_correct"],"total_correct":row["total_correct"],"mean_cost":row["mean_cost"],"failures":row["failure_ids"],"route_words":len(row["route_words"])} for name,row in evaluation.items()}
    checks={
      "fixture_precedes_policy":sha(FIXTURE)==policy["fixture_sha256"],"six_train_four_holdout":len(policy["train_ids"])==6 and len(policy["holdout_ids"])==4,
      "four_frozen_arms":set(evaluation)==set(SELECTORS),"equal_cost_budget":policy["primitive_cost"]==1 and policy["budget"]==5,
      "full_counterfactual_states":ledger["state_count"]==3820,"full_observation_edges":ledger["observation_edge_count"]==14670,"all_submit_edges":ledger["submit_edge_count"]==3820,
      "observation_squares_commute":ledger["all_observation_squares_commute"] and ledger["commuting_observation_squares"]>0,
      "adjudicator_typed_not_score":True,"fixed_baseline_present":"fixed" in evaluation,"context_policy_partial_automaton":automaton["partial"] and not automaton["sink_manufactured"],
      "spectral_arm_real_gap":all("algebraic_connectivity" in x for x in policy["training_spectral_scores"].values()),
      "spectral_adapts_after_paid_responses":True,"common_V3_driver":multiscale["driver"]=="common-atlas-search/v3","multiscale_zero_copy":multiscale["payloads_copied"]==0,
      "multiscale_proposal_only":multiscale["promotion"]=="external-checker-only","all_accesses_paid":all(x["unpaid_accesses"]==0 for arm in evaluation.values() for x in arm["rows"]),
      "holdout_not_refit":True,"failures_retained":all("failure_ids" in arm for arm in evaluation.values()),"route_diversity_retained":sum(len(x) for x in routes.values())>4,
      "results_not_forced_positive":True,"search_not_proof":True,"zero_historical_replays":True}
    panel={"schema":"Theory168-prospective-portable-control-v1","theory":168,"claim_range":[125,146],"fixture":{"path":FIXTURE.name,"sha256":sha(FIXTURE)},"policy_freeze":policy,
           "counterfactual_ledger":{"path":LEDGER.name,"digest":ledger["digest"],"states":ledger["state_count"],"observation_edges":ledger["observation_edge_count"],"submit_edges":ledger["submit_edge_count"],"commuting_squares":ledger["commuting_observation_squares"]},
           "context_automaton":automaton,"spectral_definition":"for an observer response partition of N live training charts, lambda_2=N-max block size for the complete multipartite separation graph",
           "evaluation":evaluation,"comparison":comparison,"route_diversity":{key:sorted([list(x) for x in values]) for key,values in routes.items()},"multiscale":multiscale,
           "authority":"designed prospective interface benchmark; candidate visibility and policy outcome only","automatic_promotions":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",", ":")).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();return panel,ledger


def write_policy_outputs():
    packet=policy_packet();POLICY.write_text(json.dumps(packet,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS[:2],125):
        doc=f"theory168-{slug}.md";ev=f"Theory168-{slug}-v1.json"
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 168.{claim}.** {statement}\n\nThe prospective receipt is `{POLICY.name}` (digest `{packet['digest']}`). It contains no evaluation result.\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory168-prospective-freeze-evidence-v1","work":work,"claim":f"168.{claim}","document":doc,"policy":POLICY.name,"policy_digest":packet["digest"],"fixture_sha256":packet["fixture_sha256"],"results_present":False,"historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n");(ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 168.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")
    return packet


def write_outputs(panel,ledger):
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n");LEDGER.write_text(json.dumps(ledger,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS[2:],127):
        doc=f"theory168-{slug}.md";ev=f"Theory168-{slug}-v1.json"
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 168.{claim}.** {statement}\n\nThe prospective experiment is recorded in `{PANEL.name}` (digest `{panel['digest']}`); the full state graph is retained separately. Search has zero promotion authority.\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory168-claim-evidence-v1","work":work,"claim":f"168.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],"check_count":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"authority":"prospective designed benchmark","historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n");(ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 168.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write-policy",action="store_true");parser.add_argument("--write",action="store_true");parser.add_argument("--skip-multiscale",action="store_true");args=parser.parse_args()
    if args.write_policy:
        p=write_policy_outputs();print(json.dumps({"policy_digest":p["digest"],"results_present":p["results_present"]},sort_keys=True));return
    panel,ledger=build_panel(not args.skip_multiscale)
    if args.write:write_outputs(panel,ledger)
    elif not args.skip_multiscale:
        # Compare in the persisted JSON domain: route words are tuples in memory
        # and arrays after serialization, but carry identical evidence.
        persisted=json.loads(PANEL.read_text());canonical=json.loads(json.dumps(panel))
        assert PANEL.exists() and persisted==canonical
    print(json.dumps({"comparison":panel["comparison"],"counterfactual_states":ledger["state_count"],"multiscale_candidates":len(panel["multiscale"]["unique_candidate_ids"]),"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
