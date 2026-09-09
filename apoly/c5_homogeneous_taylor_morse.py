#!/usr/bin/env python3
"""Work 2167: a frozen homogeneous acyclic matching on the C5 Taylor carrier."""
from __future__ import annotations
import argparse
from collections import Counter
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import (
 c5_sr_generators,lcm_monomials,powerset_nonempty,taylor_d2,
)

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2167-C5-homogeneous-Taylor-Morse/v1"
ARCHIVE="evidence/C5-homogeneous-Taylor-Morse-v1.json"
MATCHING=(
 ((0,2,3,4),(0,1,2,3,4)),
 ((1,3),(1,2,3)),
 ((0,2,4),(0,1,2,4)),
 ((0,1,3),(0,1,3,4)),
 ((2,4),(2,3,4)),
 ((0,2,3),(0,1,2,3)),
 ((1,3,4),(1,2,3,4)),
 ((1,4),(0,1,4)),
 ((0,3),(0,3,4)),
 ((0,2),(0,1,2)),
)

def label(I,G): return lcm_monomials(tuple(G[i] for i in I),5)
def directed_graph(nodes,matching):
    reversed_edges={(hi,lo) for lo,hi in matching}
    adj={n:[] for n in nodes}
    for hi in nodes:
      for removed in hi:
        lo=tuple(x for x in hi if x!=removed)
        if not lo: continue
        (adj[lo] if (hi,lo) in reversed_edges else adj[hi]).append(hi if (hi,lo) in reversed_edges else lo)
    return adj
def topo(adj):
    indeg={x:0 for x in adj}
    for values in adj.values():
      for y in values: indeg[y]+=1
    queue=sorted(x for x,d in indeg.items() if d==0); order=[]
    while queue:
      x=queue.pop(0);order.append(x)
      for y in adj[x]:
        indeg[y]-=1
        if indeg[y]==0: queue.append(y);queue.sort()
    return tuple(order)

def build(write=False):
    G=c5_sr_generators(); nodes=powerset_nonempty(5)
    used=[x for pair in MATCHING for x in pair]
    critical=tuple(x for x in nodes if x not in set(used))
    adj=directed_graph(nodes,MATCHING); order=topo(adj)
    homogeneous=tuple(label(lo,G)==label(hi,G) for lo,hi in MATCHING)
    d2=tuple((I,taylor_d2(I,G)) for I in nodes if len(I)>=3)
    counts=dict(Counter(map(len,critical)))
    text=(ROOT/'c5-homogeneous-taylor-morse-matching.md').read_text()
    checks={
      "five_C5_generators":len(G)==5,
      "thirty_one_nonempty_Taylor_cells":len(nodes)==31,
      "twenty_homogeneous_candidate_covers":sum(1 for hi in nodes for r in hi if len(hi)>1 and label(hi,G)==label(tuple(x for x in hi if x!=r),G))==20,
      "ten_matched_pairs":len(MATCHING)==10,
      "matching_cells_are_disjoint":len(used)==len(set(used))==20,
      "every_pair_is_cover":all(len(hi)==len(lo)+1 and set(lo)<set(hi) for lo,hi in MATCHING),
      "every_pair_is_homogeneous":all(homogeneous),
      "reversed_gradient_graph_acyclic":len(order)==len(nodes),
      "eleven_critical_cells":len(critical)==11,
      "critical_profile_five_five_one":counts=={1:5,2:5,3:1},
      "critical_triple_124":(1,2,4) in critical,
      "all_Taylor_d_squared_zero":all(not defect for I,defect in d2),
      "minimality_deferred":"does not yet infer" in text,
      "matched_cells_not_discarded":"does not discard" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "generators":G,"matching":MATCHING,"homogeneous":homogeneous,
      "critical_cells":critical,"critical_profile":counts,
      "topological_order":order,
      "authority":"explicit homogeneous acyclic matching on the labeled C5 Taylor complex",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

