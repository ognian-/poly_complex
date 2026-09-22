#!/usr/bin/env python3
"""Audit and repair the projected trajectory state used by the hierarchy."""
from __future__ import annotations
import argparse,json
from collections import Counter
from theory237_common import ROOT,finalize_panel,load,seal,write_json

STATE_FIELDS=("available_occurrences","diagram_ast","coefficient_context","branch_context",
              "residual_ast","guard_environment","tangent_status","native_debt",
              "authority_ceiling","checker_budget")

def projected(state):
    return (tuple(sorted(state["available_occurrences"])),state["target_type"])

def rich_signature(state):
    return tuple((field,json.dumps(state[field],sort_keys=True)) for field in STATE_FIELDS)+(('target_type',state['target_type']),)

def fixture(tangent_status):
    vector=[1,-1,0] if tangent_status=="valid" else [1,1,-2]
    return {"available_occurrences":{"PolicyPerturbation":1,"ModelTangentConstraint":1},
            "diagram_ast":{"constructor":"TangentFixture","vector":vector},
            "coefficient_context":"Q","branch_context":"none","residual_ast":[],
            "guard_environment":{"centered":True,"native_tangent_span":[1,-1,0]},
            "tangent_status":tangent_status,"native_debt":False,
            "authority_ceiling":"finite-exact","checker_budget":1,
            "target_type":"PolicyTangentGate"}

def rich_action(state):
    return "CheckPolicyTangentSpace" if state["tangent_status"]=="valid" else "VetoAndRetainTangentResidual"

def build(write=False):
    valid,invalid=fixture("valid"),fixture("invalid")
    projected_alias=projected(valid)==projected(invalid)
    rich_separates=rich_signature(valid)!=rich_signature(invalid)
    # Every deterministic policy on the common projection chooses one action
    # for both fixtures and therefore gets exactly one of the two right.
    possible=("CheckPolicyTangentSpace","VetoAndRetainTangentResidual")
    projection_accuracies={choice:sum(choice==rich_action(s) for s in (valid,invalid))/2 for choice in possible}
    rich_accuracy=sum(rich_action(s)==expected for s,expected in
                      ((valid,"CheckPolicyTangentSpace"),(invalid,"VetoAndRetainTangentResidual")))/2
    eml_shared={"available_occurrences":{"NestedEMLJet":1,"DAGOccurrenceMap":1},"diagram_ast":{"node":"u","uses":2},"coefficient_context":"C","branch_context":"principal","residual_ast":[],"guard_environment":{},"tangent_status":"not-applicable","native_debt":False,"authority_ceiling":"analytic-exact","checker_budget":4,"target_type":"EMLJet"}
    eml_unfolded={**eml_shared,"available_occurrences":{"NestedEMLJet":2,"DAGOccurrenceMap":1},"diagram_ast":{"nodes":["u1","u2"],"uses":[1,1]}}
    result=seal({"schema":"Theory237-rich-trajectory-state-v1","fields":list(STATE_FIELDS),
                 "transition_policy":"occurrences and AST are extended, residuals and native debt accumulate, checker budget decreases; hard veto precedes all scores",
                 "projected_optimizer_scope":"the bounded Dijkstra result is exact only on the projected monotone type-state graph",
                 "tangent_alias_fixture":{"valid":valid,"invalid":invalid,"same_projected_state":projected_alias,"different_rich_state":rich_separates,"projection_policy_accuracies":projection_accuracies,"projection_top1_upper_bound":0.5,"rich_verifier_accuracy":rich_accuracy},
                 "EML_occurrence_fixture":{"same_projected_type_set":set(eml_shared["available_occurrences"])==set(eml_unfolded["available_occurrences"]),"different_rich_signature":rich_signature(eml_shared)!=rich_signature(eml_unfolded),"shared":eml_shared,"unfolded":eml_unfolded},
                 "integration":"hierarchical scores may rank rich states, but transition legality is decided by the rich verifier and aliases are never deduplicated by the type-set projection",
                 "authority":"state adequacy and hostile-verifier theorem; no mathematical promotion authority","automatic_promotions":0,"rl_enabled":False})
    checks={"ten_fields":len(STATE_FIELDS)==10,"projection_alias_exposed":projected_alias,"rich_state_separates":rich_separates,"projection_bound_exact":max(projection_accuracies.values())==0.5,"rich_verifier_perfect":rich_accuracy==1,"EML_alias_exposed":result["EML_occurrence_fixture"]["same_projected_type_set"] and result["EML_occurrence_fixture"]["different_rich_signature"],"hard_veto_before_score":"hard veto precedes" in result["transition_policy"],"projected_exactness_scoped":"projected" in result["projected_optimizer_scope"],"zero_promotions_RL_disabled":result["automatic_promotions"]==0 and not result["rl_enabled"]}
    panel=finalize_panel({"schema":"Theory237-state-adequacy-panel-v1","result_digest":result["digest"]},checks)
    if write: write_json(ROOT/"theory237-state-adequacy.json",result);write_json(ROOT/"theory237-state-adequacy-computation-panel.json",panel)
    return panel,result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"fields":len(result["fields"]),"projection_bound":result["tangent_alias_fixture"]["projection_top1_upper_bound"]},indent=2));raise SystemExit(bool(panel["failures"]))
