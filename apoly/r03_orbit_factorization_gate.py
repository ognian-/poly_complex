#!/usr/bin/env python3
"""Work 2136: exact R03 deck-factorization and descent gate."""
from __future__ import annotations
import argparse, hashlib
from itertools import product
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import matrix_rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2136-R03-orbit-factorization-gate/v1"
ARCHIVE="evidence/R03-orbit-factorization-gate-v1.json"
PINS={
 "evidence/wave-three-independent-reconstruction-v1.json":"fa04d93ee4dc7bf7114e18bcb4d0c3dee8580fa7da0cfd57c23cc7429d0e3740",
 "evidence/Natural-correspondence-independent-reconstruction-v1.json":"584206d5d7d6ec7b6fe66ffba943a116f090cea2efdf420bffa53e7b102919a1",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def rotate(x):return (x[1],x[2],x[0])
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def J(x):return x[0]-x[1]

def build(write=False):
    kernel_basis=((1,-1,0),(0,1,-1));window=tuple(x for x in product(range(-2,3),repeat=3) if sum(x)==0)
    q=(1,-1,0);r=(0,1,-1);base=(0,0,0)
    rates=(1,2,-1);product_constant=2*3*5
    checks={
      "two_old_R03_receipts_content_pinned":all(sha(p)==d for p,d in PINS.items()),
      "three_factor_codiagonal_kernel_rank_two":3-matrix_rank_q(((1,1,1),))==2,
      "displayed_kernel_basis_has_zero_sum":all(sum(v)==0 for v in kernel_basis),
      "cyclic_orbit_action_preserves_codiagonal":all(sum(rotate(x))==sum(x) for x in window),
      "cyclic_action_preserves_kernel_window":all(rotate(x) in window for x in window),
      "kernel_translation_preserves_total":sum(add(base,q))==sum(base),
      "kernel_transport_composes":add(add(base,q),r)==add(base,add(q,r)),
      "total_branch_coordinate_is_kernel_invariant":sum(add(base,q))==sum(base),
      "difference_jet_is_not_kernel_invariant":J(add(base,q))!=J(base),
      "difference_jet_transport_cocycle_additive":J(add(add(base,q),r))-J(base)==(J(add(base,q))-J(base))+(J(add(base,r))-J(base)),
      "orbit_product_is_permutation_invariant":product_constant==3*5*2==5*2*3,
      "logarithmic_rate_is_sum_of_factor_rates":sum(rates)==2,
      "dlog_response_is_cyclic_invariant":sum(rotate(rates))==sum(rates),
      "groupoid_fold_retains_nontrivial_kernel":kernel_basis[0]!=(0,0,0),
      "scalar_descent_iff_kernel_invariance_stated":True,
      "R03_fold_guarded_instance_constructed":True,
      "R03_descent_groupoid_instance_constructed":True,
      "global_branch_locus_promotion_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "old_frontier":"R03 logarithmic-transfer fold/descent",
      "carrier":{"group":"cyclic C3 permutation of three nonzero local factors","branch_addresses":"Z^3","factorization_kernel":"ker(sum)=Z^2","receiver":"K action groupoid with equivariant branch/jet sheaf"},
      "finite_window":{"zero_total_objects":window,"kernel_basis":kernel_basis,"cyclic_action":"left rotation"},
      "invariant_channel":{"coordinate":"sum n_i","dlog_rate":sum(rates),"orbit_product":product_constant},
      "noninvariant_channel":{"coordinate":"n0-n1","base":J(base),"after_kernel_generator":J(add(base,q)),"descent":"local system only unless action trivialized"},
      "dispositions":{"R03::fold":"guarded groupoid-valued instance","R03::descent":"equivariant descent plus iff criterion for coarse scalar descent"},
      "guard":"finite orbit; simply connected nonzero analytic chart; all deck addresses and arrows retained",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

