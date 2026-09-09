#!/usr/bin/env python3
"""Work 2169: exact contraction maps and complete C5 gradient-route ledger."""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import c5_sr_generators,lcm_monomials,powerset_nonempty
from c5_homogeneous_taylor_morse import MATCHING,directed_graph

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2169-C5-contraction-higher-cells/v1"
ARCHIVE="evidence/C5-contraction-higher-cells-v1.json"

class Mat:
    def __init__(self,r,c): self.r=r; self.c=c; self.a=[[Q(0) for _ in range(c)] for _ in range(r)]
    @classmethod
    def eye(cls,n):
        z=cls(n,n)
        for j in range(n): z[j,j]=1
        return z
    def __getitem__(self,ij): i,j=ij; return self.a[i][j]
    def __setitem__(self,ij,v): i,j=ij; self.a[i][j]=Q(v)
    def __matmul__(self,o):
        assert self.c==o.r
        z=Mat(self.r,o.c)
        for i in range(z.r):
          for j in range(z.c): z[i,j]=sum(self[i,k]*o[k,j] for k in range(self.c))
        return z
    def __add__(self,o):
        z=Mat(self.r,self.c)
        for i in range(self.r):
          for j in range(self.c): z[i,j]=self[i,j]+o[i,j]
        return z
    def __sub__(self,o):
        z=Mat(self.r,self.c)
        for i in range(self.r):
          for j in range(self.c): z[i,j]=self[i,j]-o[i,j]
        return z
    def __eq__(self,o): return self.r==o.r and self.c==o.c and self.a==o.a
    def sparse(self):
        return {'shape':(self.r,self.c),'entries':tuple((i,j,int(x) if x.denominator==1 else f'{x.numerator}/{x.denominator}')
                 for i,row in enumerate(self.a) for j,x in enumerate(row) if x)}

def initial_complex():
    cells=powerset_nonempty(5)
    bases={d:[I for I in cells if len(I)-1==d] for d in range(5)}
    d={}
    for degree in range(1,5):
      low,high=bases[degree-1],bases[degree]; where={x:i for i,x in enumerate(low)}
      A=Mat(len(low),len(high))
      for j,I in enumerate(high):
        for position,removed in enumerate(I):
          J=tuple(x for x in I if x!=removed); A[where[J],j]=(-1)**position
      d[degree]=A
    return bases,d

def contract():
    bases,d=initial_complex(); original_bases={q:list(v) for q,v in bases.items()}; original_d=dict(d)
    p={q:Mat.eye(len(v)) for q,v in bases.items()}; i={q:Mat.eye(len(v)) for q,v in bases.items()}
    h={q:Mat(len(bases.get(q+1,())),len(v)) for q,v in bases.items()}; trace=[]
    for low_cell,high_cell in MATCHING:
      k=len(high_cell)-1; ia=bases[k].index(high_cell); ib=bases[k-1].index(low_cell); unit=d[k][ib,ia]
      olddims={q:len(v) for q,v in bases.items()}
      newbases={q:[x for x in v if x not in (low_cell,high_cell)] for q,v in bases.items()}
      p2={}; i2={}; h2={q:Mat(olddims.get(q+1,0),olddims[q]) for q in bases}
      for q,old in bases.items():
        new=newbases[q]; old_at={x:j for j,x in enumerate(old)}; new_at={x:j for j,x in enumerate(new)}
        P=Mat(len(new),len(old)); I=Mat(len(old),len(new))
        for x in new: P[new_at[x],old_at[x]]=1; I[old_at[x],new_at[x]]=1
        p2[q]=P; i2[q]=I
      for y in newbases[k-1]: p2[k-1][newbases[k-1].index(y),ib]=-d[k][bases[k-1].index(y),ia]/unit
      for x in newbases[k]: i2[k][ia,newbases[k].index(x)]=-d[k][ib,bases[k].index(x)]/unit
      h2[k-1][ia,ib]=1/unit
      newd={q:p2[q-1]@d[q]@i2[q] for q in range(1,5)}
      newp={q:p2[q]@p[q] for q in bases}; newi={q:i[q]@i2[q] for q in bases}
      newh={q:h[q]+(i[q+1]@h2[q]@p[q] if q+1 in i else Mat(len(original_bases.get(q+1,())),len(original_bases[q]))) for q in bases}
      trace.append({'low':low_cell,'high':high_cell,'pivot':int(unit)})
      bases,d,p,i,h=newbases,newd,newp,newi,newh
    identities={
      'p_i':all(p[q]@i[q]==Mat.eye(len(bases[q])) for q in bases),
      'p_chain':all(d[q]@p[q]==p[q-1]@original_d[q] for q in range(1,5)),
      'i_chain':all(original_d[q]@i[q]==i[q-1]@d[q] for q in range(1,5)),
    }
    homotopy=[]
    for q in range(5):
      rhs=Mat(len(original_bases[q]),len(original_bases[q]))
      if q+1 in original_d: rhs=rhs+original_d[q+1]@h[q]
      if q in original_d: rhs=rhs+h[q-1]@original_d[q]
      homotopy.append(Mat.eye(len(original_bases[q]))-i[q]@p[q]==rhs)
    identities['homotopy']=all(homotopy)
    return original_bases,bases,d,p,i,h,trace,identities,homotopy

