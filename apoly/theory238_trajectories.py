#!/usr/bin/env python3
"""Append prospective ten-field Theory 237 trajectories to the canonical export."""
from __future__ import annotations

import argparse
import ast
import json
import re
from collections import Counter

from theory237_search import RULES
from theory238_common import ROOT, file_digest, finalize_panel, seal, write_json


FIELDS=("available_occurrences","diagram_ast","coefficient_context","branch_context","residual_ast","guard_environment","tangent_status","native_debt","authority_ceiling","checker_budget")


def expression_structure(text):
    # Abductive holes are serialized as ?Type in the search ledger; strip the
    # marker for syntax traversal while retaining the hole in missing_types.
    root=ast.parse(re.sub(r"\?([A-Za-z_][A-Za-z0-9_]*)",r"\1",text),mode="eval").body;calls=[];leaves=[]
    def walk(node):
        if isinstance(node,ast.Call):
            for arg in node.args:walk(arg)
            if isinstance(node.func,ast.Name):calls.append(node.func.id)
        elif isinstance(node,ast.Name):leaves.append(node.id)
    walk(root);return calls,leaves


def quality(decision):
    if decision.startswith("admit"):return "admitted"
    if decision.startswith("reject"):return "rejected"
    if decision.startswith("block"):return "censored-blocked"
    return "censored"


def lineage(output):
    probes=(("hodge","hodge"),("kahler","kahler"),("solid","condensed"),("kpi","condensed"),("congruence","discrete-lie"),("parahoric","discrete-lie"),("eml","eml"),("response","eml"),("monoid","arithmetic"),("append","automata"),("spect","spectral"),("strict","work2"),("hierarch","reflective-search"),("trajectory","reflective-search"),("policy","reflective-search"))
    lowered=output.lower();return next((label for needle,label in probes if needle in lowered),"cross-lineage")


def context(candidate,leaves):
    words=" ".join(candidate.get("residuals",[])+candidate.get("missing",[])+[candidate["output"]]).lower()
    coefficient="F3" if any(x in words for x in ("characteristic","tor","kpi","modular","congruence")) else ("C" if any(x in words for x in ("eml","response","resolvent")) else "declared-unspecified")
    branch="principal-or-declared" if "eml" in words or "branch" in words else "not-applicable"
    native=any(x in words for x in ("native","replacement","solid","globalization","open","required"))
    counts=Counter(leaves)
    return {"available_occurrences":dict(sorted(counts.items())),"diagram_ast":{"expression":candidate["expression"],"calls":candidate.get("rules",[])},"coefficient_context":coefficient,"branch_context":branch,"residual_ast":candidate.get("residuals",[]),"guard_environment":{"missing_inputs":candidate.get("missing",[]),"search_authority":candidate.get("authority")},"tangent_status":"invalid" if candidate["output"]=="PolicyGradientLoop" else "not-applicable","native_debt":native,"authority_ceiling":candidate.get("authority"),"checker_budget":max(1,256-candidate.get("cost",0))}


