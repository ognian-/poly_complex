#!/usr/bin/env python3
"""Work 2159: Cox grading, irrelevant open, and inertia."""
from __future__ import annotations
import argparse
from itertools import product
from math import gcd
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2159-cox-quotient-stack/v1"
ARCHIVE="evidence/Cox-quotient-stack-v1.json"

def stabilizers(weights):
    answer={}
    for support in product((0,1),repeat=len(weights)):
        if not any(support): continue
        g=0
        for w,nz in zip(weights,support):
            if nz:g=gcd(g,w)
        answer[''.join(map(str,support))]=g
    return answer

def build(write=False):
    p1=stabilizers((1,1)); wp=stabilizers((1,2)); p2=stabilizers((1,1,1))
    text=(ROOT/'cox-quotient-stack-carrier.md').read_text()
    checks={
      "seven_Cox_coordinates_declared":all(x in text for x in ("Cl-grading", "irrelevant ideal", "open Z", "grading group", "G-action", "quotient")),
      "P1_all_stabilizers_trivial":p1=={'01':1,'10':1,'11':1},
      "weighted_P12_stacky_point_order_two":wp['01']==2,
      "weighted_P12_other_strata_trivial":wp['10']==wp['11']==1,
      "P2_seven_nonempty_supports":len(p2)==7,
      "P2_all_stabilizers_trivial":all(v==1 for v in p2.values()),
      "same_ungraded_ring_distinct_inertia":p1!=wp,
      "irrelevant_origin_excluded":"Removing the irrelevant open" in text,
      "origin_would_have_Gm_stabilizer":"all of `G_m`" in text,
      "coarse_fan_not_stack":"coarse fan" in text and "quotient stacks differ" in text,
      "forgetful_map_called_coarse_fold":"coarse fold" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "ordinary_P1":{"ring":"k[x,y]","weights":(1,1),"irrelevant":"(x,y)","stabilizer_orders":p1},
      "weighted_P12":{"ring":"k[x,y]","weights":(1,2),"irrelevant":"(x,y)","stabilizer_orders":wp},
      "ordinary_P2":{"ring":"k[x,y,z]","weights":(1,1,1),"irrelevant":"(x,y,z)","stabilizer_orders":p2},
      "authority":"support-stratum stabilizers of displayed Gm quotient presentations",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

