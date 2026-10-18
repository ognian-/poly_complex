"""Exact dense-neighbourhood identities along a fixed Fermat boundary curve."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
K=QuadraticField(2,'r2');r2=K.gen();R=PolynomialRing(K,names=('u','a','b','v','w'));u,a,b,v,w=R.gens();A=u*a;B=v*w;U=u**4+a**4;V=v**4+w**4;C=b**4;LL=r2*B**2;KK=r2*A**2
Q1=A-B*b*b;Q2=KK*U-C*V;Q3=KK**2-V**2+LL**2;F=u**8+a**8-b**8+v**8+w**8-1
I=R.ideal(Q1);assert I.reduce(KK-C*LL)==0
assert I.reduce(Q2-C*(LL*U-V))==0
assert R.ideal(Q1,V-LL*U).reduce(F-(1+LL**2)*(U**2-C**2-1))==0
assert R.ideal(Q1,V-LL*U).reduce(Q3-LL**2*(C**2+1-U**2))==0
P=PolynomialRing(K,names=('lam','aa','bb'));lam,aa,bb=P.gens();q=lam**4-r2*aa**4*lam**2+1;disc=q.discriminant(lam);red=P.ideal(aa**8-bb**8-1).reduce(disc)
assert red==64*(bb**8-1)**2
out=dict(schema='Theory433OcticBoundaryFourBranches-v1',status='PASS-EXACT-LOCAL-IDENTITIES',curve='x0=x3=x4=0, x1^8=x2^8+x5^8; symmetric curve x1=x3=x4=0',chart='x5=1, b=x2 nonzero, a=x1 nonzero atcurve; 1+L² aunit',relations=['K=C L moduloQ1','Q2=C(LU−V) moduloQ1','F=(1+L²)(U²−C²−1) modulo(Q1,V−LU)'],generic_normal_cone='u=0; v^4−sqrt(2)*a^4*v²w²+w^4=0',branch_polynomial=str(q),branch_discriminant_after_curve=str(red),generic_geometric_branches=4,generic_surface_multiplicity_along_each_curve=4,excluded='b=0, a=0, infinity and b^8=1 require separate local charts; no full normal-cone/Segre correction computed',primitive_class_nonzero_proved=False,automatic_promotions=0)
(D/'octic-local-branch-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