def build(write=False):
    parent=json.loads((ROOT/"theory237-trajectories.json").read_text());search=json.loads((ROOT/"theory237-search.json").read_text());adj=json.loads((ROOT/"theory237-adjudication.json").read_text())
    decisions={r["candidate_id"]:r for r in adj["candidate_adjudications"]};records=[]
    for old in parent["records"]:
        row=dict(old);row["rich_state_status"]="historical-partial-not-imputed";records.append(row)
    new=[]
    for candidate in search["retained_candidates"]:
        calls,leaves=expression_structure(candidate["expression"]);decision=decisions[candidate["candidate_id"]]
        row={"schema":"AtlasTrajectory/v3","theory":237,"candidate_id":candidate["candidate_id"],"expression":candidate["expression"],"calls_postorder":calls,"input_types":sorted(set(leaves)),"output_type":candidate["output"],"missing_types":candidate["missing"],"residuals":candidate["residuals"],"cost":candidate["cost"],"search_authority":candidate["authority"],"manual_decision":decision["decision"],"quality_label":quality(decision["decision"]),"benchmark_hard_discharge":False,"lineage_group":lineage(candidate["output"]),"construction_shape":"abductive-hole" if candidate["missing"] else ("residual-corrected" if candidate["residuals"] else ("direct" if len(calls)<=1 else "composite")),"provenance":{"path":"theory237-search.json","source_digest":file_digest("theory237-search.json"),"adjudication_digest":adj["digest"]},"rich_state_status":"prospective-native","rich_state":context(candidate,leaves)}
        row["semantic_key"]=json.dumps([row["output_type"],row["calls_postorder"],row["input_types"],row["missing_types"],row["residuals"],row["rich_state"]],sort_keys=True,separators=(",",":"));row["duplicate_multiplicity"]=1;row["sample_weight"]=1.0;row["trajectory_environment_valid"]=not candidate["missing"];new.append(row);records.append(row)
    rules=list(parent["rule_registry"])+[{"name":r.name,"inputs":list(r.inputs),"output":r.output,"cost":r.cost,"residuals":list(r.residuals),"authority":r.authority,"introduced":237} for r in RULES]
    by_name={r["name"]:r for r in rules};steps=list(parent["steps"])
    for record in new:
        available=set(record["input_types"])
        for index,action in enumerate(record["calls_postorder"]):
            rule=by_name[action];missing=sorted(set(rule["inputs"])-available)
            steps.append({"schema":"AtlasTrajectoryStep/v3","theory":237,"candidate_id":record["candidate_id"],"lineage_group":record["lineage_group"],"construction_shape":record["construction_shape"],"state":{"rich_state":record["rich_state"],"available_types":sorted(available),"target_type":record["output_type"],"step_index":index},"action":action,"action_inputs":rule["inputs"],"action_output":rule["output"],"environment_missing":missing,"quality_label":record["quality_label"],"sample_weight":1.0,"terminal":index==len(record["calls_postorder"])-1});available.add(rule["output"])
    stats={"records":len(records),"new_prospective_rich_records":len(new),"historical_partial_records":len(parent["records"]),"steps":len(steps),"rules":len(rules),"independent_families":len({(r["theory"],r["lineage_group"],r["output_type"]) for r in records}),"quality":dict(Counter(r["quality_label"] for r in records)),"lineages":dict(Counter(r["lineage_group"] for r in records)),"native_rich_fields":len(FIELDS)}
    result=seal({"schema":"Theory238-prospective-rich-trajectory-export-v1","parent":{"path":"theory237-trajectories.json","digest":parent["digest"]},"records":records,"steps":steps,"rule_registry":rules,"statistics":stats,"rich_state_fields":list(FIELDS),"historical_policy":"legacy trajectories remain explicitly partial; missing rich fields are not invented","feature_firewall":["candidate/work IDs excluded","manual decision hidden from model features","paths and result prose excluded","authority is a ceiling, not a reward"],"automatic_promotions":0})
    checks={"parent_retained":records[:len(parent["records"])]==[{**r,"rich_state_status":"historical-partial-not-imputed"} for r in parent["records"]],"fifty_nine_new":len(new)==59,"ten_native_fields":all(set(r["rich_state"])==set(FIELDS) for r in new),"all_new_adjudicated":all(r["manual_decision"] for r in new),"all_new_provenance_pinned":all(len(r["provenance"]["source_digest"])==64 for r in new),"rules_extended_by_sixty":len(rules)==len(parent["rule_registry"])+60,"censored_retained":any(r["quality_label"].startswith("censored") for r in new),"zero_hard_discharges":not any(r["benchmark_hard_discharge"] for r in new),"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-trajectories-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-trajectories.json",result);write_json(ROOT/"theory238-trajectories-computation-panel.json",panel)
        with (ROOT/"theory238-trajectories.jsonl").open("w") as handle:
            for row in records:handle.write(json.dumps(row,sort_keys=True,separators=(",",":"))+"\n")
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],**result["statistics"]},indent=2));raise SystemExit(bool(panel["failures"]))
