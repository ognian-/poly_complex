"""Engineering-only tests on tiny temporary Git fixtures; no old mathematics."""
from pathlib import Path
from tempfile import TemporaryDirectory
import ast
import contextlib
import importlib.util
import json
import subprocess
import sys
from hashlib import sha256

import continuation_v1 as engine
from read_inventory_v1 import Adapter


def fixture(root):
    def put(path, value, raw=False):
        target=root/path
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(value if raw else engine.canonical(value))
        return engine.pin(root,path)
    def ref(document,path,value):
        raw=engine.canonical(value).rstrip(b"\n")
        return dict(document=document,json_pointer=path,canonical_bytes=len(raw),
                    canonical_sha256=sha256(raw).hexdigest(),full_record_preserved=True)
    def commit(message):
        engine.git(root,"add",".")
        engine.git(root,"commit","-qm",message)
        return engine.git(root,"rev-parse","HEAD")
    engine.git(root,"init","-q")
    engine.git(root,"config","user.email","fixture@example.invalid")
    engine.git(root,"config","user.name","Engineering fixture")
    put("research-continuity-protocol.md",b"Fixture only.\n",True)
    goal=put("theory381-385-goal-v1.json",dict(status_at_freeze="active"))
    lifecycle=put("lifecycle.json",dict(completed_bindings=[dict(commitment_id="p",facet_id="done")],
        partial_completed_clauses=[dict(record_id="t381-new",existing_bindings=[dict(commitment_id="p",facet_id="f")],
             completed="new local input",remaining="latest exact missing map")],new_completed_scoped_clauses=1))
    view=put("view.json",dict(operative_pairs=[["p","f"]],completed_local_pairs=[["p","done"]],
        all_historical_pairs=[["p","f"],["p","done"]],local_lifecycle=lifecycle))
    ledger=put("discovery-frontier/commitments-v1.jsonl",b'{"fixture":true}\n',True)
    q=dict(commitment_id="p",lines=["hodge"],status="pending",question="literal question",
        completion_test="original test",next_action="original action",
        accepted_pending_source_actions_from_theory368=["literal source action"],
        current_facet_receiver_interpretations=[dict(facet_id=f,current_remaining_operand="old "+f,
            literal_registered_guards=["coefficient guard"]) for f in ["f","done"]])
    residual=put("residual.json",dict(residual_targets={"t381-new":dict(existing_bindings=[dict(commitment_id="p",facet_id="f")],
        literal_remaining_operand="latest exact missing map",parent_question_guards=[])}))
    scope=dict(questions=[q],carried_commitment_ids=["p"],must_attempt_commitment_ids=["p"],
        operative_binding_view=view,local_debt_lifecycle=lifecycle,opening_event_count=1,
        opening_prefix={k:ledger[k] for k in ("bytes","sha256")})
    # The old bundle's scope namespace remains the original frozen bytes.
    oldscope=put("old-scope.json",scope)
    parentref=ref("opening_scope","/questions/0",q)
    oldinv=put("old-inventory.json",dict(documents=dict(opening_scope=oldscope),
        incidences=[dict(commitment_id="p",facet_id=f,remaining_operand="original "+f,guards=["coefficient guard"])
                    for f in ["f","done"]]))
    cross=put("crosswalk.json",dict(crosswalk=[dict(commitment_id="p",primary_lane="geometry")]))
    assignments={lane:put(lane+".json",dict(assignment_crosswalk=cross))
                 for lane in ["analytic","geometry","integral-history"]}
    bundle=put("old-bundle.json",dict(inventory=oldinv,assignments=assignments))
    put("campaign-code/theory381/continuity-prep/bundle-pin-v1.json",bundle)
    portfolio=put("portfolio.json",dict(complete_assignment_bundle=bundle,tests=[dict(id="next-test",
        existing_bindings=[dict(commitment_id="p",facet_id="f")],declared_parent_question_refs=[parentref])]))
    scope.update(theory381_precise_existing_binding_residual_handoff=residual,
                 root_theory381_successor_test_portfolio=portfolio)
    scopepin=put("planning/after-theory381/scope-v1.json",scope)
    primary=put("primary.json",dict(rows=[dict(actual_new_receiver_pass="fixture actual pass")]))
    review=put("review.json",dict(qualification="fixture exact qualification"))
    coverage=put("coverage.json",dict(root_adjudicated=True,automatic_promotions=0,source_action_reviews=[],
        rows=[dict(commitment_id="p",facet_id="f",primary_binding_pass=dict(manifest=primary,json_pointer="/rows/0"),
            primary_facet_pass=dict(manifest=primary,json_pointer="/rows/0"),review_qualifications=[dict(manifest=review,json_pointer="")],
            current_residual="latest exact missing map",authoritative_application_qualification=["latest guard"])]))
    records=put("records.json",dict(records=[dict(id="t381-new")]))
    registry=put("registry.json",dict(services=[dict(id="one")]))
    publication=put("publication.json",dict(automatic_promotions=0,checked_service_registry=registry,
        total_checked_services=1,scoped_mathematical_records=1,records=records))
    work=put("work-20.md",b"Fixture work.\n",True)
    put("theory381-work-evidence-manifest-v1.json",dict(publication=publication,works=[work]))
    manifest=put("discovery-frontier/manifest-v10.json",dict(event_count=1,event_prefix=ledger,successor=scopepin))
    manual=put("manual.json",{})
    search=put("search.json",{})
    validation=put("validation.json",dict(status="PASS"))
    closure=put("closure.json",dict(status="fixture validated"))
    synthesis=commit("fixture synthesis")
    receipt=put("actual-clean-closure.json",dict(campaign=381,clean_tree=True,status_porcelain="",automatic_promotions=0,
        next_campaign_unopened=True,synthesis_commit=synthesis,complete_successor=scopepin,validation=validation,closure=closure))
    pointer=dict(active_campaign=381,active_campaign_status="actual-clean-closed",goal_complete=False,goal_scope_achieved=False,
        enclosing_five_campaign_goal=goal,actual_clean_closure=receipt,commitment_scope=scopepin,active_publication=publication,
        current_receiver_coverage=coverage,current_residual_handoff=residual,frontier_manifest=manifest,
        current_manual=manual,operational_search=search)
    put("research-frontier-current.json",pointer)
    commit("fixture documentary closure")
    return put,commit,pointer


