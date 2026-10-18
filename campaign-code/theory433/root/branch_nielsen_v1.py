"""Finite exact normal-form enumeration; local inertia proof is a separate input."""
from itertools import product
from pathlib import Path
import json
D=Path(__file__).resolve().parent
Q=list(product((1,-1),range(-1,3)))
def qm(a,b):
 s,i=a;t,j=b
 if i==-1:return (s*t,j)
 if j==-1:return (s*t,i)
 if i==j:return(-s*t,-1)
 return ((-1 if j==(i+1)%3 else 1)*s*t,3-i-j)
def rot(q,e):return(q[0],(q[1]+e)%3 if q[1]>=0 else -1)
G=[(s,j,e,c,f)for(s,j),e,c,f in product(Q,range(3),range(3),range(2))]
one=(1,-1,0,0,0)
def mul(a,b):
 s,j=qm(a[:2],rot(b[:2],a[2]));f=a[4]+b[4]
 return(s*(-1 if f>=2 else 1),j,(a[2]+b[2])%3,(a[3]+b[3])%3,f%2)
def power(a,n):
 r=one
 for _ in range(n):r=mul(r,a)
 return r
inv={a:next(b for b in G if mul(a,b)==one)for a in G}
def order(a):return next(k for k in range(1,145)if power(a,k)==one)
def conj(g,a):return mul(mul(g,a),inv[g])
def cl(a):return {conj(g,a)for g in G}
def generate(xs):
 out={one};todo=[one]
 while todo:
  a=todo.pop()
  for x in xs:
   b=mul(a,x)
   if b not in out:out.add(b);todo.append(b)
 return out
eta=(1,-1,1,0,0);kap=(1,-1,2,1,0);phi=(1,-1,0,0,1);g0=(1,0,0,0,0)
a0=eta;b0=kap;c0=mul(phi,g0);d0=inv[mul(mul(a0,b0),c0)]
assert len(G)==len(set(G))==144
assert all(mul(mul(a,b),c)==mul(a,mul(b,c))for a in G for b in G for c in G)
classes=list(map(cl,(a0,b0,c0,d0)));valid=[];non_generating=0
for a,b,c in product(*classes[:3]):
 d=inv[mul(mul(a,b),c)]
 if d in classes[3]:
  if len(generate((a,b,c)))==144:valid.append((a,b,c,d))
  else:non_generating+=1
unseen=set(valid);orbits=[]
while unseen:
 x=min(unseen);o={tuple(conj(g,a)for a in x)for g in G};assert o<=set(valid)
 orbits.append(dict(representative=x,size=len(o)));unseen-=o
for representative,C in zip((a0,b0,c0,d0),classes):
 assert {g for g in G if g[2:]==representative[2:] and order(g)==order(representative)}==C
out=dict(schema='Theory433ExactNielsenEnumeration-v1',status='PASS-EXACT-FINITE-ENUMERATION',group_order=144,normal_form='q eta^e z^c phi^f; g_jg_(j+1)=-g_(j+2); z=eta*kappa',orders=list(map(order,(a0,b0,c0,d0))),class_sizes=list(map(len,classes)),representative=(a0,b0,c0,d0),generating_product_one_tuples=len(valid),non_generating_product_one_tuples=non_generating,inner_orbits=orbits,phi_order=order(phi),local_inertia_identification_requires_written_proof=True,original98_marking=False,automatic_promotions=0)
(D/'branch-nielsen-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
