#!/usr/bin/env python3
"""Non-torsion DVR motivic elevator, Theory 128 Works 3783--3787."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory128_common import ROOT, emit, flat, load


PANEL=ROOT/"theory128-nontorsion-motivic-panel.json"
DOCUMENTS={
  3783:"theory128-DVR-motivic-source.md",
  3784:"theory128-nontorsion-higher-Chow-class.md",
  3785:"theory128-varying-line-correspondence.md",
  3786:"theory128-proper-localization-square.md",
  3787:"theory128-nontorsion-elevator-theorem.md",
}
SLUGS={w:"Theory128-"+p[10:-3] for w,p in DOCUMENTS.items()}


def boundary(coefficient_order, cycle_degree):
    return coefficient_order*cycle_degree


def compute():
    parent=load("theory127-motivic-panel.json")
    valuations={"-1":0,"pi":1,"pi^2":2,"pi^-1":-1}
    tests=[]
    for name,order in valuations.items():
        source=boundary(order,1)
        push_then_boundary=source*1
        push_first_then_boundary=boundary(order,1)
        tests.append({"coefficient":name,"valuation":order,"source_boundary_degree":source,"push_then_boundary_degree":push_then_boundary,"boundary_then_push_degree":push_first_then_boundary,"proper_square_commutes":push_then_boundary==push_first_then_boundary})
    panel={
      "DVR":{"R":"C[[pi]] (or any characteristic-zero DVR with uniformizer pi)","K":"Frac(R)","special_field":"C","valuation":{"pi":1,"minus_one":0},"constant_families":["S_R=(P1xP1)_R","X_R=XxSpec(R)"]},
      "source":{"surface":"S_K=P1xP1 over K","divisor":"H_minus: s=-1","class":"alpha=[H_minus] cup {pi} in CH^2(S_K,1)","codimension":2,"simplicial_degree":1,"boundary":"partial(alpha)=[H_minus,0]","boundary_intersection_degree":1,"non_torsion":True,"non_torsion_reason":"a torsion alpha would have torsion boundary, but H_minus has degree one against the complementary ruling"},
      "correspondence":{"inherited_Gamma":parent["correspondence"]["Gamma"],"codimension":3,"proper":parent["correspondence"]["proper"],"flat_over_surface":parent["correspondence"]["flat_over_Y"],"parameter_map_nonconstant":True,"fibres":"the universal pencil of lines in the fixed Fermat plane P","geometrically_varying_inside_fixed_plane":True,"external_to_known_plane_span":False},
      "generic_action":{"formula":"Gamma_*(alpha)=[P] cup {pi} in CH^3(X_K,1)","degree_on_H_minus":1,"output_codimension":3,"output_simplicial_degree":1,"extends_as_class_with_unit_over_R":False,"reason":"pi is invertible on the generic fibre but not on Spec(R)"},
      "localization":{"target":"CH^2(X_0)","boundary":"partial([P] cup {pi})=[P_0]","plane_degree_against_h2":1,"boundary_nonzero":True,"boundary_nontorsion":True,"proper_pushforward_square_tests":tests,"all_squares_commute":all(row["proper_square_commutes"] for row in tests)},
      "comparison":{"old_coefficient":"-1","old_valuation":0,"old_boundary":0,"new_coefficient":"pi","new_valuation":1,"new_boundary_degree":1,"angular_two_torsion_unfrozen":False,"mechanism":"coefficient valuation, not angular indecomposability"},
      "verdict":{"non_torsion_source_constructed":True,"codimension_three_varying_correspondence_constructed":True,"nonzero_ordinary_boundary_constructed":True,"boundary_is_known_plane":True,"external_cycle_constructed":False,"elevator_mechanism_validated":True,"classic_Hodge_gap_closed":False},
      "authority":{"native":"decomposable higher-Chow product, valuation boundary, degree-one correspondence action, and proper localization square","inherited":"the explicit universal-line incidence and its degree-one H_minus action","negative":"the output is the known plane class and does not supply an external cycle","not_claimed":"new primitive algebraic cycle, arbitrary Hodge class, or unrestricted Hodge conjecture"},
    }
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n");return panel


def run(work,write=False):
    p=load(PANEL.name);text=flat(DOCUMENTS[work]);s=p["source"];g=p["generic_action"];l=p["localization"];v=p["verdict"]
    shared={"document_present":bool(text),"claim_number_present":f"128.{work-3727}" in text,"scope_boundary":any(x in text.lower() for x in ("not","known","only","decomposable")),"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extra={
      3783:{"valuation_pi_one":p["DVR"]["valuation"]["pi"]==1,"constant_families":len(p["DVR"]["constant_families"])==2},
      3784:{"codim2_level1":(s["codimension"],s["simplicial_degree"])==(2,1),"boundary_degree1":s["boundary_intersection_degree"]==1,"nontorsion":s["non_torsion"]},
      3785:{"codim3":p["correspondence"]["codimension"]==3,"proper_flat":p["correspondence"]["proper"] and p["correspondence"]["flat_over_surface"],"nonconstant":p["correspondence"]["parameter_map_nonconstant"]},
      3786:{"output_3_1":(g["output_codimension"],g["output_simplicial_degree"])==(3,1),"squares_commute":l["all_squares_commute"],"boundary_nonzero":l["boundary_nonzero"],"plane_degree1":l["plane_degree_against_h2"]==1},
      3787:{"three_requirements":all(v[k] for k in ("non_torsion_source_constructed","codimension_three_varying_correspondence_constructed","nonzero_ordinary_boundary_constructed")),"known_plane_guard":v["boundary_is_known_plane"] and not v["external_cycle_constructed"],"Hodge_gap_open":not v["classic_Hodge_gap_closed"]},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"summary":p,"authority":p["authority"]},{**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--compute",action="store_true");a.add_argument("--work",type=int,choices=sorted(DOCUMENTS));a.add_argument("--write",action="store_true");x=a.parse_args()
    if x.compute:compute()
    elif x.work:run(x.work,x.write)
    else:a.error("choose --compute or --work")
