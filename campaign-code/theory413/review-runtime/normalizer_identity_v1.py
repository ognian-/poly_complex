from sage.all import RealBallField,ComplexBallField,QQ
from independent_runtime_review_v1 import ROOT,D,P,read,pin,dump,need,module
m=module('campaign-code/theory412/analytic/regularized_normalizer_v1.py','oldnorm')
x=read(D/'normalizer-identity-input-v1.json');u=QQ(x['request']['u']);closed=1-(-u*m.psi(m.C(1),False)).exp().real();got=m.R(x['response']['value_ball']);need(got.overlaps(closed),'a1 exact identity enclosure overlap');need(got.rad()<QQ(x['request']['absolute_error']),'certified radius');need(got.lower()>0 and got.upper()<1,'positive selected probability')
# Independent real quadrature is a nonrigorous cross-check of the closed kernel,
# distinct from the service contour and not promoted to interval proof.
import mpmath as mp
mp.mp.dps=60
b=mp.mpf(3)/4
psi=mp.quad(lambda y:mp.exp(-y)*mp.log(1+b/y**2)/2,[0,mp.mpf('0.001'),mp.mpf('.1'),1,4,16,mp.inf])
val=1-mp.exp(-mp.mpf(u.numerator())/int(u.denominator())*psi)
need(got.lower() <= m.R(str(val)).lower() and m.R(str(val)).upper() <= got.upper(),'independent real quadrature agreement')
dump(D/'normalizer-closed-check-v1.json',dict(schema='Theory413IndependentNormalizerIdentity-v1',status='PASS',automatic_promotions=0,request=x['request'],response=pin(D/'normalizer-identity-input-v1.json'),enclosure=str(got),exact_identity='Z_1(u)=1-exp(-u Psi(1))',identity_ball=str(closed),independent_real_integral=str(val),numeric_real_integral_not_certified=True,shared_kernel_qualification='The certified identity reuses the already pinned Psi implementation, but no inverse contour or subtracted masses. The independent real expectation quadrature is numerical corroboration only.',original_clock_retained=True,general_a_proof_not_replaced=True))
print('PASS',got,closed)