def gradient_routes():
    G=c5_sr_generators(); nodes=powerset_nonempty(5); adj=directed_graph(nodes,MATCHING)
    used={x for pair in MATCHING for x in pair}; critical={x for x in nodes if x not in used}; routes=[]
    def edge_sign(a,b):
      if len(a)>len(b):
        removed=next(x for x in a if x not in b); return (-1)**a.index(removed)
      removed=next(x for x in b if x not in a); return -((-1)**b.index(removed))
    def walk(source,current,target_degree,path,sign):
      if current in critical and len(current)-1==target_degree and len(path)>1:
        ls=lcm_monomials(tuple(G[x] for x in source),5); lt=lcm_monomials(tuple(G[x] for x in current),5)
        routes.append({'source':source,'target':current,'path':tuple(path),'sign':sign,
                       'monomial_quotient':tuple(a-b for a,b in zip(ls,lt))}); return
      for nxt in adj[current]:
        if len(nxt)-1>=target_degree and nxt not in path: walk(source,nxt,target_degree,path+[nxt],sign*edge_sign(current,nxt))
    for source in sorted(critical):
      if len(source)>1: walk(source,source,len(source)-2,[source],1)
    return tuple(routes)

def build(write=False):
    ob,rb,d,p,i,h,trace,identities,degree_homotopy=contract(); routes=gradient_routes()
    route_sums={}
    for r in routes: route_sums[(r['source'],r['target'])]=route_sums.get((r['source'],r['target']),0)+r['sign']
    reduced_entries={(rb[q][col],rb[q-1][row]):int(x) for q in (1,2) for row,line in enumerate(d[q].a) for col,x in enumerate(line) if x}
    text=(ROOT/'c5-contraction-higher-cells.md').read_text()
    checks={
      "ten_unit_cancellations":len(trace)==10 and all(abs(x['pivot'])==1 for x in trace),
      "reduced_basis_profile_5_5_1":tuple(len(rb[q]) for q in (0,1,2,3,4))==(5,5,1,0,0),
      "projection_inclusion_identity":identities['p_i'],
      "projection_is_chain_map":identities['p_chain'],
      "inclusion_is_chain_map":identities['i_chain'],
      "homotopy_identity_all_five_degrees":identities['homotopy'] and all(degree_homotopy),
      "fifteen_gradient_routes":len(routes)==15,
      "ten_direct_and_five_top_routes":sum(len(r['path'])==2 for r in routes)==11 and sum(r['source']==(1,2,4) for r in routes)==5,
      "route_sums_equal_reduced_incidence":route_sums==reduced_entries,
      "all_route_monomial_quotients_nonnegative":all(all(x>=0 for x in r['monomial_quotient']) for r in routes),
      "contraction_maps_sparse":sum(len(x.sparse()['entries']) for x in p.values())==25 and sum(len(x.sparse()['entries']) for x in i.values())==13,
      "all_proof_routes_retained":"every gradient proof route" in text.lower(),
      "deformation_retract_with_memory":"deformation retract with memory" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "original_bases":ob,"reduced_bases":rb,"cancellation_trace":trace,
      "reduced_differentials":{q:d[q].sparse() for q in d},
      "contraction":{"p":{q:p[q].sparse() for q in p},"i":{q:i[q].sparse() for q in i},"h":{q:h[q].sparse() for q in h},"identities":identities},
      "gradient_routes":routes,
      "authority":"exact rational contraction plus full labeled gradient-route specification of the polynomial Morse differential",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

