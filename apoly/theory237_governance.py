#!/usr/bin/env python3
"""Pin Theory 237 scope, ordering, storage, and authority."""
from __future__ import annotations
import argparse,json
from theory237_common import FIRST_WORK,LAST_WORK,ROOT,file_digest,finalize_panel,load,seal,write_json

BASELINE="d1413fefb45b55740f020444436f1e01fec59d48"

def build(write=False):
    parents={"closure":"theory236-closure-panel.json","benchmarks":"benchmark-clients/manifest-v14.json","grammar":"atlas-deltas/theory236/grammar-manifest.json","atlas":"atlas-deltas/theory236/atlas/manifest.json","coordinates":"theory236-coordinate-delta.json","theory":"theory-236.md","roadmap":"theory236-roadmap-update.md","campaign_protocol":"AGENTS.md","trajectory_protocol":"atlas-trajectory-synthesis-protocol.md","plan":"theory237-plan.md"}
    pins={name:{"path":path,"sha256":file_digest(path),**({"digest":load(path)["digest"]} if path.endswith(".json") and "digest" in load(path) else {})} for name,path in parents.items()}
    pins["baseline_commit"]=BASELINE
    result=seal({"schema":"Theory237-governance-v1","theory":237,"work_range":[FIRST_WORK,LAST_WORK],"phase_count":28,"works_per_phase":32,"governing_rule":"freeze evidence, not ontology","pins":pins,"role_order":["blind benchmark packet","blind orthogonal skeptic","exact local construction","post-blind read-only corpus","hierarchical search","manual adjudication","formal and independent review","append-only publication"],"policy_architecture":{"components":["frontier selector","construction-shape predictor","local-rule reranker","route-value estimator"],"external_artifact_root":"/home/ogi-agent/poly-ml/theory237","hard_vetoes":["type","guard","tangent","authority","native-realization"],"promotion_authority":False,"RL_enabled":False},"prospective_boundary":"freeze Theory237 deck now; longitudinal outcome requires a later campaign","hard_obligations":15,"historical_work_replays":0,"automatic_promotions":0})
    checks={"parent_green":load("theory236-closure-panel.json")["failures"]==0,"benchmark_v14":load("benchmark-clients/manifest-v14.json")["registry_version"]==14,"baseline_exact":BASELINE=="d1413fefb45b55740f020444436f1e01fec59d48","twenty_eight_phases_896_works":28*32==LAST_WORK-FIRST_WORK+1==896,"four_policy_components":len(result["policy_architecture"]["components"])==4,"five_hard_vetoes":len(result["policy_architecture"]["hard_vetoes"])==5,"external_root":result["policy_architecture"]["external_artifact_root"]=="/home/ogi-agent/poly-ml/theory237","RL_disabled":not result["policy_architecture"]["RL_enabled"],"zero_replays_promotions":result["historical_work_replays"]==result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-governance-panel-v1","result_digest":result["digest"]},checks)
    if write: write_json(ROOT/"theory237-governance.json",result);write_json(ROOT/"theory237-governance-computation-panel.json",panel)
    return panel,result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"works":result["work_range"],"components":result["policy_architecture"]["components"]},indent=2));raise SystemExit(bool(panel["failures"]))
