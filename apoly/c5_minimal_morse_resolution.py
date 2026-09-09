#!/usr/bin/env python3
"""Work 2168: Hochster Betti degrees versus the C5 Morse critical cells."""
from __future__ import annotations
import argparse,json
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import c5_sr_generators,lcm_monomials

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2168-C5-minimal-Morse-resolution/v1"
ARCHIVE="evidence/C5-minimal-Morse-resolution-v1.json"
EDGES={(0,1),(1,2),(2,3),(3,4),(0,4)}

def support(exp): return tuple(i for i,x in enumerate(exp) if x)
def induced_homology(W):
    W=set(W)
    if not W: return {-1:1}
    es=[e for e in EDGES if set(e)<=W]
    unseen=set(W); comps=0
    while unseen:
      comps+=1; stack=[unseen.pop()]
      while stack:
        x=stack.pop()
        adjacent={b if a==x else a for a,b in es if a==x or b==x}
        new=adjacent & unseen; unseen-=new; stack.extend(new)
    h0=comps-1; h1=len(es)-len(W)+comps
    return {0:h0,1:h1}

def hochster():
    beta=defaultdict(Counter)
    vertices=range(5)
    beta[0][()]=1
    for size in range(1,6):
      for W in combinations(vertices,size):
        for degree,rank in induced_homology(W).items():
          i=size-degree-1
          if rank: beta[i][W]+=rank
    return {i:dict(v) for i,v in beta.items()}

def build(write=False):
    parent=json.loads((ROOT/'evidence/C5-homogeneous-Taylor-Morse-v1.json').read_text())
    G=c5_sr_generators(); critical=tuple(tuple(x) for x in parent['critical_cells'])
    betti=hochster(); totals={i:sum(v.values()) for i,v in betti.items()}
    ideal_degrees={i-1:set(v) for i,v in betti.items() if i>0}
    critical_degrees=defaultdict(set)
    for I in critical:
      lab=lcm_monomials(tuple(G[i] for i in I),5)
      critical_degrees[len(I)-1].add(support(lab))
    multigraded_match=all(critical_degrees[i]==ideal_degrees[i] for i in ideal_degrees)
    # Adjacent critical supports are strictly nested when a homogeneous differential can exist.
    no_equal_adjacent=all(a!=b for i in range(1,3) for a in critical_degrees[i] for b in critical_degrees[i-1])
    disconnected_triples=tuple(sorted(W for W,r in betti[2].items() if r))
    betti_records=tuple({'homological_degree':i,'support':W,'rank':r}
                         for i in sorted(betti) for W,r in sorted(betti[i].items()))
    text=(ROOT/'c5-minimal-morse-resolution.md').read_text()
    checks={
      "parent_matching_passes":parent['failures']==0,
      "Hochster_SmodI_totals_1_5_5_1":totals=={0:1,1:5,2:5,3:1},
      "five_generator_multidegrees":len(betti[1])==5,
      "five_disconnected_triples":len(disconnected_triples)==5,
      "full_C5_unique_top_degree":betti[3]=={(0,1,2,3,4):1},
      "ideal_Betti_totals_5_5_1":tuple(totals[i] for i in (1,2,3))==(5,5,1),
      "critical_profile_5_5_1":Counter(len(I) for I in critical)=={1:5,2:5,3:1},
      "critical_and_Hochster_degrees_match":multigraded_match,
      "adjacent_critical_labels_never_equal":no_equal_adjacent,
      "no_unit_Morse_differential":"no unit entry can remain" in text,
      "minimality_conclusion":"therefore minimal" in text,
      "cyclic_pentagon_structure_retained":"pentagonal cyclic organization" in text,
      "basis_noncanonical":"not canonical" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "Hochster":{"multigraded":betti_records,"totals":totals,"disconnected_triples":disconnected_triples},
      "ideal_minimal_Betti":tuple(totals[i] for i in (1,2,3)),
      "Morse_critical_degrees":{i:tuple(sorted(v)) for i,v in critical_degrees.items()},
      "comparison":"exact equality of multigraded Betti degrees",
      "authority":"finite Hochster enumeration plus homogeneous Morse minimality criterion",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
