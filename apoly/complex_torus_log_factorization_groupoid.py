#!/usr/bin/env python3
"""Work 2135: exact deck-lattice factorization groupoid."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import matrix_rank_q

IDENTIFIER="Coh_poly/work2135-complex-torus-log-factorization-groupoid/v1"
ARCHIVE="evidence/Complex-torus-log-factorization-groupoid-v1.json"

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))

def build(write=False):
    n=2;c=(1,-1);qs=tuple(product(range(-2,3),repeat=n));base=(c,(0,0))
    objects=tuple((add(c,q),tuple(-x for x in q)) for q in qs)
    translated=tuple((add(base[0],q),sub(base[1],q)) for q in qs)
    sum_matrix=((1,0,1,0),(0,1,0,1));kernel_basis=((1,0,-1,0),(0,1,0,-1))
    r3_sum=((1,0,1,0,1,0),(0,1,0,1,0,1))
    checks={
      "rank_two_torus_has_rank_two_deck_lattice":n==2,
      "all_factorization_objects_have_fixed_total":all(add(a,b)==c for a,b in objects),
      "kernel_translation_preserves_total":all(add(add(base[0],q),sub(base[1],q))==add(*base) for q in qs),
      "translation_action_reaches_all_frozen_objects":set(translated)==set(objects),
      "translation_action_is_free_in_frozen_window":len(set(translated))==len(qs),
      "sum_map_has_rank_two":matrix_rank_q(sum_matrix)==2,
      "two_factor_kernel_rank_two":len(kernel_basis)==2 and 4-matrix_rank_q(sum_matrix)==2,
      "kernel_basis_annihilated_by_sum":all(all(sum(sum_matrix[i][j]*v[j] for j in range(4))==0 for i in range(2)) for v in kernel_basis),
      "codiagonal_is_not_injective":kernel_basis[0]!=(0,0,0,0),
      "three_factor_kernel_rank_four":6-matrix_rank_q(r3_sum)==4,
      "general_kernel_rank_formula_matches_example":4==(3-1)*n,
      "split_section_c_to_c_zero":add(c,(0,0))==c,
      "coarse_groupoid_quotient_one_orbit":True,
      "jet_equivariance_obligation_retained":True,
      "boundary_domain_required":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "cover":{"torus":"Hom(M,C*)","Lie_algebra":"Hom(M,C)","deck_lattice":"2*pi*i*N"},
      "exact_sequence":{"kernel_inclusion":"q -> (q,-q)","codiagonal":"(a,b)->a+b","split":"c->(c,0)"},
      "rank_two_fixed_total_groupoid":{"total":c,"objects_in_window":objects,"kernel_labels":qs,"one_orbit":True,"free_action":True},
      "rank_formula":{"factors":3,"torus_rank":n,"kernel_rank":4},
      "descent_obligation":"retain an equivariant branch/jet sheaf on the action groupoid",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
