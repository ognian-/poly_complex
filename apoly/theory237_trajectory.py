#!/usr/bin/env python3
"""Canonical multiscale trajectory export through Theory 236."""
from __future__ import annotations

import argparse,ast,importlib,json,sys
from collections import Counter,defaultdict
from theory237_common import ROOT,file_digest,finalize_panel,seal,write_json

THEORIES=tuple(range(228,237));sys.path.insert(0,str(ROOT/"apoly"))

def expression_structure(text):
    try: root=ast.parse(text,mode="eval").body
    except (SyntaxError,ValueError): return [],[]
    calls=[];leaves=[]
    def walk(node):
        if isinstance(node,ast.Call):
            for arg in node.args: walk(arg)
            if isinstance(node.func,ast.Name): calls.append(node.func.id)
        elif isinstance(node,ast.Name): leaves.append(node.id)
        else:
            for child in ast.iter_child_nodes(node): walk(child)
    walk(root);return calls,sorted(set(leaves))

def decisions(theory):
    data=json.loads((ROOT/f"theory{theory}-adjudication.json").read_text())
    rows=data.get("candidate_adjudications",data.get("decisions",[]))
    return {row["candidate_id"]:row for row in rows if row.get("candidate_id")}

def quality(name):
    name=(name or "unadjudicated").lower()
    if name.startswith("admit"): return "admitted"
    if "reject" in name or "false" in name: return "rejected"
    if "block" in name: return "censored-blocked"
    if name.startswith("retain") or "conditional" in name or name=="unadjudicated": return "censored"
    return "censored"

def lineage(output):
    probes=(("hodge","hodge"),("kahler","kahler"),("condens","condensed"),("perfect","condensed"),("parahoric","discrete-lie"),("congruence","discrete-lie"),("hecke","langlands"),("fox","mellin"),("eml","eml"),("fold","fold"),("factor","factorization"),("prime","arithmetic"),("aks","arithmetic"),("monoid","arithmetic"),("spect","spectral"),("residue","automata"),("automat","automata"),("trajectory","reflective-search"),("policy","reflective-search"))
    lowered=(output or "").lower();return next((label for needle,label in probes if needle in lowered),"cross-lineage")

def registry():
    rows={}
    for theory in THEORIES:
        module=importlib.import_module(f"theory{theory}_search")
        for rule in module.RULES:
            if isinstance(rule,tuple): name,inputs,output,cost,residuals,authority=rule
            else: name,inputs,output,cost,residuals,authority=rule.name,rule.inputs,rule.output,rule.cost,rule.residuals,rule.authority
            key=(name,tuple(inputs),output)
            if key not in rows or theory<rows[key]["introduced"]:
                rows[key]={"name":name,"inputs":list(inputs),"output":output,"cost":cost,"residuals":list(residuals),"authority":authority,"introduced":theory}
    return sorted(rows.values(),key=lambda r:(r["introduced"],r["name"],r["output"]))

def shape(record):
    if record["missing_types"]: return "abductive-hole"
    if record["residuals"]: return "residual-corrected"
    if len(record["calls_postorder"])<=1: return "direct"
    return "composite"

def build_records():
    out=[]
    for theory in THEORIES:
        search_path=ROOT/f"theory{theory}-search.json";search=json.loads(search_path.read_text());by_decision=decisions(theory)
        for candidate in search.get("retained_candidates",[]):
            cid=candidate["candidate_id"]; expression=" ".join(candidate.get("expression","").split());calls,leaves=expression_structure(expression);manual=by_decision.get(cid,{})
            row={"schema":"AtlasTrajectory/v2","theory":theory,"candidate_id":cid,"expression":expression,"calls_postorder":calls or candidate.get("rules",[]),"input_types":leaves,"output_type":candidate.get("output"),"missing_types":sorted(candidate.get("missing",[])),"residuals":sorted(candidate.get("residuals",[])),"cost":candidate.get("cost"),"search_authority":candidate.get("authority"),"manual_decision":manual.get("decision","unadjudicated"),"quality_label":quality(manual.get("decision")),"benchmark_hard_discharge":bool(manual.get("benchmark_hard_discharge",False)),"lineage_group":lineage(candidate.get("output")),"provenance":{"path":search_path.name,"source_digest":file_digest(search_path)}}
            row["construction_shape"]=shape(row);row["semantic_key"]=json.dumps([row["output_type"],row["calls_postorder"],row["input_types"],row["missing_types"],row["residuals"]],separators=(",",":"));out.append(row)
    multiplicity=Counter(r["semantic_key"] for r in out)
    for row in out: row["duplicate_multiplicity"]=multiplicity[row["semantic_key"]];row["sample_weight"]=1/row["duplicate_multiplicity"]
    return out

