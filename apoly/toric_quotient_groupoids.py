#!/usr/bin/env python3
"""Work 2157: explicit finite quotient-groupoid and stacky-fan checks."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import smith_factors

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2157-toric-quotient-groupoids/v1"
ARCHIVE="evidence/Toric-quotient-groupoids-v1.json"

G=(0,1); X=('0','+','-')
def sign_action(g,x):
    if g==0 or x=='0': return x
    return '-' if x=='+' else '+'
def trivial_action(g,x): return x
def groupoid(action):
    arrows=tuple((x,g,action(g,x)) for x in X for g in G)
    inertia=tuple((x,g) for x in X for g in G if action(g,x)==x)
    stabilizers={x:tuple(g for g in G if action(g,x)==x) for x in X}
    unseen=set(X); orbits=[]
    while unseen:
        x=sorted(unseen)[0]; orbit={action(g,x) for g in G}
        orbits.append(tuple(sorted(orbit))); unseen-=orbit
    return arrows,inertia,stabilizers,tuple(orbits)

def build(write=False):
    sa,si,ss,so=groupoid(sign_action); ta,ti,ts,to=groupoid(trivial_action)
    beta1=((2,),); beta2=((1,1),(1,-1))
    text=(ROOT/'toric-quotient-groupoid-carriers.md').read_text()
    checks={
      "rank_one_beta_has_Z2_cokernel":smith_factors(beta1)==(2,),
      "determinant_two_beta_has_1_2_Smith":smith_factors(beta2)==(1,2),
      "sign_groupoid_has_six_arrows":len(sa)==6,
      "sign_action_has_two_coarse_orbits":len(so)==2,
      "origin_stabilizer_order_two":len(ss['0'])==2,
      "nonzero_stabilizers_trivial":len(ss['+'])==len(ss['-'])==1,
      "sign_inertia_has_four_objects":len(si)==4,
      "trivial_action_same_group":len(ta)==len(sa),
      "trivial_action_three_coarse_orbits":len(to)==3,
      "trivial_action_stabilizer_two_everywhere":all(len(ts[x])==2 for x in X),
      "typed_quotient_packet_complete":all(x in text for x in ("Z_beta", "G_beta action", "coarse quotient", "inertia by stratum")),
      "index_to_inertia_requires_action":"only after the kernel action" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "stacky_fans":{"root_ray":beta1,"determinant_two_cone":beta2,
                     "smith":[smith_factors(beta1),smith_factors(beta2)]},
      "sign_action_groupoid":{"arrows":sa,"inertia":si,"stabilizers":ss,"orbits":so},
      "same_group_hostile":{"arrows":ta,"inertia":ti,"stabilizers":ts,"orbits":to},
      "authority":"two explicit toric quotient charts and finite action-groupoid shadow",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