def main():
    tests=[]
    def ok(name,value):
        if not value:raise AssertionError(name)
        tests.append(dict(name=name,status="PASS"))
    def refused(name,call):
        try:call()
        except (ValueError,KeyError,OSError,subprocess.CalledProcessError):
            ok(name,True)
        else:raise AssertionError("Did not refuse: "+name)
    with TemporaryDirectory(prefix="poly-continuation-selfcheck-") as temp:
        root=Path(temp)
        put,commit,pointer=fixture(root)
        draft=engine.inspect_predecessor(root,382)
        ok("clean actual predecessor accepted",draft["repository_commit"]==engine.git(root,"rev-parse","HEAD"))
        ok("counts derived from tiny fixture, not historic sentinels",draft["counts"]==dict(parents=1,facets=1,bindings=1,
            completed_inputs=1,contexts=2,source_actions=1,new_prior_scoped_clauses=1))
        ok("work/service/manifest derived",(draft["first_work_number"],draft["previous_checked_service_count"],
            draft["next_manifest_version"])==(21,1,11))
        ok("same goal stays active",draft["goal_complete"] is False and draft["enclosing_goal"]==pointer["enclosing_five_campaign_goal"])
        refused("nonconsecutive campaign",lambda:engine.inspect_predecessor(root,383))
        refused("outside five-campaign goal",lambda:engine.inspect_predecessor(root,386))
        put("untracked.txt",b"dirty",True)
        refused("dirty actual repository",lambda:engine.inspect_predecessor(root,382))
        (root/"untracked.txt").unlink()
        def pointer_case(name,key,value):
            changed=dict(pointer);changed[key]=value;put("research-frontier-current.json",changed)
            commit("hostile fixture pointer")
            refused(name,lambda:engine.inspect_predecessor(root,382))
            put("research-frontier-current.json",pointer);commit("restore fixture pointer")
        pointer_case("opened predecessor is not actual closure","active_campaign_status","opened")
        pointer_case("premature goal completion","goal_complete",True)
        pointer_case("missing actual receipt","actual_clean_closure",dict(path="missing.json",bytes=1,sha256="0"*64))
        put("discovery-frontier/commitments-v1.jsonl",b'{"fixture":true}\n{"extra":true}\n',True)
        commit("hostile extra ledger event")
        refused("ledger changed after closure",lambda:engine.inspect_predecessor(root,382))
        put("discovery-frontier/commitments-v1.jsonl",b'{"fixture":true}\n',True);commit("restore fixture ledger")
        original=(root/"coverage.json").read_bytes()
        bad=json.loads(original);bad["rows"][0]["review_qualifications"]=[]
        badpin=put("coverage.json",bad);badpointer=dict(pointer,current_receiver_coverage=badpin)
        put("research-frontier-current.json",badpointer);commit("hostile missing reviewed coverage")
        refused("unfinished binding lacks latest review",lambda:engine.inspect_predecessor(root,382))
        put("coverage.json",original,True);put("research-frontier-current.json",pointer);commit("restore fixture coverage")
        out=root/"campaign-code/theory382/continuity-prep"
        result=engine.prepare(root,382,out)
        ok("draft creation never opens campaign",result["status"]=="DRAFT-PREPARED-NOT-OPENED" and
            json.loads((root/"research-frontier-current.json").read_bytes())==pointer)
        ok("scope shared by pin, not copied",not any(p.stat().st_size>20000 for p in out.rglob("*") if p.is_file()))
        adapter=Adapter(out/"adapter-input-v1.json",root)
        current=adapter.binding_payload("p","f")
        ok("latest actual receiver pass exposed",current["latest_receiver"]["latest_primary_binding_pass"]["actual_new_receiver_pass"]=="fixture actual pass")
        ok("latest residual replaces no historical question",current["literal_historical_question"]=="literal question" and
            current["latest_receiver"]["latest_root_current_residual"]=="latest exact missing map")
        ok("latest authoritative qualifications retained",current["latest_receiver"]["latest_authoritative_application_qualification"]==["latest guard"])
        ok("one scoped input remains separate from one completed binding",len(adapter.completed_scoped_clause_payload())==
            len(adapter.completed_local_input_payload())==1)
        ok("literal source actions partition dynamically",len(adapter.compact_lane_payload("geometry")["source_actions"])==1)
        ok("successor tests use their original document namespace",adapter.successor_test_payload()[0][
            "historical_inner_reference_documents"]["opening_scope"]["path"]=="old-scope.json")
        ok("all loaded pins verify",adapter.verify()>10)
        refused("evidence tamper",lambda:(put("primary.json",dict(rows=[dict(wrong=True)])),
                 adapter.binding_payload("p","f")))
        refused("existing artifact cannot be overwritten",lambda:engine.write_new(out/"adapter-input-v1.json",{}))
        saved=engine.CAP
        engine.CAP=8
        refused("strict byte cap",lambda:engine.write_new(root/"too-big.json",dict(long="too long")))
        engine.CAP=saved
    for name in ("continuation_v1.py","read_inventory_v1.py","selfcheck_v1.py"):
        tree=ast.parse((engine.HERE/name).read_text())
        ok("AST "+name,isinstance(tree,ast.Module))
    return dict(schema="ContinuationEngineeringSelfcheck-v1",status="PASS",tests=tests,
        fixture="tiny temporary Git repository only",mathematical_claims=0,old_mathematics_replayed=0,
        campaigns_opened=0,ledger_mutations_in_mathematical_repository=0,automatic_promotions=0)


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))
