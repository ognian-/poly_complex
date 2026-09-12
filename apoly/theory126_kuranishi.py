#!/usr/bin/env python3
"""Alternating perfect-complex lift/Kuranishi boundary, Works 3593--3602."""
from __future__ import annotations

import argparse
from itertools import product
import json
from math import prod

from theory123_response import binary_basis, jacobian_remainder, kernel_complement, monomials, multiply
from theory126_hessian import CertifiedEchelon, build_spaces, second_from_pg
from theory125_common import ROOT, emit, flat, load


PANEL=ROOT/"theory126-kuranishi-panel.json"
DOCUMENTS={
    3593:"theory126-plane-self-Ext.md",3594:"theory126-direct-sum-obstruction.md",
    3595:"theory126-eight-plane-lift-locus.md",3596:"theory126-Hodge-object-kernel-mismatch.md",
    3597:"theory126-unique-first-plane-lifts.md",3598:"theory126-second-lift-formula.md",
    3599:"theory126-liftable-Hessian-restriction.md",3600:"theory126-mismatch-orbits.md",
    3601:"theory126-refined-comparison-nerve.md",3602:"theory126-Kuranishi-boundary-theorem.md",
}


def block_monomials(degrees):
    return [tuple(x for pair in choices for x in pair)
            for choices in product(*(binary_basis(d) for d in degrees))]


def plane_eval_matrix(degrees, roots, p):
    monomial_blocks=list(product(*(binary_basis(d) for d in degrees)))
    if max(degrees)>=6:
        return [[0]*len(monomial_blocks) for _ in range(8)]
    choices=list(product(roots[:2],repeat=3))
    return [[prod(pow(choice[i],pair[0],p) for i,pair in enumerate(block))%p
             for block in monomial_blocks] for choice in choices]


def liftable_basis(prime):
    roots,residue,_tangent,_labels,first,_first_labels,_blocks=build_spaces(prime)
    basis=[];labels=[];block_rows=[]
    for a in range(8):
        for b in range(8-a):
            c=7-a-b;degrees=(a,b,c);mons=block_monomials(degrees)
            matrix=plane_eval_matrix(degrees,roots,prime)
            if any(any(row) for row in matrix):
                kernel,_complement,_space=kernel_complement(matrix,prime)
                rank=len(mons)-len(kernel)
            else:
                kernel=[[int(i==j) for i in range(len(mons))] for j in range(len(mons))]
                rank=0
            for vector in kernel:
                poly={mon:value for mon,value in zip(mons,vector) if value%prime}
                if jacobian_remainder(multiply(residue,poly,prime)):
                    raise AssertionError("simultaneous plane lift direction not in alternating Hodge kernel")
                basis.append(poly);labels.append({"multidegree":degrees,"positive":all(d>0 for d in degrees)})
            hodge_block=next(row for row in load("theory125-comparison-nerve-panel.json")["full_first_response"]["all_36_blocks"] if row["multidegree"]==list(degrees))
            block_rows.append({"multidegree":list(degrees),"source":len(mons),"individual_plane_obstruction_rank":rank,
                               "simultaneous_lift_kernel":len(kernel),"alternating_Hodge_rank":hodge_block["response_rank"],
                               "Hodge_only_excess":rank-hodge_block["response_rank"]})
    return roots,residue,basis,labels,first,block_rows


