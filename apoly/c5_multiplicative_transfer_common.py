#!/usr/bin/env python3
"""Exact polynomial contraction and low Taylor A-infinity transfer helpers."""
from __future__ import annotations
from fractions import Fraction as Q
from itertools import combinations
from coefficiented_native_lift_common import c5_sr_generators,lcm_monomials
from c5_homogeneous_taylor_morse import MATCHING

N=5; ZERO=(0,)*N; G=c5_sr_generators()
def pclean(a):return {m:Q(c) for m,c in a.items() if c}
def padd(a,b,scale=Q(1)):
 z=dict(a)
 for m,c in b.items():z[m]=z.get(m,Q(0))+scale*c
 return pclean(z)
def pscale(c,a):return pclean({m:Q(c)*v for m,v in a.items()})
def pmul(a,b):
 z={}
 for x,c in a.items():
  for y,d in b.items():
   m=tuple(i+j for i,j in zip(x,y));z[m]=z.get(m,Q(0))+c*d
 return pclean(z)
def pmono(m,c=1):return {tuple(m):Q(c)} if c else {}
ONE=pmono(ZERO)
def pinvunit(a):
 assert len(a)==1 and ZERO in a and abs(a[ZERO])==1
 return pmono(ZERO,1/a[ZERO])
def label(I):return lcm_monomials(tuple(G[i] for i in I),N)
def monsub(a,b):return tuple(x-y for x,y in zip(a,b))

class PMat:
 def __init__(self,r,c):self.r=r;self.c=c;self.a=[[{} for _ in range(c)] for _ in range(r)]
 @classmethod
 def eye(cls,n):
  z=cls(n,n)
  for i in range(n):z[i,i]=ONE
  return z
 def __getitem__(self,ij):i,j=ij;return self.a[i][j]
 def __setitem__(self,ij,v):i,j=ij;self.a[i][j]=pclean(v)
 def __matmul__(self,o):
  assert self.c==o.r;z=PMat(self.r,o.c)
  for i in range(z.r):
   for j in range(z.c):
    value={}
    for k in range(self.c):value=padd(value,pmul(self[i,k],o[k,j]))
    z[i,j]=value
  return z
 def __add__(self,o):
  z=PMat(self.r,self.c)
  for i in range(self.r):
   for j in range(self.c):z[i,j]=padd(self[i,j],o[i,j])
  return z
 def __sub__(self,o):
  z=PMat(self.r,self.c)
  for i in range(self.r):
   for j in range(self.c):z[i,j]=padd(self[i,j],o[i,j],-1)
  return z
 def __eq__(self,o):return self.r==o.r and self.c==o.c and self.a==o.a
 def sparse(self):
  return {'shape':(self.r,self.c),'entries':tuple((i,j,pserial(v)) for i,row in enumerate(self.a) for j,v in enumerate(row) if v)}

def pserial(a):
 return tuple((m,int(c) if c.denominator==1 else f'{c.numerator}/{c.denominator}') for m,c in sorted(a.items()))
def initial_augmented():
 cells=tuple(I for size in range(0,N+1) for I in combinations(range(N),size))
 bases={degree:[I for I in cells if len(I)==degree] for degree in range(N+1)};d={}
 for degree in range(1,N+1):
  low,high=bases[degree-1],bases[degree];where={x:i for i,x in enumerate(low)};A=PMat(len(low),len(high))
  for j,I in enumerate(high):
   for position in range(len(I)):
    J=I[:position]+I[position+1:];A[where[J],j]=pmono(monsub(label(I),label(J)),(-1)**position)
  d[degree]=A
 return bases,d