def steps(records,rules):
    by_name=defaultdict(list)
    for rule in rules: by_name[rule["name"]].append(rule)
    out=[]
    for record in records:
        available=set(record["input_types"]);valid=True
        for index,action in enumerate(record["calls_postorder"]):
            matches=by_name.get(action,[])
            if not matches: valid=False;break
            rule=next((r for r in matches if set(r["inputs"]).issubset(available)),matches[0]);missing=sorted(set(rule["inputs"])-available)
            out.append({"schema":"AtlasTrajectoryStep/v2","theory":record["theory"],"candidate_id":record["candidate_id"],"lineage_group":record["lineage_group"],"construction_shape":record["construction_shape"],"state":{"available_types":sorted(available),"target_type":record["output_type"],"declared_missing":record["missing_types"],"residual_count":len(record["residuals"]),"step_index":index},"action":action,"action_inputs":rule["inputs"],"action_output":rule["output"],"environment_missing":missing,"quality_label":record["quality_label"],"sample_weight":record["sample_weight"],"terminal":index==len(record["calls_postorder"])-1});available.add(rule["output"])
        record["trajectory_environment_valid"]=valid and not any(s["environment_missing"] for s in out if s["candidate_id"]==record["candidate_id"] and s["theory"]==record["theory"])
    return out

def build(write=False):
    rules=registry();records=build_records();step_rows=steps(records,rules);quality_counts=Counter(r["quality_label"] for r in records)
    result=seal({"schema":"Theory237-multiscale-trajectory-export-v1","source_theories":list(THEORIES),"records":records,"steps":step_rows,"rule_registry":rules,"statistics":{"records":len(records),"deduplicated":len({r["semantic_key"] for r in records}),"effective_sample_size":sum(r["sample_weight"] for r in records),"steps":len(step_rows),"rules":len(rules),"environment_valid":sum(r["trajectory_environment_valid"] for r in records),"quality":dict(quality_counts),"shapes":dict(Counter(r["construction_shape"] for r in records)),"lineages":dict(Counter(r["lineage_group"] for r in records))},"censoring_policy":"unreviewed, blocked, conditional, and proposal rows are censored states, never negative theorem labels","feature_firewall":["candidate IDs excluded","paths excluded","manual decisions excluded","checker outcomes excluded","semantic names isolated as ablation"],"automatic_promotions":0})
    checks={"nine_theories":list(THEORIES)==list(range(228,237)),"at_least_360_records":len(records)>=360,"rules_extended":len(rules)>368,"steps_nonempty":len(step_rows)>=len(records),"censored_retained":quality_counts["censored"]+quality_counts["censored-blocked"]>0,"all_decisions_present":all(r["manual_decision"]!="unadjudicated" for r in records),"no_hard_discharge":not any(r["benchmark_hard_discharge"] for r in records),"provenance_pinned":all(len(r["provenance"]["source_digest"])==64 for r in records),"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-trajectory-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory237-trajectories.json",result);write_json(ROOT/"theory237-trajectories-computation-panel.json",panel)
        with (ROOT/"theory237-trajectories.jsonl").open("w") as handle:
            for row in records: handle.write(json.dumps(row,sort_keys=True,separators=(",",":"))+"\n")
    return panel,result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],**result["statistics"]},indent=2));raise SystemExit(bool(panel["failures"]))
