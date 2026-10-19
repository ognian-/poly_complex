from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;Root=D.parents[2]
K=CyclotomicField(3);z=K.gen();R=PolynomialRing(K,'t,c,k');t,c,k=R.gens();I=R.ideal(t**4-8*t**2+4,c**3-3,k**2-z*c*t);F=R.fraction_field();w=k**2;ww=z**2*w;Z=-(t**4-4)/(3*t**2)
d1=Z*(2*c/3)*(w-c*t)/w**2;d2=Z*(2*c/3)*(ww-c*t)/ww**2
A=matrix(F,[[1,0,1,0],[0,k,0,z*k],[d1,0,d2,0],[0,1,0,1]])
det=A.det();assert I+R.ideal(det.numerator())==R.ideal(1) and I+R.ideal(det.denominator())==R.ideal(1)
# independently reconstruct actual localized octic ideals from pinned generators
p=Root/'campaign-code/theory433/root/octic-diagonal-base-output-v1.json';data=json.loads(p.read_text());E=CyclotomicField(8);q=E.gen();P=PolynomialRing(E,6,'x');x=P.gens();I0=P.ideal([P(a)for a in data['surface_generators']]);J0=P.ideal([P(a)for a in data['universal_base_generators']]);S=PolynomialRing(E,'u,a,b,v,w');u,a,b,v,w=S.gens();chart=P.hom([u,a,b,v,w,1],S);eq=u**8+a**8-b**8+v**8+w**8-1
loc=lambda J:J.saturation(S.ideal(a*b))[0]
assert loc(S.ideal([chart(g)for g in J0.gens()]))==loc(S.ideal(eq,u,v*w,v**4,w**4))
phases=[]
for r in [1,2,4,7]:
 tr=P.hom([q**r*x[0],*x[1:]],P)
 assert loc(S.ideal([chart(g)for g in I0.gens()]+[chart(tr(g))for g in I0.gens()]))==loc(S.ideal(eq,u,v*w,v**4+w**4));phases.append(r)
print('PASS actual sameW transverse determinant, saturated octic actual localization all4phases')
(D/'receiver-checks-output-v1.json').write_text(json.dumps({'authority':'independent exact receiver reconstruction; advisory','automatic_promotions':0,'sameW_actual_tangent_matrix_determinant_unit':True,'octic_actual_saturated_base_localization':True,'actual_pair_phases':phases,'source_input_sha256':hashlib.sha256(p.read_bytes()).hexdigest()},indent=2)+'\n')
