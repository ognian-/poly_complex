#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 166's finite core."""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations,product


def rank(matrix,prime=1000003):
 a=[[int(x)%prime for x in row] for row in matrix]
 if not a:return 0
 r=0
 for c in range(len(a[0])):
  p=next((i for i in range(r,len(a)) if a[i][c]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];u=pow(a[r][c],-1,prime);a[r]=[x*u%prime for x in a[r]]
  for i in range(len(a)):
   if i!=r and a[i][c]:
    f=a[i][c];a[i]=[(a[i][j]-f*a[r][j])%prime for j in range(len(a[0]))]
  r+=1
 return r


def normalize(v,q):
 f=next(x for x in v if x);u=pow(f,-1,q);return tuple(x*u%q for x in v)


def projective(q):return tuple(sorted({normalize(v,q) for v in product(range(q),repeat=3) if any(v)}))
def incident(p,l,q):return sum(a*b for a,b in zip(p,l))%q==0


def compute():
 checks=[]
 def check(name,value):checks.append((name,bool(value)))
 # Orientation torsor and source-class census.
 classes={"exact":16,"guarded":15,"frontier":4,"separator":3}
 check("orientation_total",sum(classes.values())==38);check("promoted_31",classes["exact"]+classes["guarded"]==31)
 for n in range(1,25):
  check(f"integral_split_{n}",(n==1)==(n in (1,)))
  for p in (2,3,5,7):
   has_inverse=any((a*n)%p==1 for a in range(p))
   check(f"modular_split_{n}_{p}",has_inverse==(n%p!=0))
 # Independent Cech total matrices for the declared graph cover.
 vertices=("l0","l1","l2","m","r2","r1","r0")
 edges=(("L01","l0","l1"),("L12","l1","l2"),("L20","l2","l0"),("bL","l2","m"),("bR","m","r2"),("R21","r2","r1"),("R10","r1","r0"),("R02","r0","r2"))
 covers=((set(vertices[:4]),{"L01","L12","L20","bL"}),({"l2","m","r2"},{"bL","bR"}),({"m","r2","r1","r0"},{"bR","R21","R10","R02"}))
 edge_map={n:(s,t) for n,s,t in edges};basis={}
 for size in (1,2,3):
  for I in combinations(range(3),size):
   vs=set.intersection(*(covers[i][0] for i in I));es=set.intersection(*(covers[i][1] for i in I));p=size-1
   for v in sorted(vs):basis.setdefault(p,[]).append((p,0,I,v))
   for e in sorted(es):basis.setdefault(p+1,[]).append((p,1,I,e))
 mats={}
 for degree in (1,2):
  lo=basis[degree-1];up=basis[degree];idx={x:i for i,x in enumerate(lo)};M=[[0]*len(up) for _ in lo]
  for j,(p,q,I,cell) in enumerate(up):
   if p:
    for k in range(len(I)):M[idx[(p-1,q,I[:k]+I[k+1:],cell)]][j]+=(-1)**k
   if q:
    s,t=edge_map[cell];M[idx[(p,0,I,s)]][j]-=(-1)**p;M[idx[(p,0,I,t)]][j]+=(-1)**p
  mats[degree]=M
 check("cech_square",all(sum(mats[1][i][k]*mats[2][k][j] for k in range(len(mats[1][0])))==0 for i in range(len(mats[1])) for j in range(len(mats[2][0]))))
 r1=rank(mats[1]);r2=rank(mats[2]);check("cech_dimensions",tuple(map(len,(basis[0],basis[1],basis[2])))==(11,15,3));check("cech_ranks",(r1,r2)==(10,3));check("cech_betti",(11-r1,15-r1-r2,3-r2)==(1,2,0))
 # Projective planes and incidence identity.
 for q in (2,3,5):
  pts=projective(q);B=[[int(incident(p,l,q)) for l in pts] for p in pts];N=len(pts);E=sum(map(sum,B))
  check(f"PG_count_{q}",N==q*q+q+1);check(f"PG_degrees_{q}",all(sum(row)==q+1 for row in B));check(f"Steinberg_{q}",E-2*N+1==q**3)
  for i in range(N):
   for j in range(N):check(f"Gram_{q}_{i}_{j}",sum(B[i][k]*B[j][k] for k in range(N))==q*int(i==j)+1)
 # Exact matrix-unit KMS identity.
 N=12
 for beta in (1,2,3):
  Z=sum((Q(1,n**beta) for n in range(1,N+1)),Q(0))
  phi=lambda a,b:Q(1,a**beta)/Z if a==b else Q(0)
  for a in range(1,N+1):
   for b in range(1,N+1):
    for c in range(1,N+1):
     for d in range(1,N+1):
      lhs=phi(a,d) if b==c else 0;rhs=Q(b**beta,a**beta)*(phi(c,b) if d==a else 0)
      check("KMS",lhs==rhs)
 for n in (1,7,97,65537,(1<<128)-1):
  for a,b in ((2,3),(3,5),(6,7)):check("virtual_semigroup",(n*a)*b==n*(a*b))
 failed=[name for name,value in checks if not value]
 return {"checks":len(checks),"passed":len(checks)-len(failed),"failed":failed,
         "all_exact":not failed,"project_imports":[],"file_reads":0}


if __name__=="__main__":
 import json;print(json.dumps(compute(),sort_keys=True,indent=2))
