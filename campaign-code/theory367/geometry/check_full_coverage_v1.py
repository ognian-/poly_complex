"""Independently verify complete owner coverage and current frozen result references."""
from pathlib import Path
import json,sys,importlib.util
from hashlib import sha256
from datetime import datetime,timezone
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("scope_common",ROOT/"campaign-code/theory367/scope-design/common_v1.py")
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
coverage=json.loads((OWN/"full-coverage-applications-v2.json").read_bytes())
owner=c.read("campaign-code/theory367/scope-design/geometry-context-v1.json")
atlas=c.read("campaign-code/theory367/scope-design/assignment-view-v1.json")
cache={}
assert coverage["automatic_promotions"]==0
assert not coverage["authoritative"] and coverage["full_scope_closures"]==0
assert {r["parent"] for r in coverage["parents"]}==set(owner["primary_parents"])
assert {r["facet_id"] for r in coverage["facets"]}==set(owner["operative_facet_records"])
expected={(r["parent"],fid) for fid,m in owner["operative_facet_records"].items()
          for r in m["owner_receiver_interpretations"]}
actual={(r["parent"],r["facet_id"]) for r in coverage["receiver_facet_applications"]}
assert expected==actual and len(actual)==len(coverage["receiver_facet_applications"])==201
assert {r["candidate"] for r in coverage["candidates"]}==set(owner["pending_candidate_records"])
assert {r["request"] for r in coverage["auxiliary_tests_routes_actions"]}==set(owner["auxiliary_test_route_action_records"])
unique_refs={}
pins={}
for _,row in c.walk(coverage):
    if {"scope_key","json_pointer","canonical_sha256"}<=set(row):
        unique_refs[(row["scope_key"],row["json_pointer"],row["canonical_sha256"])]=row
    if {"path","sha256","bytes"}<=set(row):
        pins[row["path"]]=row
for r in unique_refs.values():
    c.resolve_ref(atlas["scopes"],r,cache)
for p,r in pins.items():
    c.verify_pin(r)
for r in coverage["receiver_facet_applications"]:
    full=c.resolve_ref(atlas["scopes"],r["entire_interpretation_ref"],cache)
    operand=c.resolve_ref(atlas["scopes"],r["entire_remaining_operand_ref"],cache)
    assert full["facet_id"]==r["facet_id"]
    assert full["current_remaining_operand"]==operand
    assert r["shared_result_argument"] and r["receiver_specific_application"]
    assert r["guard_rejection_or_residual"] and r["falsifier"] and r["reopening"]
    assert not r["parent_closed"] and r["automatic_promotions"]==0
assert sum(r["primary_owner"]=="geometry" for r in coverage["facets"])==38
for r in coverage["parents"]:
    assert r["full_parent_disposition"]=="pending"
for r in coverage["facets"]:
    history=atlas["facet_records"][r["facet_id"]]
    assert r["historical_variants_read"]==len(history["variants"])
    for v in history["variants"]:
        c.resolve_ref(atlas["scopes"],v["full_record"],cache)
def pin(p):
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),sha256=sha256(raw).hexdigest(),bytes=len(raw))
result=dict(schema="Theory367GeometryFullCoverageCheck-v1",status="PASS",
    completed_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,
    exact_counts=coverage["counts"],unique_current_metadata_refs_verified=len(unique_refs),
    current_file_pins_verified=len(pins),all201_receiver_interpretations_verified=True,
    all_full_historical_variants_verified=True,full_parent_closures=0,
    retained_nonprimary_shared_facets=8,authority="Exact metadata conservation and current mathematical-result binding; not a proof checker for the geometric theorems.",
    inputs=[pin(OWN/"full-coverage-applications-v2.json"),pin(Path(__file__))])
with (OWN/"full-coverage-check-receipt-v1.json").open("x") as f:
    json.dump(result,f,indent=2,sort_keys=True);f.write("\n")
print(json.dumps(dict(status="PASS",incidences=201,refs=len(unique_refs),pins=len(pins))))
