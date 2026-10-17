"""Cofree-bar extension of the actual history map, with all-arity recursion."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip,sys
D=Path(__file__).resolve().parent;R=D.parents[2]
src=(R/'campaign-code/theory430/integral-history/cup_homotopy_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory430/integral-history/cup_homotopy_v1.py')};exec(src[:src.index('rows=[]')],ns)
counts,z,delta,cup,decode,bounds=[ns[k]for k in ['counts','z','delta','cup','decode','bounds']]
rows=[]
for case in [0,1]:
 data=json.loads(gzip.decompress((R/f'campaign-code/theory429/integral-history/coupling-chain-{case}-matrices-v1.json.gz').read_bytes()));F={0:decode(data['F0']).T,1:decode(data['F1']).T,2:identity_matrix(QQ,486),3:identity_matrix(QQ,324)};hh=decode(data['H0']).T
 def ff(p,a):return F[p]*a if p in F else z(p)
 def h(p,a):return hh*a if p==1 else z(p-1)
 def B(p,a,q,b):return cup(p-1,h(p,a),q,ff(q,b))+ZZ(-1)**p*cup(p,a,q-1,h(q,b))-h(p+q,cup(p,a,q,b))
 def fb(xs):
  n=len(xs);p,a=xs[0];deg=sum(t[0]for t in xs)-n+1
  if n==1:return ff(p,a)
  if n==2:
   q,b=xs[1];return ZZ(-1)**p*B(p,a,q,b)
  return ZZ(-1)**p*cup(p-1,h(p,a),sum(t[0]for t in xs[1:])-n+2,fb(xs[1:]))
 def check(xs):
  n=len(xs);deg=sum(p for p,a in xs)-n+1
  lhs=-delta(deg,fb(xs));rhs=z(deg+1)
  for i in range(1,n):
   p=sum(x[0]for x in xs[:i])-i+1;q=sum(x[0]for x in xs[i:])-(n-i)+1
   lhs+=ZZ(-1)**p*cup(p,fb(xs[:i]),q,fb(xs[i:]))
  for j,(p,a)in enumerate(xs):
   sg=ZZ(-1)**sum(t[0]-1 for t in xs[:j]);ys=xs[:j]+[(p+1,-delta(p,a))]+xs[j+1:];rhs+=sg*fb(ys)
  for j in range(n-1):
   p,a=xs[j];q,b=xs[j+1];sg=ZZ(-1)**sum(t[0]-1 for t in xs[:j]);ys=xs[:j]+[(p+q,ZZ(-1)**p*cup(p,a,q,b))]+xs[j+2:];rhs+=sg*fb(ys)
  assert lhs==rhs,(case,[p for p,a in xs],n)
  return fb(xs),lhs,rhs
 checks=[];hostiles=[]
 for n in [2,3,4,5]:
  patterns=[(1,)*n]+[tuple(0 if i==j else 2 if i==k else 1 for i in range(n))for j in range(n)for k in range(n)if j!=k]
  patterns+= [tuple(2 if i==j else 1 for i in range(n))for j in range(n)]
  for di,degs in enumerate(patterns[:16]):
   seed=di+3+case
   xs=[(p,vector(QQ,[QQ(((i+2*seed+j)*(seed+3))%17-8)/(seed+j+2)for i in range(counts[p])]))for j,p in enumerate(degs)]
   fn,lhs,rhs=check(xs);checks.append(dict(arity=n,degrees=degs,seed=seed,coefficient_nonzero=bool(fn),bar_commutator_zero=True))
   if n==3:
    # Omitting f3 leaves exactly its differential commutator contribution.
    deg=sum(degs)-2;missing=-delta(deg,fn)
    for j,(p,a)in enumerate(xs):
     sg=ZZ(-1)**sum(t[0]-1 for t in xs[:j]);missing-=sg*fb(xs[:j]+[(p+1,-delta(p,a))]+xs[j+1:])
    if missing:hostiles.append(dict(degrees=degs,first_nonzero_index=next(i for i,x in enumerate(missing)if x),exact_nonzero_value=str(next(x for x in missing if x))))
 assert hostiles,'Need a real higher-coherence hostile witness'
 one=vector(QQ,[1]*81);assert h(0,one)==z(-1)
 rows.append(dict(case=case,checks=checks,omit_arity3_hostile=hostiles[:2],all_arity2_matches_inherited_B=True,strict_unital_written_proof=True,arity3_formula='C(a,b,c)=(-1)^|a| h(a) cup B(b,c) in the conventional unsuspended signs',all_arity_shifted_recursion='f_n=b2(hbar tensor f_(n-1)) for n>=3; hbar=-s h s^-1',coefficient_guard='QQ, actual retained rational H0 and original cup, with possible negative coefficients'))
 print('case',case,'checks',len(checks),'hostiles',len(hostiles),flush=True)
out=dict(schema='Theory431OriginalHistoryAInfinity-v1',status='PASS',rows=rows,checks=sum(len(r['checks'])for r in rows),universal_proof='Define H as the (id,F)-coderivation with core hbar and higher cores zero, and F recursively by core(F-id)=core(bH+Hb). Induction in tensor length gives F-id=bH+Hb and bF=Fb. Reduced tensor coalgebra is conilpotent, so each finite tensor has finitely many terms. Actual f1 is homotopic to id; hence F is an A-infinity quasi-isomorphism. No completion/convergence or strict invertibility is inferred.',source_mechanism='1607.03654v2 AppendixA, cofree reduced bar coalgebra and suspended DGA signs; new receiver-local recursive homotopy construction',remaining='Integral/positive, cyclic, metric/filtered geometric comparison, native grammar and physical clock remain. The full original95 algebra and its distinct comparison are not supplied.',automatic_promotions=0)
(D/'ainfinity-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