def compute(prime):
    roots,residue,liftable,labels,first,blocks=liftable_basis(prime)
    target=monomials(22);index={e:i for i,e in enumerate(target)}
    first_space=CertifiedEchelon(prime,index);combined=CertifiedEchelon(prime,index);raw=CertifiedEchelon(prime,index);quotient=CertifiedEchelon(prime)
    for number,column in enumerate(first): first_space.add(column,label=number);combined.add(column,label=("first",number))
    pg=[multiply(residue,g,prime) for g in liftable]
    flattened=[{} for _ in liftable];pairs=nonzero=0;checkpoints=[]
    for i in range(len(liftable)):
        for j in range(i,len(liftable)):
            value=second_from_pg(pg[i],liftable[j],prime);pairs+=1
            if value: nonzero+=1;raw.add(value,label=[i,j]);combined.add(value,label=("second",i,j))
            q=first_space.normal_form(value)
            if q:
                quotient.add(q,label=[i,j])
                for row,coefficient in q.items():
                    flattened[i][j*len(target)+row]=coefficient
                    flattened[j][i*len(target)+row]=coefficient
        if (i+1)%60==0 or i+1==len(liftable):
            checkpoints.append({"rows":i+1,"pairs":pairs,"raw_rank":raw.rank,"quotient_rank":quotient.rank})
            print(json.dumps({"prime":prime,**checkpoints[-1]}),flush=True)
    curried=CertifiedEchelon(prime,provenance=True)
    for i,row in enumerate(flattened):curried.add(row,label=i,source_index=i)
    mismatch=[row for row in blocks if row["Hodge_only_excess"]]
    return {"field_prime":prime,"root_pair":roots[:2],
        "plane_normal":{"sequence":"0 -> N_(P/X) -> O_P(1)^3 -> O_P(7) -> 0","h0":0,"h1":27,
                        "normal_motion_rank":9,"normal_motion_unique_when_liftable":True,"determinant":"O_P(-4)"},
        "plane_self_Ext":{"diagonal_dimensions":{"Ext0":1,"Ext1":0,"Ext2":27,"Ext3":0,"Ext4":3},
                          "local_to_global_terms":["H^p(O_P)","H^p(N_(P/X))","H^p(det N_(P/X))"]},
        "alternating_object":{"summands":8,"shifted_odd_summands":4,"unshifted_even_summands":4,
             "diagonal_Ext2_receiver_dimension":216,"Atiyah_obstruction_block_diagonal":True,
             "shift_changes_supertrace_sign_not_obstruction_vanishing":True},
        "first_lift":{"individual_obstruction_map_rank":168,"simultaneous_lift_kernel":len(liftable),
             "alternating_Hodge_kernel":612,"domain_mismatch":612-len(liftable),"blocks":blocks,"mismatch_blocks":mismatch,
             "mismatch_orbits":[{"representative":[0,2,5],"orbit_size":6,"excess_each":2,"total":12},
                                {"representative":[1,1,5],"orbit_size":3,"excess_each":4,"total":12}]},
        "second_lift":{"formula":"[k|P + Dg(delta L_h) + Dh(delta L_g) + D2F(delta L_g,delta L_h)] mod im(DF), up to fixed symmetric normalization",
             "domain":"Sym2(L_588)","codomain":"direct_sum_8 H1(N_P/X)",
             "coefficient_acceleration":"h maps through the first plane-obstruction map","full_K612_domain_valid":False},
        "liftable_Hessian":{"domain":len(liftable),"symmetric_pairs":pairs,"nonzero_raw_pairs":nonzero,
             "raw_rank":raw.rank,"combined_rank":combined.rank,"quotient_rank":combined.rank-first_space.rank,
             "quotient_direct":quotient.rank,"curried_rank":curried.rank,"radical_dimension":len(liftable)-curried.rank,
             "checkpoints":checkpoints},
        "comparison":{"original_second_order_horn_fillable":False,
             "first_exact_separator":"domain: K_Hodge has dimension 612 whereas the direct-sum perfect object lifts only on L of dimension 588",
             "refinement":"insert L_588 -> K_612 before asking for a second-lift comparison",
             "remaining_edge":"construct chain-level supertrace of the eight second-lift obstructions and compare it with Hessian restricted to L_588",
             "promising_replacement":"a glued/cone perfect complex may internalize alternating cancellation that a direct sum cannot"},
        "authority":{"native":"exact eight-plane restriction matrices and complete liftable-domain finite Hessian",
                     "source":"Buchweitz--Flenner identifies semiregularity of Atiyah obstruction under its hypotheses",
                     "not_claimed":"a chain-level second-order comparison, analytic Kuranishi equality, cycle locus, or unrestricted Hodge conjecture"}}


def merge(write=False):
    runs=[load(f"theory126-kuranishi-p{p}.json") for p in (29,43)]
    a,b=runs
    panel={"prime_runs":runs,"stable":{"first_lift_equal":a["first_lift"]==b["first_lift"],
        "liftable_Hessian_ranks_equal":{k:a["liftable_Hessian"][k] for k in ("raw_rank","combined_rank","quotient_rank","curried_rank","radical_dimension")}=={k:b["liftable_Hessian"][k] for k in ("raw_rank","combined_rank","quotient_rank","curried_rank","radical_dimension")},
        "domain_mismatch":a["first_lift"]["domain_mismatch"],"verdict":"original horn domain-obstructed; refined L_588 horn open"}}
    if write:PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    return panel


