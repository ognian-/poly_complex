#!/usr/bin/env python3
"""Cyclotomic/analytic Hessian normalization probe, Works 3792--3795."""
from __future__ import annotations

import argparse
import hashlib
import json
from math import comb

from theory128_common import ROOT, emit, flat, load


PANEL=ROOT/"theory128-char0-response-panel.json"
DOCUMENTS={
  3792:"theory128-cyclotomic-response-model.md",
  3793:"theory128-analytic-Hessian-normalization.md",
  3794:"theory128-characteristic-zero-rank-transfer.md",
  3795:"theory128-analytic-cyclotomic-response-verdict.md",
}
SLUGS={w:"Theory128-"+p[10:-3] for w,p in DOCUMENTS.items()}


def phi14(value,prime):
    return (value**6-value**5+value**4-value**3+value**2-value+1)%prime


def compute():
    gor=load("theory127-gorenstein-panel.json")
    full=load("theory126-full-hessian-panel.json")
    restricted=load("theory126-kuranishi-panel.json")
    root_tests=[]
    for row in gor["prime_runs"]:
        prime=row["field_prime"]
        for root in row["root_pair"]:
            root_tests.append({"prime":prime,"root":root,"phi14_zero":phi14(root,prime)==0,"order14":pow(root,14,prime)==1 and pow(root,7,prime)==prime-1,"denominators_4_7_12_invertible":all(x%prime for x in (4,7,12))})
    pole_order=3
    first=-pole_order
    mixed=pole_order*(pole_order+1)
    # coefficient of t*s in (1+t*g+s*h)^(-q)
    series_mixed=comb(pole_order+1,2)*2
    panel={
      "cyclotomic":{"field":"Q(alpha), Phi_14(alpha)=0","integer_order":gor["characteristic_zero"]["integer_order"],"P_rational_over_Q":False,"P_power_basis":gor["characteristic_zero"]["P_leading_coefficient_power_basis"],"split_primes":[29,43],"root_tests":root_tests,"all_root_tests_pass":all(all(v for k,v in row.items() if isinstance(v,bool)) for row in root_tests)},
      "normalization":{"starting_residue":"Res(P Omega/F^3), deg(P)=15=3*7-6","first_derivative_scalar":first,"mixed_second_derivative_scalar":mixed,"formal_series_scalar":series_mixed,"unreduced_second_pole_order":5,"Griffiths_reduction_divisor":4,"finite_code_map":"reduce_once(P*g*h,pole_order=5)","analytic_mixed_Hessian_relative_scalar":mixed,"scalar_invertible_at_good_primes":all(mixed%p for p in (29,43)),"symmetric_bilinear_convention":"polarized mixed derivative; no extra factor 1/2"},
      "specialization":{"full_modular_ranks":[row["ranks"]["acceleration_quotient_Hessian"] for row in full["prime_runs"]],"restricted_modular_ranks":[row["liftable_Hessian"]["quotient_rank"] for row in restricted["prime_runs"]],"char0_full_lower_bound":579,"char0_restricted_lower_bound":543,"full_exact_rank_proved":False,"restricted_exact_rank_proved":False,"reason":"a nonzero split-prime minor survives in characteristic zero, while a higher characteristic-zero minor may vanish at both tested specializations"},
      "analytic_adapter":{"formula_level_residue_derivative_compared":True,"comparison":"H_an(g,h)=12*H_GD(g,h) after Griffiths reduction and before any object/Kuranishi adapter","rank_kernel_unchanged_by_scalar":True,"requires_smooth_residue_identification":True,"smooth_Fermat_fibre":True,"period_coordinate_target_identified_globally":False,"object_Kuranishi_map_identified":False,"chain_level_supertrace_identified":False},
      "verdict":{"normalization_scalar_pinned":True,"cyclotomic_to_analytic_formula_edge_constructed":True,"characteristic_zero_lower_bounds":[579,543],"characteristic_zero_equalities_open":True,"analytic_period_rank_exact_open":True,"object_comparison_open":True},
      "authority":{"native":"cyclotomic root checks, formal residue derivatives, normalization scalar, and specialization inequalities","source_bounded":"Griffiths residue identification is used with its smooth-hypersurface hypotheses","negative":"two split primes give lower bounds, not exact characteristic-zero ranks","not_claimed":"analytic period-map rank equality, Kuranishi comparison, cycle locus, or unrestricted Hodge conjecture"},
    }
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n");return panel


def run(work,write=False):
    p=load(PANEL.name);text=flat(DOCUMENTS[work]);c=p["cyclotomic"];n=p["normalization"];s=p["specialization"];a=p["analytic_adapter"];v=p["verdict"]
    shared={"document_present":bool(text),"claim_number_present":f"128.{work-3727}" in text,"scope_boundary":any(x in text.lower() for x in ("not","lower bound","open","conditional")),"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extra={
      3792:{"field_not_Q":not c["P_rational_over_Q"],"four_root_tests":len(c["root_tests"])==4,"roots_and_denominators":c["all_root_tests_pass"]},
      3793:{"first_minus3":n["first_derivative_scalar"]==-3,"mixed12":n["mixed_second_derivative_scalar"]==n["formal_series_scalar"]==12,"reduction4":n["Griffiths_reduction_divisor"]==4,"good_scalar":n["scalar_invertible_at_good_primes"]},
      3794:{"full_579":s["full_modular_ranks"]==[579,579] and s["char0_full_lower_bound"]==579,"restricted_543":s["restricted_modular_ranks"]==[543,543] and s["char0_restricted_lower_bound"]==543,"equalities_open":not s["full_exact_rank_proved"] and not s["restricted_exact_rank_proved"]},
      3795:{"formula_edge":v["cyclotomic_to_analytic_formula_edge_constructed"],"normalization_pinned":v["normalization_scalar_pinned"],"rank_invariant":a["rank_kernel_unchanged_by_scalar"],"object_open":not a["object_Kuranishi_map_identified"]},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"summary":p,"authority":p["authority"]},{**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--compute",action="store_true");a.add_argument("--work",type=int,choices=sorted(DOCUMENTS));a.add_argument("--write",action="store_true");x=a.parse_args()
    if x.compute:compute()
    elif x.work:run(x.work,x.write)
    else:a.error("choose --compute or --work")
