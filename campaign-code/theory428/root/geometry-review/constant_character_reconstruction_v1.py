"""Independent character/parity reconstruction of the full-base constant kernel.

No Taylor coefficients, Pochhammer grouping, or author jet implementation used.
We use completeness of a central standard-monomial F3 frame locally and the
nonzero Griffiths reduction coefficient for allowed residue complements.
"""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
R=PolynomialRing(QQ,'a');K=NumberField(R.gen()**4+2,'a');a=K.gen();Q=PolynomialRing(K,'z');E=K.extension(Q.gen()**2-a*a*Q.gen()-1,'z')
x=json.load(open('campaign-code/theory427/root/octic-projected-ideals-output-v1.json'))
polys=[{tuple(p):E(c) for p,c in row['full_primitive_polynomial']} for row in x['cycle_equations']]
monomials=sorted(set().union(*(set(p)for p in polys)))
def rationalize(rows):
 ans=[]
 for row in rows:
  expanded=[]
  for c in row:
   cc=(list(E(c))+[K(0)]*2)[:2]
   expanded.append(sum([(list(q)+[QQ(0)]*4)[:4]for q in cc],[]))
  ans.extend([[expanded[j][i]for j in range(len(row))]for i in range(8)])
 return matrix(QQ,ans)
allrows=[];constraints=[];protected=[];details=[]
for p in monomials:
 row=[f.get(p,0)for f in polys];allrows.append(row)
 hits=[]
 for i in [0,1]:
  for j in [0,1]:
   increments=(4*i,4*i,0,4*j,4*j,0)
   m=tuple((6-p[r]-increments[r])%8 for r in range(6))
   if max(m)<=6 and sum(m)in [2,10]:hits.append(dict(i=i,j=j,pole=(sum(m)+6)//8,monomial=m))
 if hits:constraints.append(row)
 else:protected.append(tuple(v+1 for v in p))
 details.append(dict(class_monomial=p,forbidden_F3_hits=hits,persistent=not hits))
A=rationalize(allrows);B=rationalize(constraints)
assert A.rank()==36 and B.rank()==26
result=dict(schema='Theory428IndependentOcticParityReconstruction-v1',status='PASS',method='Four parity classes and exact residue complement criterion, without jet/Pochhammer implementation',all_class_rank=int(A.rank()),nonpersistent_rank=int(B.rank()),constant_class_dimension=int(A.rank()-B.rank()),protected_complex_characters=protected,details=details,coefficient_kernel=[list(map(str,v))for v in B.right_kernel().basis()],automatic_promotions=0,full_parent_closed=False)
(D/'constant-character-reconstruction-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k]for k in ['status','all_class_rank','nonpersistent_rank','constant_class_dimension','protected_complex_characters']}))
