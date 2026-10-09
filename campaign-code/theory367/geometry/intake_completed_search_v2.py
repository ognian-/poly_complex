"""Read the completed98 owner raw Source branches after construction; never first origin."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import gzip,json
ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent
context=json.loads((ROOT/"campaign-code/theory367/scope-design/geometry-context-v1.json").read_bytes())
coverage=json.loads((OWN/"full-coverage-applications-v2.json").read_bytes())
view=json.loads((ROOT/"campaign-code/theory367/scope-design/assignment-view-v1.json").read_bytes())
previous=json.loads((OWN/"constructor-choice-v1.json").read_bytes())
preselection={r["path"] for r in previous["actual_preselection_parent_probe_receipts"]}
run=ROOT/"campaign-code/theory367/scope-design/runs/prospective-v1"
def pin(p):
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),sha256=sha256(raw).hexdigest(),bytes=len(raw))
def write(name,x):
    with (OWN/name).open("x") as f:
        json.dump(x,f,indent=2,sort_keys=True,ensure_ascii=False);f.write("\n")
    return pin(OWN/name)
feedback={}
for r in coverage["parents"]:feedback[("parent",r["parent"])]=r["substantive_new_pass"]
for r in coverage["facets"]:feedback[("facet",r["facet_id"])]=r["new_attempt"]+" "+r["exact_residual"]
for r in coverage["candidates"]:feedback[("candidate",r["candidate"])]=r["substantive_new_pass"]
requests=[("parent",s)for s in context["primary_parents"]]
requests += [("facet",s)for s in context["operative_facet_records"]]
requests += [("candidate",s)for s in context["pending_candidate_records"]]
for k in context["auxiliary_test_route_action_records"]:
    rec=view["auxiliary_requests"][k];requests.append((rec["kind"],rec["identity"]))
    match=next(r for r in coverage["auxiliary_tests_routes_actions"]if r["request"]==k)
    feedback[(rec["kind"],rec["identity"])]=match["substantive_new_pass"]
assert len(requests)==len(set(requests))==98
rows=[];unexpected=[]
for kind,identity in requests:
    base=run/"queries"/kind
    rawpath=base/(identity+".json.gz")
    receiptpath=base/(identity+".receipt.json")
    x=json.load(gzip.open(rawpath,"rt"))
    q=x.get("actual_query")or {}
    assert x["automatic_promotions"]==0 and x["native_checker_calls"]==0
    heads={}
    for key in ["current_manual_receiver_bindings","reviewed_receiver_mechanisms",
                "reviewed_external_source_candidates","interpretations",
                "reviewed_proposal_service","reviewed_roles"]:
        arm=q.get(key,{})
        if not isinstance(arm,dict):continue
        matches=arm.get("portfolio",arm.get("matches",[]))
        if isinstance(matches,list):
            heads[key]=dict(authority=arm.get("authority"),before_cap=arm.get("before_cap"),
                lost_to_cap=arm.get("lost_to_cap"),abstained=arm.get("abstained"),
                received=[dict(id=m.get("id",m.get("descriptor_id")),
                     executable=m.get("executable",m.get("semantic_executable")),
                     guards=m.get("guards",m.get("guard_debt",[])),
                     input_holes=m.get("input_holes"),scope_debt=m.get("scope_debt"))
                          for m in matches if isinstance(m,dict)])
    lit=q.get("literature_candidates",{})
    libraries=[]
    if isinstance(lit,dict):
        for lib in lit.get("libraries",[]):
            mechanisms=lib.get("mechanisms",{})
            matches=mechanisms.get("matches",[]) if isinstance(mechanisms,dict) else []
            libraries.append(dict(library=lib.get("library"),
                primary_matches=[dict(id=m.get("id",m.get("mechanism_id")),
                        paper=m.get("paper_id",m.get("arxiv_id")),
                        source_anchor_refs=m.get("anchors",[]))
                    for m in matches if isinstance(m,dict)]))
    if x["status"]!="PASS":unexpected.append(dict(kind=kind,identity=identity,status=x["status"],branch=x.get("branch")))
    rows.append(dict(kind=kind,identity=identity,status=x["status"],branch=x.get("branch"),
        raw_full_branch=pin(rawpath),actual_call_receipt=pin(receiptpath),
        exact_saved_question=q.get("question"),received_capped_portfolios=heads,
        primary_source_portfolio=libraries,
        source_context=x.get("full_context"),native_checker_calls=0,automatic_promotions=0,
        chronology="explicit preselection parent input" if str(receiptpath.relative_to(ROOT))in preselection else "completed subsequent breadth/feedback only; never preselection origin",
        receiver_local_feedback=feedback[(kind,identity)],
        feedback_conclusion="Retrieved proposals retain missing inputs and supply no new physical/native/target arrow. Referenced fresh mathematics advances the declared local operand or gives its exact guarded separator; no new constructor was selected from this late intake.",
        full_scope_completion_claimed=False))
runreceipt=json.loads((run/"receipt.json").read_bytes())
assert runreceipt["status"]=="PASS" and runreceipt["request_count"]==245
assert runreceipt["automatic_promotions"]==0 and not runreceipt["pending_request_ids"]
out=dict(schema="Theory367GeometryCompletedOwnerSourceIntake-v2",
    frozen_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,
    role="postconstruction exact saved-branch reader; fresh skeptic still required",
    source_run=pin(run/"receipt.json"),all245_status="PASS",owner_complete_requests=98,
    counts=dict(parent=15,facet=46,candidate=6,auxiliary=31),
    full_branch_reads=rows,non_PASS_branches=unexpected,
    prior_author_packet=pin(OWN/"advisory-packet-v1.json"),
    prior_coverage=pin(OWN/"full-coverage-applications-v2.json"),
    exact_parent_facet_incidences=201,
    constructor_first_origin_unchanged=True,new_constructor_selected=False,
    later_sources_as_producers=False,automatic_promotions_preserved=True,
    authority="actual saved Source-call/proposal feedback and receiver-local comparison; source retrieval itself is advisory")
intake=write("completed-owner-search-intake-v2.json",out)
final=write("advisory-packet-v2.json",dict(
    schema="Theory367GeometryFrozenAuthorAdvisory-v2",
    frozen_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,authoritative=False,
    author_role_status="complete; available for independent skeptic review",
    immutable_author_packet=pin(OWN/"advisory-packet-v1.json"),
    completed_current_search_addendum=intake,
    supersession_scope="Extends the prior author seal with all completed98 owner Source branches and all245 PASS run receipt. Proofs, constructors, first-origin chronology and scope outcomes are unchanged.",
    scope_counts=coverage["counts"],all201_receiver_facet_applications=True,
    all6candidate_CP1_9_P1_9_5actions_preserved=True,
    full_parent_closures=0,root_review_required=True,
    strongest_new_local_claims=["all-characteristic cubic4 all-cycle parity and exact Hermitian numerical lattice",
      "actual weighted60proper regular models, explicit ramified-DVR refinements and fullnearby",
      "three further literal unmarked genus2CH2maps",
      "actual329sixparameter unit-ideal extension-valued plane obstruction"],
    strongest_residuals=["physical integral/native/MHS Fermat maps",
        "literal329/octic/KS correspondences and target coefficients",
        "genus2localization/pairings/fullbasis","independent nonisotrivial logCY multi-Rees"],
    packet_pins=[pin(Path(__file__))]))
print(json.dumps(dict(status="SEALED",owner_source_reads=98,all245="PASS",packet=final,non_PASS=len(unexpected)),indent=2))
