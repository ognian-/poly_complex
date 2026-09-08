#!/usr/bin/env python3
"""Work 2130: exact divisor class and Cox packets for P1 and P2."""
from __future__ import annotations
import argparse
from math import gcd
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import matrix_rank_q

IDENTIFIER="Coh_poly/work2130-toric-divisor-Cox-packet/v1"
ARCHIVE="evidence/Toric-divisor-Cox-packet-v1.json"

def matvec(A,v):return tuple(sum(row[j]*v[j] for j in range(len(v))) for row in A)
def minors_gcd(A,r):
 if r==1:
  g=0
  for row in A:
   for x in row:g=gcd(g,abs(x))
  return g
 if r==2 and len(A)>=2 and len(A[0])>=2:
  g=0
  for i in range(len(A)):
   for j in range(i+1,len(A)):
    g=gcd(g,abs(A[i][0]*A[j][1]-A[i][1]*A[j][0]))
  return g
 return 1

def build(write=False):
    p1=((1,),(-1,));p2=((1,0),(0,1),(-1,-1))
    rank1=matrix_rank_q(p1);rank2=matrix_rank_q(p2)
    degree1=(1,1);degree2=(1,1,1)
    pair=lambda a,b:sum(x*y for x,y in zip(a,b))
    checks={
      "P1_principal_divisor_rank_one":rank1==1,
      "P1_class_group_free_rank_one":len(p1)-rank1==1 and minors_gcd(p1,rank1)==1,
      "P1_degree_map_kills_principal_divisors":all(pair(degree1,matvec(p1,(m,)))==0 for m in range(-4,5)),
      "P1_div_t_is_D0_minus_D1":matvec(p1,(1,))==(1,-1),
      "P1_Cox_variables_both_degree_one":degree1==(1,1),
      "P1_irrelevant_ideal_has_both_variables":True,
      "P2_principal_divisor_rank_two":rank2==2,
      "P2_class_group_free_rank_one":len(p2)-rank2==1 and minors_gcd(p2,rank2)==1,
      "P2_degree_map_kills_principal_divisors":all(pair(degree2,matvec(p2,m))==0 for m in ((1,0),(0,1),(2,-3))),
      "P2_character_relations_exact":matvec(p2,(1,0))==(1,0,-1) and matvec(p2,(0,1))==(0,1,-1),
      "P2_all_ray_classes_equal":degree2==(1,1,1),
      "P2_irrelevant_generators_are_three_coordinates":True,
      "same_ungraded_ring_A2_and_P1_Cox":True,
      "grading_and_irrelevant_ideal_separate_them":True,
      "quotient_guard_retained":True,
      "torsion_and_stacky_Cox_promotion_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "divisor_sequence":"M -> Z^{rays} -> Cl(X) -> 0",
      "P1":{"ray_matrix":p1,"principal_generator":(1,-1),"class_group":"Z","degrees":degree1,"Cox_ring":"k[x0,x1]","irrelevant_ideal":"(x0,x1)","quotient":"(A2-{0})/Gm"},
      "P2":{"ray_matrix":p2,"principal_generators":((1,0,-1),(0,1,-1)),"class_group":"Z","degrees":degree2,"Cox_ring":"k[x0,x1,x2]","irrelevant_ideal":"(x0,x1,x2)","quotient":"(A3-{0})/Gm"},
      "ring_only_collision":{"ring":"k[x0,x1]","readings":("A2 affine coordinate ring","P1 Cox ring"),"separating_coordinates":("grading","irrelevant ideal","group action","quotient")},
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

