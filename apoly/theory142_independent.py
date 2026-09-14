#!/usr/bin/env python3
"""Read-free standard-library reconstruction of central Theory 142 claims."""
from __future__ import annotations

import itertools
import json
import math


def rank_mod(matrix,p):
 a=[[x%p for x in row] for row in matrix];r=0
 for c in range(len(a[0]) if a else 0):
  pivot=next((i for i in range(r,len(a)) if a[i][c]),None)
  if pivot is None:continue
  a[r],a[pivot]=a[pivot],a[r];z=pow(a[r][c],-1,p);a[r]=[(z*x)%p for x in a[r]]
  for i in range(len(a)):
   if i!=r and a[i][c]:
    z=a[i][c];a[i]=[(x-z*y)%p for x,y in zip(a[i],a[r])]
  r+=1
 return r


def matchings(xs):
 if not xs:return [()]
 a=xs[0];out=[]
 for i in range(1,len(xs)):
  b=xs[i];rest=xs[1:i]+xs[i+1:]
  for m in matchings(rest):out.append(tuple(sorted(((a,b),)+m)))
 return sorted(set(out))


def primitive7(p):
 return next(x for x in range(2,p) if pow(x,7,p)==1 and x!=1)


def graph_census():
 contraction=cyclic=signed=balanced=unbalanced=0
 for n in range(2,5):
  possible=list(itertools.combinations(range(n),2))
  for bits in range(1,1<<len(possible)):
   edges=[e for i,e in enumerate(possible) if bits>>i&1];seen={0};stack=[0]
   while stack:
    u=stack.pop()
    for a,b in edges:
     v=b if a==u else a if b==u else None
     if v is not None and v not in seen:seen.add(v);stack.append(v)
   if len(seen)!=n:continue
   for mask in range(1,1<<n):
    A={i for i in range(n) if mask>>i&1};inside=[e for e in edges if set(e)<=A]
    if len(A)>1:
     reach={next(iter(A))};q=list(reach)
     while q:
      u=q.pop()
      for a,b in inside:
       v=b if a==u else a if b==u else None
       if v is not None and v not in reach:reach.add(v);q.append(v)
     if reach!=A:continue
    bA=len(inside)-len(A)+1;bQ=len(edges)-len(inside)-(n-len(A)+1)+1
    if len(edges)-n+1!=bA+bQ:raise AssertionError
    contraction+=1;cyclic+=bA>0
   for sbits in range(1<<len(edges)):
    B=[[0]*len(edges) for _ in range(n)]
    for j,(u,v) in enumerate(edges):B[u][j]=1 if sbits>>j&1 else -1;B[v][j]=1
    ranks=[rank_mod(B,p) for p in (1009,1013,1019)]
    if len(set(ranks))!=1 or ranks[0] not in (n-1,n):raise AssertionError
    signed+=1;balanced+=ranks[0]==n-1;unbalanced+=ranks[0]==n
 return {"contractions":contraction,"cyclic":cyclic,"signed":signed,"balanced":balanced,"unbalanced":unbalanced}


def hodge_census():
 ms=matchings(tuple(range(6)));chars=[]
 for a in itertools.product(range(1,7),repeat=6):
  if sum(a)%7:continue
  if all(sum((u*x)%7 or 7 for x in a)==21 for u in range(1,7)):chars.append(a)
 seen=set();orbits=[];all_match=True
 for a in chars:
  all_match &= any(all(a[x]+a[y]==7 for x,y in m) for m in ms)
  if a in seen:continue
  orb={tuple((u*x)%7 or 7 for x in a) for u in range(1,7)};seen|=orb;orbits.append(orb)
 orth=[]
 for p in (29,43,71):
  z=primitive7(p);values=[]
  for d in itertools.product(range(7),repeat=3):
   values.append(sum(pow(z,sum(r[i]*d[i] for i in range(3))%7,p) for r in itertools.product(range(7),repeat=3))%p)
  orth.append({"prime":p,"zeros":values.count(0),"diagonal":values.count(343%p)})
 return {"matchings":len(ms),"characters":len(chars),"orbits":len(orbits),"all_complemented":all_match,"Fourier":orth}


def mass_census():
 phases=[math.pi*i/32 for i in range(1,32)];mus=[]
 for i,u in enumerate(phases):
  for v in phases[i:]:mus.append(math.sin(u) if u==v else -(math.cos(u)-math.cos(v))/(u-v))
 return {"samples":len(mus),"minimum":min(mus),"maximum":max(mus),"all_positive":all(x>0 for x in mus)}


def eml_census():
 rows=[]
 for gates in range(4,12):
  for seed in range(1,7):
   parents={3:(0,1),4:(3,2),5:(2,3),6:(4,5)}
   for node in range(7,gates+3):parents[node]=(node-1,(seed*node+2*seed+1)%node)
   out=gates+2;live={out};q=[out]
   while q:
    v=q.pop()
    if v in parents:
     for u in parents[v]:
      if u not in live:live.add(u);q.append(u)
   edges=[(u,v) for v in live if v in parents for u in parents[v]];V=sorted(live);pos={x:i for i,x in enumerate(V)}
   B=[[0]*len(edges) for _ in V]
   for j,(u,v) in enumerate(edges):B[pos[u]][j]=-1;B[pos[v]][j]=1
   ranks=[rank_mod(B,p) for p in (1009,1013,1019)]
   count={out:1}
   for v in sorted(parents,reverse=True):
    if v in count:
     for u in parents[v]:count[u]=count.get(u,0)+count[v]
   occ={v:n for v,n in count.items() if v in parents}
   rows.append((len(edges)-len(V)+1,sum(occ.values())-len(occ),ranks[0]==len(V)-1))
 return {"DAGs":len(rows),"positive_H1":sum(x[0]>0 for x in rows),"positive_Q":sum(x[1]>0 for x in rows),"all_ranks":all(x[2] for x in rows)}


def compute():
 g=graph_census();h=hodge_census();m=mass_census();e=eml_census()
 N=[[0,1],[0,0]];N2=[[sum(N[i][k]*N[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
 checks={
  "mass_grid_nonempty":m["samples"]==496,"mass_kernel_positive":m["all_positive"],"mass_kernel_bounded":m["maximum"]<=1+1e-12,
  "fifteen_matchings":h["matchings"]==15,"Hodge_characters_1860":h["characters"]==1860,"Galois_orbits_310":h["orbits"]==310,
  "all_Hodge_characters_complemented":h["all_complemented"],"Fourier_three_primes":all(x["zeros"]==342 and x["diagonal"]==1 for x in h["Fourier"]),
  "contraction_many":g["contractions"]>400,"contraction_cyclic_seen":g["cyclic"]>0,
  "signed_both":g["balanced"]>0 and g["unbalanced"]>0,"signed_many":g["signed"]>500,
  "EML_48":e["DAGs"]==48,"EML_H1_positive":e["positive_H1"]==48,"EML_Q_positive":e["positive_Q"]==48,"EML_incidence_ranks":e["all_ranks"],
  "nearby_N_nonzero":N!=[[0,0],[0,0]],"nearby_N_square_zero":N2==[[0,0],[0,0]],
 }
 return {"mass":m,"Hodge":h,"graphs":g,"EML":e,"nearby":{"N":N,"N2":N2},
  "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),
  "excluded":["source panels","campaign builders","atlas files","evidence files","historical replay"]}


if __name__=="__main__":print(json.dumps(compute(),sort_keys=True,indent=2))
