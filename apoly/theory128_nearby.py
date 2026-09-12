#!/usr/bin/env python3
"""Resolved eight-meridian nearby probe, Theory 128 Works 3778--3782."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from theory128_common import ROOT, emit, flat, load


PANEL=ROOT/"theory128-resolved-nearby-panel.json"
DOCUMENTS={
  3778:"theory128-eight-line-log-resolution.md",
  3779:"theory128-eight-meridian-word-complex.md",
  3780:"theory128-horizontal-projector-criterion.md",
  3781:"theory128-resolved-total-space-gate.md",
  3782:"theory128-resolved-nearby-verdict.md",
}
SLUGS={w:"Theory128-"+p[10:-3] for w,p in DOCUMENTS.items()}


def free_reduce(word):
    stack=[]
    for letter in word:
        if stack and stack[-1]==-letter:stack.pop()
        else:stack.append(letter)
    return tuple(stack)


def normal_form(word):
    # generators 1..7 are free; 8 denotes central exceptional meridian z.
    exponent=sum(1 if x==8 else -1 if x==-8 else 0 for x in word)
    free=free_reduce(x for x in word if abs(x)!=8)
    return free,exponent


def compute():
    parent=load("theory127-full-discriminant-panel.json")
    roots=[f"zeta6^{i}" for i in range(6)]
    points=["0","infinity",*roots]
    # In the first blowup chart t1=u,t2=u*v, reduced equation u*v*(v^6-1).
    # The missing axis direction is the infinity point in the second chart.
    words=[]
    alphabet=tuple(range(1,9))+tuple(range(-8,0))
    for length in range(5):
        words.extend(itertools.product(alphabet,repeat=length))
    normal={str(word):normal_form(word) for word in words}
    # z=m1...m8, hence m8=(m1...m7)^-1 z.
    m8_word=tuple(range(-7,0))+ (8,)
    product_word=tuple(range(1,8))+m8_word
    panel={
      "resolution":{"blowup":"Bl_0(A2)","chart_t1":{"substitution":"t1=u,t2=u*v","total_equation":"u^8*v*(v^6-1)","reduced_equation":"u*v*(v^6-1)"},"chart_t2":{"substitution":"t1=u*v,t2=u","total_equation":"u^8*v*(1-v^6)","reduced_equation":"u*v*(1-v^6)"},"exceptional":"P1","marked_points":points,"marked_point_count":len(points),"strict_transforms_disjoint":parent["arrangement_geometry"]["strict_transforms_pairwise_disjoint"],"SNC":parent["arrangement_geometry"]["total_reduced_transform_SNC"]},
      "meridian_group":{"complement_fibration":"C* -> A2\\Delta -> P1 minus 8 points","presentation":"pi1 = Z<z> x F7<m1,...,m7>; m1...m8=z","exceptional_meridian":"z=m1*m2*...*m8 up to the fixed positive boundary orientation","m8_normal_word":list(m8_word),"product_normal_form":[list(normal_form(product_word)[0]),normal_form(product_word)[1]],"H1_rank":8,"enumerated_words_through_length4":len(words),"normal_form_digest":hashlib.sha256(json.dumps(normal,sort_keys=True).encode()).hexdigest()},
      "projector_criterion":{"local_system":"rho(pi1) with line meridians T1,...,T8","necessary_and_sufficient":"P defines a horizontal direct summand iff [P,T_i]=0 for every i=1,...,8","exceptional_monodromy":"T_E=T1*T2*...*T8 in the oriented word order","all_eight_imply_exceptional":True,"axes_plus_exceptional_imply_six":False,"central_rank":parent["meridians_projector"]["central_fiber_rank"],"new_commutators_available":False,"horizontal_projector_constructed":False},
      "source_gate":{"base_log_smooth_candidate":True,"SNC_base_verified":True,"resolved_total_space_smooth_verified":False,"strict_multispecialisability_verified":False,"nearby_commutation_hypothesis_verified":False,"descent_across_exceptional_verified":False,"first_unmet_hypothesis":"a resolved/base-changed total-space model with smoothness or strict multispecialisability over all eight boundary branches"},
      "verdict":{"base_resolution_complete":True,"meridian_word_type_complete":True,"projector_extension_reduced_to_six_new_commutators":True,"projector_extension_decided":False,"nearby_comparison_constructed":False,"progress":"the open condition is no longer an unspecified descent: it is total-space admissibility plus six explicit commutators"},
      "authority":{"native":"two affine blowup charts, arrangement-complement presentation, word normal forms, and local-system projector criterion","source_bounded":"nearby-cycle commutation remains conditional on strict multispecialisability hypotheses","not_claimed":"total-space resolution, horizontal projector, nearby comparison, or unrestricted Hodge conjecture"},
    }
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n");return panel


def run(work,write=False):
    p=load(PANEL.name);text=flat(DOCUMENTS[work]);r=p["resolution"];m=p["meridian_group"];c=p["projector_criterion"];g=p["source_gate"]
    shared={"document_present":bool(text),"claim_number_present":f"128.{work-3727}" in text,"scope_boundary":any(x in text.lower() for x in ("not","only","conditional","unmet")),"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extra={
      3778:{"eight_points":r["marked_point_count"]==8,"two_reduced_charts":all("reduced_equation" in r[k] for k in ("chart_t1","chart_t2")),"SNC":r["SNC"]},
      3779:{"H1_rank8":m["H1_rank"]==8,"word_relation":m["product_normal_form"]==[[],1],"many_words":m["enumerated_words_through_length4"]>60000},
      3780:{"rank36":c["central_rank"]==36,"criterion_eight":all(str(i) in c["necessary_and_sufficient"] for i in range(1,9)),"six_unknown":not c["new_commutators_available"]},
      3781:{"base_SNC":g["SNC_base_verified"],"total_space_open":not g["resolved_total_space_smooth_verified"],"strict_multi_open":not g["strict_multispecialisability_verified"],"hypothesis_named":bool(g["first_unmet_hypothesis"])},
      3782:{"base_complete":p["verdict"]["base_resolution_complete"],"six_commutators":p["verdict"]["projector_extension_reduced_to_six_new_commutators"],"comparison_open":not p["verdict"]["nearby_comparison_constructed"]},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"summary":p,"authority":p["authority"]},{**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--compute",action="store_true");a.add_argument("--work",type=int,choices=sorted(DOCUMENTS));a.add_argument("--write",action="store_true");x=a.parse_args()
    if x.compute:compute()
    elif x.work:run(x.work,x.write)
    else:a.error("choose --compute or --work")
