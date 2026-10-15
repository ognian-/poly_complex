"""Independent polynomial quotient verification and alternate-prime ideal audit."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,time,hashlib
D=Path(__file__).parent;R=D.parents[2];start=time.time();out={}
# Differential verified by polynomial reduction, without function-field derivation.
P=PolynomialRing(QQ,names=('d','z','x'));d,z,x=P.gens();I=P.ideal([d**4-2*d**2+2,z**8-x**8-1]);T=d*z**2;X=2*x*x*(2*x**4+d**4);Y=4*x*(z**4+d**2*x*x)*(2*x**4+d**4)
# Clear z^7 in the implicit derivative z'=x^7/z^7, then z^6 on the RHS.
der_num=lambda a:a.derivative(x)*z**7+a.derivative(z)*x**7
N=T*der_num(X)-2*X*der_num(T)
assert I.reduce(z**6*N-Y*z**7*(d*z**4-d**3*x*x))==0
assert I.reduce(Y**2-X**3-8*X**2*T**2-8*X*T**4)==0
# Hostile: erase the second holomorphic character.
assert I.reduce(z**2*N-Y*z**7*d)!=0
out['octic']=dict(actual_weighted_curve_equation=True,implicit_differential_identity=True,second_holomorphic_character_essential=True,degree6_origin_eigen_norm=6,authority='Polynomial identities plus separately reviewed graph pairing and geometric quotient-degree inputs.')
# Exact containment of every inherited generator via a different normal-form ring.
old=json.load(open(R/'campaign-code/theory417/geometry/mixed-normal-charts-output-v1.json'))
Pz=PolynomialRing(QQ,'z');F=NumberField(Pz.gen()**2+Pz.gen()+1,'z');Pc=PolynomialRing(F,'c');K=F.extension(Pc.gen()**3-3,'c');cc=K.gen();zz=K(F.gen())
Ka=K.absolute_field('a'); from_absolute,to_absolute=Ka.structure(); S=PolynomialRing(Ka,12,'s');s=S.gens();mats=[matrix(K,f['diagonal_quadric_matrix']).apply_map(to_absolute) for f in old['factors']]; cc=to_absolute(cc);zz=to_absolute(zz)
rels=[sum(mats[h][j,i]*s[4*h+i]**2 for i in range(4)) for h in range(3) for j in range(2)];Q=S.ideal(rels)
chars=list(product([0,1],repeat=2));secs=[a for a in product(range(4),repeat=3) if all(sum(chars[a[i]][h] for i in range(3))%2==0 for h in range(2))];images=[prod(s[4*h+a[h]] for h in range(3)) for a in secs]
Exact=PolynomialRing(QQ,names=('c','z')+tuple('X'+str(i) for i in range(16)));gens=[];exps=[]
for deg in [2,3]:
 a=json.load(open(R/f'campaign-code/theory418/geometry/mixed-projective-degree{deg}-equations-v1.json'))
 for v in a['equations']:
  f=Exact(v); exps.append(f);im=sum(Ka(v)*cc**e[0]*zz**e[1]*prod(images[i]**e[i+2] for i in range(16)) for e,v in f.dict().items());assert Q.reduce(im)==0
print('exact containment',len(exps),flush=True)
# Choose another completely split coefficient place and exclude all factor minors.
for p in prime_range(107,500):
 k=GF(p);cr=[v for v in k if v**3==3];zr=[v for v in k if v*v+v+1==0]
 if not cr or not zr:continue
 def embF(v):return sum(k(a)*zr[0]**i for i,a in enumerate(F(v).list()))
 def emb(v):return sum(embF(a)*cr[0]**i for i,a in enumerate(from_absolute(v).list()))
 try:mm=[a.apply_map(emb) for a in mats]
 except (ZeroDivisionError,TypeError):continue
 if any(a.matrix_from_columns([i,j]).det()==0 for a in mm for i in range(4) for j in range(i+1,4)):continue
 break
A=PolynomialRing(k,16,'X');xx=A.gens();gs=[sum(k(v)*cr[0]**e[0]*zr[0]**e[1]*prod(xx[i]**e[i+2] for i in range(16)) for e,v in f.dict().items()) for f in exps]
J=A.ideal(gs);gb=J.groebner_basis(algorithm='libsingular:std');ps=PowerSeriesRing(QQ,'t',default_prec=7)(J.hilbert_series());dims=[int(ps[n]) for n in range(2,6)];assert dims==[128,432,1024,2000]
quad=PowerSeriesRing(QQ,'t',default_prec=4)(A.ideal(gs[:8]).hilbert_series());assert quad[3]==688
out['mixed_ideal']=dict(exact_characteristic_zero_containment_count=len(exps),alternate_prime=int(p),alternate_residue_c=int(cr[0]),alternate_residue_z=int(zr[0]),independent_groebner_algorithm='libsingular:std',groebner_size=len(gb),degree2_to5_quotient_dimensions=dims,minimal_cubic_number=256,all_factor_minors_nonzero=True,authority='The characteristic-zero ideal equality additionally uses the separately reviewed 5-regularity argument and inherited closed immersion/degree2,3 generation.')
out.update(schema='Theory419IndependentOcticIdealReview-v1',status='PASS-INDEPENDENT-EXACT-COMPUTATION',automatic_promotions=0,seconds=time.time()-start)
(D/'independent-octic-ideal-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
