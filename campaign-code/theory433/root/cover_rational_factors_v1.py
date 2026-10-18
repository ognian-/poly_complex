"""Rational exact deck projectors and minimal isogeny-factor dimensions."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
# The actual CW computation is a necessary changed input; reuse definitions up to output.
src=(D/'cover_hodge_character_v1.py').read_text();exec(src[:src.index('out=dict(schema=')])
autos=[K.hom([K.gen()**u],K)for u in (1,5,7,11)]
bychar={tuple(ch):i for i,ch in enumerate(chars)};unseen=set(range(len(reps)));factors=[];projs=[]
for idx in range(len(reps)):
 if idx not in unseen:continue
 orb=sorted({bychar[tuple(sig(x)for x in chars[idx])]for sig in autos});unseen-=set(orb)
 name,dim,c=reps[idx];field_degree=len(orb);mult=rows[idx]['H1_complex_multiplicity'];assert all(rows[j]['H1_complex_multiplicity']==mult for j in orb)
 # Exact character field determined by fixed Galois automorphisms; explicit matrix models split it.
 fixed=[u for u,sig in zip((1,5,7,11),autos)if all(sig(x)==x for x in chars[idx])]
 field='Q'if field_degree==1 else('Q(i)'if fixed==[1,5]else'Q(zeta3)'if fixed==[1,7]else'Q(zeta12)'if field_degree==4 else'UNEXPECTED')
 assert field!='UNEXPECTED'
 # Actual displayed spin matrices have entries in Q(i), with twists adjoining precisely remaining character values.
 coeff=[QQ(QQ(dim)/144*sum(chars[j][G.index(inv[g])]for j in orb))for g in G]
 def convolution(a,b):
  out=[QQ(0)]*144
  for ia,x in enumerate(a):
   if x:
    for ib,y in enumerate(b):
     if y:out[G.index(mul(G[ia],G[ib]))]+=x*y
  return out
 assert convolution(coeff,coeff)==coeff
 # Character orthogonality proves all cross-products zero and identity sum; explicit own-square hostile check above.
 actualdim=QQ(field_degree*dim*mult)/2;minimal=QQ(field_degree*mult)/2;assert actualdim in ZZ and minimal in ZZ
 row=dict(id='rational-'+str(len(factors)),complex_ids=[reps[j][0]for j in orb],complex_dimension=dim,character_field=field,field_degree=field_degree,Schur_index=1,H1_multiplicity=mult,isotypic_abelian_dimension=int(actualdim),minimal_factor_dimension=int(minimal),power=dim,central_projector=[str(x)for x in coeff])
 factors.append(row);projs.append(coeff)
assert [sum(p[i]for p in projs)for i in range(144)]==[QQ(g==one)for g in G]
active=[r for r in factors if r['H1_multiplicity']]
assert sum(r['isotypic_abelian_dimension']for r in active)==49
assert max(r['minimal_factor_dimension']for r in active)<=4
assert all(r['character_field']in('Q(i)','Q(zeta12)')for r in active if r['minimal_factor_dimension']==4)
F=CyclotomicField(15);P=PolynomialRing(F,'T');T=P.gen();assert not (T*T+1).roots()
type_set={1,2,4,7};units=[a for a in range(1,15)if gcd(a,15)==1];assert [a for a in units if {a*b%15 for b in type_set}==type_set]==[1]
out=dict(schema='Theory433C49RationalGroupAlgebra-v1',status='PASS-EXACT-RATIONAL-PROJECTORS',factors=factors,active_factor_count=len(active),Jacobian_dimension=49,all_Schur_indices_one='Explicit linear,tetrahedral and2by2spin models over the exact character fields; written proof required.',target=dict(curve='y²=x^15−1',primitive_dimension=4,CM_type=sorted(type_set),type_stabilizer=[1],endomorphism_field='Q(zeta15)',contains_i=False),conclusion='Hom^0(J(C49),A15_primitive)=Hom^0(A15_primitive,J(C49))=0, subject to written geometric and CM/group-algebra proof; no higher-tensor exclusion.',original98_integral_marking=False,automatic_promotions=0)
(D/'cover-rational-factors-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps([{k:v for k,v in r.items()if k!='central_projector'}for r in active],indent=2))
