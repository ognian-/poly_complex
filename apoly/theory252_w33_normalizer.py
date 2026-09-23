#!/usr/bin/env python3
"""Exact full-apartment-normalizer closure of the Theory251 W(3,3) slice.

The finite building is a bipartite graph. All chain maps and actions are
integral signed/permutation matrices on its native point-line incidences.
"""
from __future__ import annotations

import argparse
import json
import subprocess

from theory227_building_overlap import canonical_apartments, isotropic_lines, projective_points
from theory241_common import ROOT, file_digest, load, seal, write_json


def build(write=False):
    points = projective_points()
    lines = isotropic_lines(points)
    apartments = canonical_apartments(points, lines)
    frozen = load("theory251-w33-kernel-slice.json")["exact"]
    aprime_index = frozen["first_moved_adjacent_index"]
    k_matrix = frozen["k_matrix"]
    source = f'''import json
from sage.all import GF, Sp, ZZ, QQ, matrix, vector, identity_matrix
points={points!r}; lines={lines!r}; apartments={apartments!r}
Aprime_index={aprime_index}; k_matrix={k_matrix!r}; q=3
F=GF(q); G=Sp(4,F)
def norm(values):
 vals=[int(v)%q for v in values]
 first=next(v for v in vals if v); inv=pow(first,-1,q)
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
def key(g): return tuple(int(v) for row in g.matrix() for v in row)
A=apartments[0]; Aset=set(A); Aprime=apartments[Aprime_index]
# Four projective points determine all four incidence lines of this apartment.
# Filter on those points first: most of Sp(4,3) then costs only one action.
Apoints={{i for kind,i in A if kind=='P'}}
N=sorted([g for g in G if all(ap(g,p) in Apoints for p in Apoints)],key=key)
assert len(N)==32
assert all({{an(g,n) for n in A}}==Aset for g in N)
nkeys={{key(g):i for i,g in enumerate(N)}}
k=G(matrix(F,k_matrix)); assert key(k) in nkeys
K=[g for g in N if all(an(g,n)==n for n in A)]
assert len(K)==4 and all(g*g==G.one() for g in K)
orbit={{}}
for g in N:
 apt=tuple(an(g,n) for n in Aprime)
 orbit[frozenset(chambers(apt))]=apt
orbit_apts=list(orbit.values())
nodes=set(A)
edges=chambers(A)
for apt in orbit_apts:
 nodes.update(apt); edges.update(chambers(apt))
assert all(('P',p) in nodes and ('L',l) in nodes for p,l in edges)
node_order=sorted(nodes); edge_order=sorted(edges)
vidx={{n:i for i,n in enumerate(node_order)}}
eidx={{e:i for i,e in enumerate(edge_order)}}
adj={{n:set() for n in nodes}}
for p,l in edges:
 adj[('P',p)].add(('L',l)); adj[('L',l)].add(('P',p))
seen=set(); components=0
for n in nodes:
 if n in seen: continue
 components+=1; seen.add(n); todo=[n]
 while todo:
  for m in adj[todo.pop()]:
   if m not in seen: seen.add(m); todo.append(m)
assert components==1
D=matrix(ZZ,len(nodes),len(edges),0)
for e,j in eidx.items():
 D[vidx[('P',e[0])],j]=-1
 D[vidx[('L',e[1])],j]=1
def perm_maps(g):
 vm=tuple(vidx[an(g,n)] for n in node_order)
 em=tuple(eidx[(ap(g,p),al(g,l))] for p,l in edge_order)
 return vm,em
def perm_matrix(mapping):
 M=matrix(ZZ,len(mapping),len(mapping),0)
 for i,j in enumerate(mapping):M[j,i]=1
 return M
maps=[]; traces=[]
for g in N:
 vm,em=perm_maps(g)
 assert sorted(vm)==list(range(len(nodes))) and sorted(em)==list(range(len(edges)))
 P0=perm_matrix(vm);P1=perm_matrix(em)
 assert D*P1==P0*D
 fv=sum(i==j for i,j in enumerate(vm));fe=sum(i==j for i,j in enumerate(em))
 maps.append((vm,em));traces.append(1-fv+fe)
for i,g in enumerate(N):
 for j,h in enumerate(N):
  prod=nkeys[key(g*h)]
  for arity in (0,1):
   left=maps[i][arity];right=maps[j][arity]
   assert maps[prod][arity]==tuple(left[right[v]] for v in range(len(right)))
h1_rank=len(edges)-len(nodes)+components
assert D.rank()==len(nodes)-components
kinv=[]
for g in K:
 idx=nkeys[key(g)]; trace=traces[idx]
 assert (h1_rank-trace)%2==0
 kinv.append({{'matrix':[[int(v) for v in row] for row in g.matrix()],
              'trace_H1':trace,'rank_g_minus_I':(h1_rank-trace)//2}})
assert any(row['rank_g_minus_I']>0 for row in kinv)
n_invariant=sum(traces)//len(N)
k_invariant=sum(row['trace_H1'] for row in kinv)//len(K)
assert sum(traces)%len(N)==0 and sum(row['trace_H1'] for row in kinv)%len(K)==0
full_nodes=[('P',i) for i in range(len(points))]+[('L',i) for i in range(len(lines))]
full_edges=sorted((pidx[tuple(p)],i) for i,line in enumerate(lines) for p in line)
full_vidx={{n:i for i,n in enumerate(full_nodes)}}
full_eidx={{e:i for i,e in enumerate(full_edges)}}
Df=matrix(ZZ,len(full_nodes),len(full_edges),0)
for e,j in full_eidx.items():
 Df[full_vidx[('P',e[0])],j]=-1;Df[full_vidx[('L',e[1])],j]=1
I0=matrix(ZZ,len(full_nodes),len(node_order),0)
I1=matrix(ZZ,len(full_edges),len(edge_order),0)
for i,n in enumerate(node_order):I0[full_vidx[n],i]=1
for i,e in enumerate(edge_order):I1[full_eidx[e],i]=1
assert Df*I1==I0*D
for g in N:
  vm,em=perm_maps(g)
  fm0=tuple(full_vidx[an(g,n)] for n in full_nodes)
  fm1=tuple(full_eidx[(ap(g,p),al(g,l))] for p,l in full_edges)
  assert perm_matrix(fm0)*I0==I0*perm_matrix(vm)
  assert perm_matrix(fm1)*I1==I1*perm_matrix(em)
assert len(full_edges)-Df.rank()==81
assert h1_rank<=81
source={{'normalizer_order':len(N),'normalizer_image_order':len(set(tuple(an(g,n) for n in A) for g in N)),
 'pointwise_kernel_order':len(K),'seed_adjacent_apartment_index':Aprime_index,
 'orbit_apartments':len(orbit_apts),
 'orbit_apartment_addresses':[[list(n) for n in apt] for apt in orbit_apts],
 'node_addresses':[list(n) for n in node_order],
 'edge_addresses':[list(e) for e in edge_order],
 'normalizer_matrices':[[[int(v) for v in row] for row in g.matrix()] for g in N],
 'normalizer_vertex_permutations':[list(vm) for vm,em in maps],
 'normalizer_edge_permutations':[list(em) for vm,em in maps],
 'subgraph':{{'vertices':len(nodes),'edges':len(edges),'components':components,
             'boundary_rank':int(D.rank()),'H1_rank':h1_rank,
             'H1_N_invariants_over_Q':int(n_invariant),
             'H1_K_invariants_over_Q':int(k_invariant)}},
 'kernel_action':kinv,
 'selected_k':next(row for row in kinv if row['matrix']==k_matrix),
 'ambient':{{'vertices':len(full_nodes),'edges':len(full_edges),'H1_rank':81}},
 'checks':{{'normalizer_orbit_closed':True,'integral_chain_action':True,
           'all_1024_group_laws':True,'boundary_commutes_with_all_actions':True,
           'inclusion_integral_chain_map':True,'inclusion_equivariant_all_N':True,
           'inclusion_injective_H1_as_graph_subcomplex':True,
           'inclusion_primitive_as_graph_subcomplex':True}},
 'scope':"native W(3,3) incidence subgraph and integral inclusion; no old-source N action or rigidity"}}
print(json.dumps(source,sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=1800)
    if run.returncode:
        raise RuntimeError(run.stderr[-8000:] + run.stdout[-2000:])
    exact = json.loads(run.stdout.strip().splitlines()[-1])
    result = seal({"schema": "Theory252-W33-full-normalizer-orbit-v1",
                   "parent": load("theory251-w33-kernel-slice.json")["digest"],
                   "code": "apoly/theory252_w33_normalizer.py",
                   "source": "theory227-building-overlap.json",
                   "source_sha256": file_digest("theory227-building-overlap.json"),
                   "exact": exact, "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory252-w33-normalizer.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"orbit_apartments": row["exact"]["orbit_apartments"],
           "subgraph": row["exact"]["subgraph"],
           "selected_k": row["exact"]["selected_k"]})
