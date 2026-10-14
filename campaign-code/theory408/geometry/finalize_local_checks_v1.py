from sage.all import *
import json,pathlib,hashlib,subprocess
D=pathlib.Path(__file__).parent
# The old root count is strengthened with an actual derivative check.
p=D/'common-field-output-v1.json';a=json.loads(p.read_text());R=PolynomialRing(QQ,'x');F=GF(4177);RF=PolynomialRing(F,'x')
for r in a['rows']:
 f=R(r['polynomial']); ff=RF(f); roots=ff.roots(multiplicities=False)
 assert all(ff.derivative()(x)!=0 for x in roots)
 r['all_displayed_residue_roots_simple']=True;r['matching_prime_derivatives']={str(x):int(ff.derivative()(F(x))) for x in r['matching_g382_g3_roots']}
p.write_text(json.dumps(a,indent=2)+'\n')
# Verify the two displayed ambient isomorphisms, retaining their field choices.
Q=PolynomialRing(QQ,'k');K=NumberField(Q.gen()**2+3,'k');k=K.gen();R=PolynomialRing(K,names=('t','z','u'));t,z,u=R.gens();P=t*z*(t*t-z*z)*(t*t-z*z/9);g2=1/(108*k)
assert g2*((z+k*t)**6-(z-k*t)**6)==P
Q=PolynomialRing(QQ,'T');T=Q.gen();Eplus=(T+2)*(T**3-3*T-QQ(5)/2)
assert 3*Eplus/(T+2)**4==(-QQ(27)/2)*(1/(T+2)-QQ(2)/3)**3-1
(D/'special-isomorphism-output-v1.json').write_text(json.dumps({'schema':'Theory408SpecialAmbientIsomorphismCheck-v1','S_polynomial_identity':True,'A_rational_identity':True,'normalization_notation':'U in the isomorphism is named u in the normalized Fermat ambient coordinate ring.','choice':'g^2=1/(108k), h0^6=-g^2, k^2=-3; kappa^3=-27/2, sqrt3^2=3.','one_common_ring_supplied':False,'automatic_promotions':0},indent=2)+'\n')
print('PASS common prime simple and both special ambient isomorphisms')