def contract(matching=MATCHING):
 bases,d=initial_augmented();ob={q:list(v) for q,v in bases.items()};od=dict(d)
 p={q:PMat.eye(len(v)) for q,v in bases.items()};i={q:PMat.eye(len(v)) for q,v in bases.items()}
 h={q:PMat(len(bases.get(q+1,())),len(v)) for q,v in bases.items()};trace=[]
 for low,high in matching:
  k=len(high);ia=bases[k].index(high);ib=bases[k-1].index(low);unit=d[k][ib,ia];inv=pinvunit(unit)
  olddims={q:len(v) for q,v in bases.items()};nb={q:[x for x in v if x not in (low,high)] for q,v in bases.items()}
  p2={};i2={};h2={q:PMat(olddims.get(q+1,0),olddims[q]) for q in bases}
  for q,old in bases.items():
   new=nb[q];oa={x:j for j,x in enumerate(old)};na={x:j for j,x in enumerate(new)};P=PMat(len(new),len(old));I=PMat(len(old),len(new))
   for x in new:P[na[x],oa[x]]=ONE;I[oa[x],na[x]]=ONE
   p2[q]=P;i2[q]=I
  for y in nb[k-1]:p2[k-1][nb[k-1].index(y),ib]=pscale(-1,pmul(d[k][bases[k-1].index(y),ia],inv))
  for x in nb[k]:i2[k][ia,nb[k].index(x)]=pscale(-1,pmul(d[k][ib,bases[k].index(x)],inv))
  h2[k-1][ia,ib]=inv
  nd={q:p2[q-1]@d[q]@i2[q] for q in range(1,N+1)}
  np={q:p2[q]@p[q] for q in bases};ni={q:i[q]@i2[q] for q in bases}
  nh={q:h[q]+(i[q+1]@h2[q]@p[q] if q+1 in i else PMat(len(ob.get(q+1,())),len(ob[q]))) for q in bases}
  trace.append({'low':low,'high':high,'unit':pserial(unit)})
  bases,d,p,i,h=nb,nd,np,ni,nh
 return ob,bases,d,p,i,h,trace,od

def vzero(n):return tuple({} for _ in range(n))
def vbasis(n,j):return tuple(ONE if x==j else {} for x in range(n))
def vplus(a,b,scale=1):return tuple(padd(x,y,scale) for x,y in zip(a,b))
def vscale(c,a):return tuple(pscale(c,x) for x in a)
def apply(A,v):
 return tuple(__import__('functools').reduce(padd,(pmul(A[i,j],v[j]) for j in range(A.c)),{}) for i in range(A.r))
def wedge(bases,degree_a,a,degree_b,b):
 out_degree=degree_a+degree_b;out=vzero(len(bases.get(out_degree,())))
 if out_degree not in bases:return out
 where={x:i for i,x in enumerate(bases[out_degree])};z=list(out)
 for ia,ca in enumerate(a):
  if not ca:continue
  I=bases[degree_a][ia]
  for ib,cb in enumerate(b):
   if not cb:continue
   J=bases[degree_b][ib]
   if set(I)&set(J):continue
   U=tuple(sorted(I+J));sgn=(-1)**sum(x>y for x in I for y in J)
   coeff=pmono(monsub(tuple(x+y for x,y in zip(label(I),label(J))),label(U)),sgn)
   z[where[U]]=padd(z[where[U]],pmul(pmul(ca,cb),coeff))
 return tuple(z)

class Transfer:
 def __init__(self,matching=MATCHING):
  self.ob,self.rb,self.d,self.p,self.i,self.h,self.trace,self.od=contract(matching)
 def P(self,q,v):return apply(self.p[q],v)
 def I(self,q,v):return apply(self.i[q],v)
 def H(self,q,v):return apply(self.h[q],v)
 def D(self,q,v):return apply(self.d[q],v) if q else ()
 def m2(self,qa,a,qb,b):return self.P(qa+qb,wedge(self.ob,qa,self.I(qa,a),qb,self.I(qb,b)))
 def m3(self,qa,a,qb,b,qc,c):
  ia,ib,ic=self.I(qa,a),self.I(qb,b),self.I(qc,c)
  hab=self.H(qa+qb,wedge(self.ob,qa,ia,qb,ib));hbc=self.H(qb+qc,wedge(self.ob,qb,ib,qc,ic))
  first=self.P(qa+qb+qc+1,wedge(self.ob,qa+qb+1,hab,qc,ic))
  second=self.P(qa+qb+qc+1,wedge(self.ob,qa,ia,qb+qc+1,hbc))
  return vplus(vscale(-1,first),vscale((-1)**qa,second))