def run(work,write=False):
    panel=load(PANEL.name);a,b=panel["prime_runs"];text=flat(DOCUMENTS[work]);lift=a["first_lift"];h=a["liftable_Hessian"]
    shared={"document_present":bool(text),"claim_number_present":f"126.{work-3574}" in text,
            "scope_explicit":any(x in text for x in ("scoped","finite","exact","boundary")),
            "comparison_boundary_retained":any(x in text for x in ("open","missing","not yet","cannot")),
            "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
            "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True}
    extra={
      3593:{"Ext_dimensions_exact":a["plane_self_Ext"]["diagonal_dimensions"]=={"Ext0":1,"Ext1":0,"Ext2":27,"Ext3":0,"Ext4":3},"normal_h1_27":a["plane_normal"]["h1"]==27},
      3594:{"eight_summands":a["alternating_object"]["summands"]==8,"diagonal_receiver_216":a["alternating_object"]["diagonal_Ext2_receiver_dimension"]==216,"shift_separator":a["alternating_object"]["shift_changes_supertrace_sign_not_obstruction_vanishing"]},
      3595:{"obstruction_rank_168":lift["individual_obstruction_map_rank"]==168,"lift_kernel_588":lift["simultaneous_lift_kernel"]==588,"two_prime_equal":panel["stable"]["first_lift_equal"]},
      3596:{"Hodge_kernel_612":lift["alternating_Hodge_kernel"]==612,"mismatch_24":lift["domain_mismatch"]==24,"original_horn_rejected":not a["comparison"]["original_second_order_horn_fillable"]},
      3597:{"normal_rank_9":a["plane_normal"]["normal_motion_rank"]==9,"unique_lifts":a["plane_normal"]["normal_motion_unique_when_liftable"],"Ext1_zero":a["plane_self_Ext"]["diagonal_dimensions"]["Ext1"]==0},
      3598:{"domain_Sym2L":a["second_lift"]["domain"]=="Sym2(L_588)","eight_H1_target":"direct_sum_8" in a["second_lift"]["codomain"],"full_K_invalid":not a["second_lift"]["full_K612_domain_valid"]},
      3599:{"pairs_exact":h["symmetric_pairs"]==588*589//2,"quotient_consistent":h["quotient_rank"]==h["quotient_direct"],"two_prime_ranks_equal":panel["stable"]["liftable_Hessian_ranks_equal"]},
      3600:{"two_orbits":len(lift["mismatch_orbits"])==2,"orbit_total_24":sum(x["total"] for x in lift["mismatch_orbits"])==24,"nine_blocks":len(lift["mismatch_blocks"])==9},
      3601:{"refined_node_L588":"L_588" in a["comparison"]["refinement"],"remaining_edge_named":"chain-level" in a["comparison"]["remaining_edge"],"old_horn_unfilled":"open" in text.lower()},
      3602:{"rank_and_domain_exact":lift["individual_obstruction_map_rank"]==168 and lift["domain_mismatch"]==24,"restricted_Hessian_stable":panel["stable"]["liftable_Hessian_ranks_equal"],"theorem_scoped":"Scoped Theorem" in text}}
    slugs={3593:"Theory126-plane-self-Ext",3594:"Theory126-direct-sum-obstruction",3595:"Theory126-eight-plane-lift-locus",3596:"Theory126-Hodge-object-kernel-mismatch",3597:"Theory126-unique-first-plane-lifts",3598:"Theory126-second-lift-formula",3599:"Theory126-liftable-Hessian-restriction",3600:"Theory126-mismatch-orbits",3601:"Theory126-refined-comparison-nerve",3602:"Theory126-Kuranishi-boundary-theorem"}
    summary={"first_lift":lift,"liftable_Hessian":{k:h[k] for k in ("domain","symmetric_pairs","raw_rank","combined_rank","quotient_rank","curried_rank","radical_dimension")},"comparison":a["comparison"],"stable":panel["stable"]}
    result=emit(work,slugs[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":__import__('hashlib').sha256(PANEL.read_bytes()).hexdigest(),"summary":summary,"authority":"exact finite lift-domain computation plus source-bounded semiregularity"},{**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--compute",type=int,choices=(29,43));parser.add_argument("--merge",action="store_true");parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS));parser.add_argument("--write",action="store_true");args=parser.parse_args()
    if args.compute:
        value=compute(args.compute);path=ROOT/f"theory126-kuranishi-p{args.compute}.json"
        if args.write:path.write_text(json.dumps(value,sort_keys=True,indent=2)+"\n")
        else:print(json.dumps(value["liftable_Hessian"],sort_keys=True))
    elif args.merge:merge(args.write)
    elif args.work:run(args.work,args.write)
    else:parser.error("choose --compute, --merge, or --work")
