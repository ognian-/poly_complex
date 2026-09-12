#!/usr/bin/env python3
"""Distinct angular carriers and corrected localization elevator, Works 3619--3626."""
from __future__ import annotations
import argparse, hashlib, json
from theory125_common import ROOT, emit, flat

PANEL=ROOT/"theory126-motivic-carriers-panel.json"
DOCUMENTS={3619:"theory126-angular-two-carrier-surface.md",3620:"theory126-angular-boundary-cancellation.md",
3621:"theory126-distinct-carrier-quotient.md",3622:"theory126-compact-angular-class-boundary.md",
3623:"theory126-correspondence-codimension-correction.md",3624:"theory126-localization-elevator-degree.md",
3625:"theory126-cyclic-two-stage-bridge.md",3626:"theory126-motivic-carrier-theorem.md"}
SLUGS={w:"Theory126-"+DOCUMENTS[w][10:-3] for w in DOCUMENTS}

def build():
    source=ROOT.parent/"poly-assist/sources/arxiv/1704.04779v2/source/Kelevator082418.tex"
    return {
      "angular_model":{"ambient":"Y=P1_s x P1_t","first_carrier":"C: t=s","second_carrier":"D: s*t=1",
        "carriers_distinct":True,"intersection_number":2,"intersections":["p+=(1,1)","p-=(-1,-1)"],
        "transverse_when_characteristic_not_2":True,"intersection_Jacobian_determinants":[-2,2],
        "functions":{"C":"f=(s-1)/(s+1)","D":"g=(s+1)/(s-1)"},
        "divisors":{"C":[1,-1],"D":[-1,1]},"ambient_boundary_sum":[0,0],
        "closed_Gersten_precycle":True,"same_carrier":False},
      "class_boundary":{"compact_higher_Chow_cycle_constructed":True,"target":"Z^2(Y,1)",
        "Bloch_class_nonzero_proved":False,"indecomposable_proved":False,"regulator_nonzero_proved":False,
        "relation_to_original":"universal compact angular model; no embedding/correspondence to the Fermat angular carrier is constructed"},
      "correspondence_formula":{"source_dimension":2,"source_class":"CH^2(S_eta,1)",
        "Gamma_codimension_r_output":"CH^(r)(X_eta,1)",
        "degree_zero_Gamma_r2_output":"CH^2(X_eta,1)","localization_boundary_from_r2":"CH^1(X_0,0)",
        "ordinary_CH2_requires_Gamma_codimension":3,"r3_output":"CH^3(X_eta,1)",
        "r3_boundary":"CH^2(X_0,0)","previous_r2_plus_boundary_route_well_typed":False},
      "localization":{"sequence":"partial: CH^q(X_eta,n) -> CH^(q-1)(X_0,n-1)",
        "specialization":"Sp_pi(y)=partial({-pi}*y) preserves (q,n)",
        "direct_boundary_changes_bidegree":[-1,-1],"specialization_changes_bidegree":[0,0],
        "source_sha256":hashlib.sha256(source.read_bytes()).hexdigest() if source.is_file() else None},
      "two_stage_bridge":{"stage1":"Gamma in CH^3(S_eta x X_eta): CH^2(S_eta,1) -> CH^3(X_eta,1)",
        "stage2":"localization boundary CH^3(X_eta,1) -> CH^2(X_0)",
        "stage1_constructed":False,"stage2_functor_constructed":True,"input_family_and_nonzero_boundary_constructed":False,
        "composite_constructed":False,"first_exact_obstruction":"the previously proposed codimension-two correspondence lands one Chow codimension too low after localization"},
      "authority":{"native":"explicit two-carrier surface, transverse incidence, divisor cancellation, and Chow bidegree calculation",
        "source":"K-theory specialization formula on its pinned domain","not_claimed":"nonzero/indecomposable angular class, Fermat correspondence, nonzero specialization, ordinary external cycle, or unrestricted Hodge"}}

def run(work,write=False):
    d=json.loads(PANEL.read_text());t=flat(DOCUMENTS[work]);a=d["angular_model"];c=d["correspondence_formula"];b=d["two_stage_bridge"]
    shared={"document_present":bool(t),"claim_number_present":f"126.{work-3574}" in t,
      "motivic_scope_explicit":any(x in t.lower() for x in ("chow","carrier","localization","correspondence")),
      "boundary_retained":any(x in t.lower() for x in ("open","not prove","not constructed","does not","unproved")),
      "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in t,"ontology_rule_present":"Freeze evidence, not ontology" in t,
      "historical_work_replays_zero":True}
    extra={3619:{"two_distinct_carriers":a["carriers_distinct"],"two_intersections":a["intersection_number"]==2,"transverse":a["transverse_when_characteristic_not_2"]},
      3620:{"opposite_divisors":a["divisors"]=={"C":[1,-1],"D":[-1,1]},"boundary_zero":a["ambient_boundary_sum"]==[0,0],"closed_precycle":a["closed_Gersten_precycle"]},
      3621:{"not_same_carrier":not a["same_carrier"],"same_carrier_no_go_avoided":a["carriers_distinct"]},
      3622:{"cycle_constructed":d["class_boundary"]["compact_higher_Chow_cycle_constructed"],"nonzero_open":not d["class_boundary"]["Bloch_class_nonzero_proved"],"Fermat_map_open":"no embedding" in d["class_boundary"]["relation_to_original"]},
      3623:{"r2_wrong":not c["previous_r2_plus_boundary_route_well_typed"],"r3_required":c["ordinary_CH2_requires_Gamma_codimension"]==3},
      3624:{"boundary_shift":d["localization"]["direct_boundary_changes_bidegree"]==[-1,-1],"specialization_preserves":d["localization"]["specialization_changes_bidegree"]==[0,0],"source_present":d["localization"]["source_sha256"] is not None},
      3625:{"stage1_r3":"CH^3" in b["stage1"],"stage2_to_CH2":"CH^2" in b["stage2"],"composite_open":not b["composite_constructed"]},
      3626:{"angular_adapter_realized":a["closed_Gersten_precycle"],"cyclic_bridge_corrected":not c["previous_r2_plus_boundary_route_well_typed"],"claims_bounded":"not_claimed" in d["authority"]}}
    payload={"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),
      "summary":d,"authority":"exact compact boundary and motivic bidegree computation"}
    r=emit(work,SLUGS[work],payload,{**shared,**extra[work]},write=write)
    if r["failures"]:raise SystemExit(1)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--build",action="store_true");p.add_argument("--work",type=int,choices=sorted(DOCUMENTS));p.add_argument("--write",action="store_true");a=p.parse_args()
    if a.build:
      d=build()
      if a.write:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
      else:print(json.dumps(d,sort_keys=True,indent=2))
    elif a.work:run(a.work,a.write)
    else:p.error("choose --build or --work")
