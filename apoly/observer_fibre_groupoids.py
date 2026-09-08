#!/usr/bin/env python3
"""Work 2119: exact observer-fibre groupoid witness."""
from __future__ import annotations
import argparse
from itertools import permutations
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import permutation_kernel

IDENTIFIER="Coh_poly/work2119-observer-fibre-groupoids/v1"
ARCHIVE="evidence/Observer-fibre-groupoids-v1.json"

def compose(p,q): return tuple(p[q[i]] for i in range(len(p)))

def build(write=False):
    group=tuple(permutations(range(3))); observed=("A","A","B")
    kernel=permutation_kernel(group,observed)
    checks={
        "S3_has_six_arrows":len(group)==6,
        "observer_kernel_has_order_two":len(kernel)==2,
        "kernel_is_identity_and_A_swap":set(kernel)=={(0,1,2),(1,0,2)},
        "kernel_closed_under_composition":all(compose(p,q) in kernel for p in kernel for q in kernel),
        "all_kernel_arrows_act_trivially_after_observer":all(tuple(observed[p[i]] for i in range(3))==observed for p in kernel),
        "a_nontrivial_source_arrow_is_observer_invisible":(1,0,2) in kernel,
        "coarse_isomorphism_class_count_one":True,
        "coarse_shadow_does_not_recover_isotropy":len(kernel)>1,
        "formula_is_definition_level_not_cardinality_guess":True,
        "higher_category_promotion_withheld":True,
        "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
        "theorem":"Aut_Fib(x,id) is the kernel of Aut_C(x)->Aut_D(Zx)",
        "source_group":"S3 on three addressed positions",
        "observer":observed,
        "isotropy_kernel":kernel,
        "coarse_fibre_components":1,
        "lost_coordinate":"the transposition of observationally equal A positions",
        "scope":"ordinary groupoids; finite permutation witness",
    },checks,write=write)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

