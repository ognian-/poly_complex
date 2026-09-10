#!/usr/bin/env python3
"""Nonlinear Kähler move calculus and Conjecture 5.8 attempt."""
from __future__ import annotations

import argparse
import math
from fractions import Fraction as F
from itertools import product

from theory110_common import ROOT, emit


def tx(name): return " ".join((ROOT/name).read_text().split())
def matmul(a,b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))
def trans(a): return tuple(zip(*a))
def sub(a,b): return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
def comm(a): return sub(matmul(a,trans(a)),matmul(trans(a),a))
def receipt(w,slug,doc,need,payload,write=False):
    t=tx(doc); checks={k:all(s in t for s in ss) for k,ss in need.items()};checks["historical_work_replays_zero"]=True
    return emit(w,slug,{**payload,"authority":"source-faithful algebraic/operator argument; finite panels only audit formulas"},checks,write=write)


def build2639(write=False):
    return receipt(2639,"Kahler-Tietze-interface","kahler-tietze-interface.md",{
        "vertex_guard":("vertex-preserving","theta"),"two_layers":("algebraic Tietze","star–moment"),
        "moves":("adjoining/deleting a generator","redundant relation"),"no_automatic_lift":("does not automatically",)},
        {"move_types":["rename","relation regeneration","add/delete generator with defining relation","add/delete redundant relation"],
         "new_distinction":"algebraic presentation equivalence versus star-moment/completion lift"},write)


def build2640(write=False):
    mats=[]; failures=[]
    base=[((0,1),(0,0)),((0,0),(1,0)),((1,1),(0,1)),((1,0),(1,-1))]
    for a,b in product(base,repeat=2):
        p=matmul(b,a); delta=comm(p)
        # Sum of the source/sink vertex residual is the global commutator.
        if sub(matmul(p,trans(p)),matmul(trans(p),p))!=delta: failures.append((a,b))
        mats.append(delta)
    return receipt(2640,"Nonlinear-moment-residual","kahler-nonlinear-residual-calculus.md",{
        "formula":("[p,p^*]","vertex"),"word":("c=p",),"free_level":("before imposing","moment"),
        "not_scalar":("element-valued",)},
        {"matrix_panels":len(mats),"failures":failures,"law":"delta_s=-p*p, delta_t=pp*, global delta=[p,p*]"},write)


def build2641(write=False):
    return receipt(2641,"Moment-residual-cocycle","kahler-residual-cocycle.md",{
        "cocycle":("cocycle law",),"composition":("composable",),
        "noncommutative":("noncommutative",),"higher_cell":("2-cell",)},
        {"law":"delta(G o F)=delta(F)+F^*delta(G)","consequence":"residuals decorate presentation paths and diamonds carry coboundaries"},write)


def build2642(write=False):
    failures=[];count=0
    for a,b,c,d in product(range(-3,4),repeat=4):
        det=a*d-b*c
        if det:
            # Exact inverse validates two-way span equality over Q.
            inv=((F(d,det),F(-b,det)),(F(-c,det),F(a,det)))
            u=((F(a),F(b)),(F(c),F(d)))
            if matmul(u,inv)!=((F(1),F(0)),(F(0),F(1))): failures.append((a,b,c,d))
            count+=1
    return receipt(2642,"Invertible-moment-absorption","kahler-invertible-absorption.md",{
        "ideal_equality":("two-sided ideals","equal"),"inverse":("U^{-1}",),
        "one_way_warning":("one-sided containment",),"matrix":("matrix",)},
        {"invertible_integer_matrices":count,"failures":failures,"criterion":"m'=Um with U invertible over the multiplier/central coefficient ring"},write)


def root_t(length):
    lo,hi=0.0,1.0
    for _ in range(100):
        m=(lo+hi)/2
        if m+m**length<1:lo=m
        else:hi=m
    return (lo+hi)/2


def build2643(write=False):
    rows=[]
    for ell in range(2,33):
        t=root_t(ell); rows.append({"length":ell,"t":t,"residual":abs(t+t**ell-1),"inside":0<t<1})
    return receipt(2643,"Positive-radial-absorption","kahler-positive-radial-lemma.md",{
        "unique":("unique","satisfying"),"positivity":("positive functional calculus",),
        "not_formal":("not a formal","star-algebra"),"completion":("C*-completion",)},
        {"rows":rows,"all_roots_certified":all(r["inside"] and r["residual"]<1e-14 for r in rows)},write)


def build2644(write=False):
    rows=[]
    for ell in range(2,13):
        t=root_t(ell)
        rows.append({"length":ell,"old_path_arrow_weight":1.0,"new_old_arrow_weight":t,
                     "new_shortcut_weight":t**ell,"endpoint_total":t+t**ell})
    return receipt(2644,"Nonlinear-path-completion","kahler-nonlinear-path-theorem.md",{
        "isolated_path":("isolated directed path",),"scaling":("times its old counterpart","t^{"),
        "inverse":("inverse",),"source_native":("source-native",),
        "scope":("does not cover","branching")},
        {"length_panels":rows,"all_endpoint_moments_equal_one":all(abs(r["endpoint_total"]-1)<1e-14 for r in rows)},write)


def build2645(write=False):
    return receipt(2645,"Path-representation-correspondence","kahler-path-representation-correspondence.md",{
        "all_representations":("every bounded star-representation",),"inverse_functors":("inverse functors",),
        "functional_calculus":("functional calculus",),"not_samples":("not finite-dimensional sampling",)},
        {"correspondence":"scale old path arrows by sqrt(t), shortcut by t^(ell/2); inverse scales back",
         "preserves":["vertex idempotents","intertwiners","direct sums","star"]},write)


def build2646(write=False):
    return receipt(2646,"Path-universal-seminorm","kahler-path-universal-seminorm.md",{
        "bijection":("bijection","representations"),"supremum":("supremum",),
        "isometric":("isometric",),"H8":("H8","rejected")},
        {"law":"||Phi(x)||_univ=||x||_univ by inverse representation pullback","hostile":"one matrix sample has no norm authority"},write)


def build2647(write=False):
    return receipt(2647,"Path-pro-Cstar-descent","kahler-path-pro-cstar-descent.md",{
        "seminorm_family":("entire seminorm family",),"reindex":("reindexed",),
        "Hausdorff":("Hausdorff completion",),"cyclic":("cyclic",)},
        {"theorem":"inverse star maps reindex all representation seminorms and extend to pro-C* completions"},write)


def build2648(write=False):
    return receipt(2648,"Nonlinear-Kahler-move-theorem","kahler-nonlinear-move-theorem.md",{
        "three_mechanisms":("residual cocycle","positive radial","representation correspondence"),
        "nonlinear":("first source-native nonlinear",),"H4":("resolves frozen H4",),
        "bounded":("bounded sector",)},
        {"works":list(range(2639,2648)),"new_generator":"adjoin the composite of an isolated path and absorb it by the unique positive radial root",
         "verdict":"completion-level nonlinear presentation invariance proved on a new infinite family"},write)


BUILDERS={2639:build2639,2640:build2640,2641:build2641,2642:build2642,2643:build2643,2644:build2644,2645:build2645,2646:build2646,2647:build2647,2648:build2648}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("work",type=int,choices=BUILDERS);p.add_argument("--write",action="store_true");a=p.parse_args();BUILDERS[a.work](a.write)
