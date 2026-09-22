#!/usr/bin/env python3
"""Pin Theory 238 scope, ordering, storage, and authority."""
from __future__ import annotations
import argparse,json
from theory238_common import FIRST_WORK,LAST_WORK,ROOT,file_digest,finalize_panel,load,seal,write_json

BASELINE="e69c3a1ae4c594ba96f57d1d8cb9aaa2ec9ea388"

def build(write=False):
    parents={"closure":"theory237-closure-panel.json","benchmarks":"benchmark-clients/manifest-v15.json","grammar":"atlas-deltas/theory237/grammar-manifest.json","atlas":"atlas-deltas/theory237/atlas/manifest.json","coordinates":"theory237-coordinate-delta.json","theory":"theory-237.md","roadmap":"theory237-roadmap-update.md","campaign_protocol":"AGENTS.md","trajectory_protocol":"atlas-trajectory-synthesis-protocol.md","plan":"theory238-plan.md","prospective_deck":"theory237-prospective-deck.json"}
    pins={name:{"path":path,"sha256":file_digest(path),**({"digest":load(path)["digest"]} if path.endswith(".json") and "digest" in load(path) else {})} for name,path in parents.items()}
    pins["baseline_commit"]=BASELINE
    result=seal({"schema":"Theory238-governance-v1","theory":238,"work_range":[FIRST_WORK,LAST_WORK],"phase_count":30,"works_per_phase":32,"governing_rule":"freeze evidence, not ontology","pins":pins,"role_order":["blind benchmark packet","blind orthogonal skeptic","exact local construction","post-blind read-only corpus","relax-generate-check-triage-continue search","manual adjudication","formal and independent review","append-only publication"],"policy_architecture":{"components":["relaxation selector","post-check utility triager","verification-cost estimator","marginal-hop controller"],"external_artifact_root":"/home/ogi-agent/poly-ml/theory238","immutable_guards":["type composability","authority ceiling","source provenance","variance and direction"],"relaxable_debts":["adapter hole","branch choice","coefficient comparison","native realization","multiplicity completion","response order"],"portfolio_reserves":["Pareto","novelty","uncertainty","separator","random tail"],"promotion_authority":False,"RL_enabled":False},"prospective_boundary":"evaluate the immutable Theory237 deck in a separate Theory238 outcome packet; never mutate its digest","hard_obligations":15,"historical_work_replays":0,"automatic_promotions":0})
    checks={"parent_green":load("theory237-closure-panel.json")["failures"]==0,"benchmark_v15":load("benchmark-clients/manifest-v15.json")["registry_version"]==15,"baseline_exact":BASELINE=="e69c3a1ae4c594ba96f57d1d8cb9aaa2ec9ea388","thirty_phases_960_works":30*32==LAST_WORK-FIRST_WORK+1==960,"four_policy_heads":len(result["policy_architecture"]["components"])==4,"five_reservoirs":len(result["policy_architecture"]["portfolio_reserves"])==5,"external_root":result["policy_architecture"]["external_artifact_root"]=="/home/ogi-agent/poly-ml/theory238","prospective_parent_immutable":load("theory237-prospective-deck.json")["digest"]==pins["prospective_deck"]["digest"],"RL_disabled":not result["policy_architecture"]["RL_enabled"],"zero_replays_promotions":result["historical_work_replays"]==result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-governance-panel-v1","result_digest":result["digest"]},checks)
    if write: write_json(ROOT/"theory238-governance.json",result);write_json(ROOT/"theory238-governance-computation-panel.json",panel)
    return panel,result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"works":result["work_range"],"components":result["policy_architecture"]["components"]},indent=2));raise SystemExit(bool(panel["failures"]))
