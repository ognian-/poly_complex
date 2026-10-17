"""Actual C49 equations realize the3division field of an elliptic family."""
from pathlib import Path
import json
from sage.all import *
D=Path(__file__).resolve().parent
R=PolynomialRing(QQ,names=('t','z','p','s','v','h'),order='degrevlex');t,z,p,s,v,h=R.gens()
q=v**4+6*v*v-16*t*z*v-3
I=R.ideal(z*z-(t+1)/t if False else t*z*z-t-1,t*p**3-2*t-1,t*s**3-1,q,v*h*h-t-1)
# Y includes sqrt3. Squared identity avoids losing its retained sign.
X=t*v;Ysquared=3*t*t*(v*v+1)**2*h*h/(4*z*z)
K=R.fraction_field();rhs=X**3+3*t*t*X-4*t**4*z
assert I.reduce((K(Ysquared)-rhs).numerator())==0
S=PolynomialRing(QQ,names=('t','z'));tt,zz=S.gens();F=S.fraction_field()
E=EllipticCurve(F,[3*tt*tt,-4*tt**4*zz])
U=PolynomialRing(S,'v');vv=U.gen()
psi=U(E.division_polynomial(3)(tt*vv));quartic=vv**4+6*vv*vv-16*tt*zz*vv-3
assert psi==3*tt**4*quartic
disc=quartic.discriminant();expected=-110592*(1+4*tt*tt*zz*zz)**2
assert disc==expected
u=K(2)+4*p*p/(s*s)
res=u**3-6*u*u+12*u-72-256*t*t*z*z
assert I.reduce(res.numerator())==0
assert I.reduce((K(s)-(u-2)/(4*t*p*p)).numerator())==0
# Genus7 quotient B: p^3=s^3+2,z^2=s^3+1. Cubic extension over E3
# has six simple zeros and poles of order6, hence ramification defect12.
genus_B=1+6
assert 2*49-2==8*(2*genus_B-2)
G=SL(2,GF(3)).as_permutation_group();assert G.order()==24
Q=G.sylow_subgroup(2);assert Q.order()==8 and Q.is_normal(G)
orders=sorted(ZZ(a.order())for a in Q);assert orders==[1,2,4,4,4,4,4,4]
out=dict(schema='Theory431C49FullThreeTorsion-v2',status='PASS-EXACT-IDENTITIES-PROOF-REVIEW-PENDING',
 elliptic_family='Y^2=X^3+3t^2X-4t^4z over K=C(p,z), z^2=p^3-1,t=1/(p^3-2)',
 torsion_point={'X':'t*v','Y':'sqrt(3)*t*(v^2+1)*h/(2*z)'},
 division_identity='psi3(t*v)=3t^4*(v^4+6v^2-16tzv-3)',quartic_discriminant=str(disc),
 resolvent_root='2+4p^2/s^2',recover_s='(resolvent_root-2)/(4t*p^2)',
 degree_inputs={'K_v_over_K':4,'K_s_over_K':3,'C49_over_K':24},
 candidate_full_torsion_Galois_group='SL2(F3)',group_order=24,normal_quaternion_order=8,quaternion_element_orders=list(map(int,orders)),
 quotient_equations=['p^3=s^3+2','z^2=s^3+1'],quotient_genus=7,degree8_RH_defect=0,
 proof_obligations=['Use inherited actual degree4 and24 curve maps; cubic s extension has simple zeros over E3.','Discriminant square over C and irreducible cubic resolvent force quartic splittingA4.','Weil pairing constrains full3torsion image toSL2(F3); nontrivial y extension doubles12to24.','Identify fixedQ8 field with the cubic resolvent fieldK(s), then RH proves compact degree8 cover is unramified.'],
 guards=['Characteristic0 and algebraically closed complex constantfield, not the same arithmeticGaloisgroup overQ.','Generic function fields are normalized and compactified; exceptional affine denominators are not deleted fibers.','This establishes a geometric quaternion-cover route, not an identification with the old Work2Q8 module or a literal98matrix.'],automatic_promotions=0)
(D/'c49-level3-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['status'])
