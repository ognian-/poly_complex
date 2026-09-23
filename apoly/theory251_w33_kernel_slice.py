#!/usr/bin/env python3
"""Exact finite W(3,3) pointwise-kernel overlap slice.

The ambient building is a graph; inclusion of a subgraph injects H_1.
The Sage part only enumerates the pinned Sp(4,3) action and finite slice.
"""
from __future__ import annotations

import argparse
import json
import subprocess

from theory227_building_overlap import (
    canonical_apartments, isotropic_lines, projective_points,
)
from theory241_common import ROOT, file_digest, seal, write_json


def build(write=False):
    points = projective_points()
    lines = isotropic_lines(points)
    apartments = canonical_apartments(points, lines)
    source = f'''import json, hashlib
from sage.all import GF, Sp, vector, matrix, identity_matrix, ZZ, QQ
points={points!r}; lines={lines!r}; apartments={apartments!r}; q=3
F=GF(q); G=Sp(4,F)
def norm(values):
 vals=[int(v)%q for v in values]
 first=next(v for v in vals if v)
 inv=pow(first,-1,q)
 return tuple((inv*v)%q for v in vals)
pidx={{tuple(p):i for i,p in enumerate(points)}}
lidx={{frozenset(line):i for i,line in enumerate(lines)}}
def ap(g,i): return pidx[norm(g*vector(F,points[i]))]
def al(g,i): return lidx[frozenset(points[ap(g,pidx[tuple(p)])] for p in lines[i])]
def an(g,node):
 kind,i=node
 return (kind,ap(g,i) if kind=='P' else al(g,i))
def chambers(apt):
 out=set()
 for j,node in enumerate(apt):
  if node[0]=='P':
   for other in (apt[(j-1)%8],apt[(j+1)%8]): out.add((node[1],other[1]))
 return out
A=apartments[0]; aset=set(A); ac=chambers(A)
def identity_on_A(g): return all(an(g,node)==node for node in A)
def fix_profile(g):
 fp=sum(ap(g,i)==i for i in range(len(points)))
 fl=sum(al(g,i)==i for i in range(len(lines)))
 fc=sum(ap(g,pidx[tuple(p)])==pidx[tuple(p)] and al(g,l)==l
        for l,line in enumerate(lines) for p in line)
 return (fp,fl,fc)
kernel=[g for g in G if identity_on_A(g)]
nontrivial=[g for g in kernel if 1-sum(fix_profile(g)[:2])+fix_profile(g)[2] != 81]
assert len(kernel)==4 and nontrivial
k=min(nontrivial,key=lambda g:tuple(int(v) for row in g.matrix() for v in row))
assert k*k==G.one()
chosen=None
for i,apt in enumerate(apartments):
 if i and ac & chambers(apt) and {{an(k,n) for n in apt}} != set(apt):
  chosen=i; break
assert chosen is not None
Aprime=apartments[chosen]
nodes=aset | set(Aprime) | {{an(k,n) for n in Aprime}}
edges=ac | chambers(Aprime) | {{(ap(k,p),al(k,l)) for p,l in chambers(Aprime)}}
assert all(('P',p) in nodes and ('L',l) in nodes for p,l in edges)
adj={{n:set() for n in nodes}}
for p,l in edges:
 adj[('P',p)].add(('L',l)); adj[('L',l)].add(('P',p))
seen=set(); components=0
for node in nodes:
 if node in seen: continue
 components+=1; todo=[node]; seen.add(node)
 while todo:
  for other in adj[todo.pop()]:
   if other not in seen: seen.add(other); todo.append(other)
assert components==1
assert {{an(k,n) for n in nodes}}==nodes
assert {{(ap(k,p),al(k,l)) for p,l in edges}}==edges
fixed_vertices=sum(an(k,n)==n for n in nodes)
fixed_edges=sum((ap(k,p),al(k,l))==(p,l) for p,l in edges)
h1_rank=len(edges)-len(nodes)+1
h1_trace=1-fixed_vertices+fixed_edges
minus_rank=(h1_rank-h1_trace)//2
assert (h1_rank-h1_trace)%2==0 and minus_rank>0
edge_order=sorted(edges)
edgeidx={{e:i for i,e in enumerate(edge_order)}}
def cycle(apt):
 z=vector(ZZ,[0]*len(edge_order))
 for j,left in enumerate(apt):
  right=apt[(j+1)%8]
  if left[0]=='P': e=(left[1],right[1]); sign=1
  else: e=(right[1],left[1]); sign=-1
  z[edgeidx[e]]+=sign
 return z
z=cycle(Aprime)
kz=vector(ZZ,[0]*len(edge_order))
for e,j in edgeidx.items(): kz[edgeidx[(ap(k,e[0]),al(k,e[1]))]]+=z[j]
w=kz-z
D=matrix(ZZ,len(nodes),len(edges),0)
vidx={{v:i for i,v in enumerate(sorted(nodes))}}
for e,j in edgeidx.items():
 D[vidx[('P',e[0])],j]=-1; D[vidx[('L',e[1])],j]=1
assert D*z==0 and D*w==0 and w!=0
P=matrix(QQ,len(edges),len(edges),0)
for e,j in edgeidx.items(): P[edgeidx[(ap(k,e[0]),al(k,e[1]))],j]=1
cycles=D.change_ring(QQ).right_kernel().basis_matrix().transpose()
assert cycles.ncols()==h1_rank and D.change_ring(QQ)*cycles==0
independent_rank=int(((P-identity_matrix(QQ,len(edges)))*cycles).rank())
assert independent_rank==minus_rank
record={{'source_apartment_index':0,'first_moved_adjacent_index':chosen,
 'kernel_size':len(kernel),'k_matrix':[[int(v) for v in row] for row in k.matrix()],
 'ambient_H1_rank':81,'ambient_k_H1_trace':1-sum(fix_profile(k)[:2])+fix_profile(k)[2],
 'slice':{{'vertices':len(nodes),'edges':len(edges),'components':components,
          'H1_rank':h1_rank,'fixed_vertices':fixed_vertices,
          'fixed_edges':fixed_edges,'k_H1_trace':h1_trace,
          'rank_k_minus_identity':minus_rank,
          'independent_rational_cycle_matrix_rank':independent_rank}},
 'explicit_witness':{{'nonzero':bool(w!=0),'boundary_zero':bool(D*w==0),
                      'support_size':sum(v!=0 for v in w),
                      'terms':[[list(edge_order[j]),int(v)] for j,v in enumerate(w) if v!=0]}},
 'guards':{{'k_order_two':bool(k*k==G.one()),'k_fixes_A_pointwise':identity_on_A(k),
           'A_prime_adjacent':bool(ac & chambers(Aprime)),
           'k_moves_A_prime':{{an(k,n) for n in Aprime}}!=set(Aprime),
           'k_stabilizes_slice':True,'integral_graph_inclusion_injective_H1':True}}}}
print(json.dumps(record,sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=1800)
    if run.returncode:
        raise RuntimeError(run.stderr[-8000:] + run.stdout[-2000:])
    exact = json.loads(run.stdout.strip().splitlines()[-1])
    result = seal({"schema": "Theory251-W33-kernel-overlap-slice-v1",
                   "source": "theory227-building-overlap.json",
                   "source_sha256": file_digest("theory227-building-overlap.json"),
                   "code": "apoly/theory251_w33_kernel_slice.py",
                   "exact": exact,
                   "scope": "first canonical k-moved adjacent apartment and its k-stable union only",
                   "not_claimed": ["measurable boundary", "full normalizer action on the slice",
                                   "global building morphism", "superrigidity"],
                   "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory251-w33-kernel-slice.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({key: result["exact"][key] for key in
           ("first_moved_adjacent_index", "slice")})
