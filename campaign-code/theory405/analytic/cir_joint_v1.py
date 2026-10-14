"""The actual stopped CIR has a JOINT two-clock Bessel transform."""
from sage.all import QQ, RealBallField, ComplexBallField, RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(240);C=ComplexBallField(240);I=RealIntervalField(240)
def enc(v):
 x=I(v);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def joint(a,z,B,lam,q):
 a,z,B,lam,q=map(R,(a,z,B,lam,q))
 assert a>0 and z>a and B>z and lam>=0 and q>=0
 h0=a*(B-z)/(z*(B-a))
 if lam==0:
  nu=(1+16*q).sqrt();rp=(-1+nu)/2;rm=(-1-nu)/2
  h=(z**rp*B**rm-z**rm*B**rp)/(a**rp*B**rm-a**rm*B**rp)
  return h/h0
 k=lam.sqrt();nu=(R(1)/4+4*q).sqrt()
 def f(x):
  v=C(x*k).bessel_I(C(nu))*C(B*k).bessel_K(C(nu))-C(x*k).bessel_K(C(nu))*C(B*k).bessel_I(C(nu))
  assert v.imag().contains_zero()
  return v.real()/x.sqrt()
 return f(z)/f(a)/h0
rows=[]
for a,z,B in [(QQ(1)/3,QQ(1),QQ(2)),(QQ(1)/5,QQ(3)/4,QQ(3)/2),(QQ(1)/9,QQ(1),QQ(2))]:
 for lam,q in [(QQ(1)/8,QQ(1)/7),(QQ(1)/2,QQ(2)/5)]:
  v=joint(a,z,B,lam,q);p=joint(a,z,B,lam,0);r=joint(a,z,B,0,q);prod=p*r
  assert v>0 and v<p and v<r and v<1
  assert not (v-prod).contains_zero()
  rows.append(dict(a=str(a),z=str(z),B=str(B),lambda_physical=str(lam),q_angular=str(q),joint=enc(v),physical=enc(p),angular=enc(r),joint_minus_product=enc(v-prod),independence_rejected=True))
out=dict(schema='Theory405JointStoppedCIR-v1',automatic_promotions=0,checks=rows,
 receiver='Actual b=0,A=3/2 CIR, z=2sqrt(X), 0<a<z<B, stopped on exit, conditioned on lower exit; physical tau and angular integral_0^tau dt/X_t on the same path.',
 formula='J(lambda,q)=F(z)/F(a)/h0(z), h0=a(B-z)/(z(B-a)), F(x)=x^-1/2[I_nu(sqrt(lambda)x)K_nu(sqrt(lambda)B)-K_nu(sqrt(lambda)x)I_nu(sqrt(lambda)B)], nu=sqrt(1/4+4q). The lambda=0 formula uses exponents(-1+-sqrt(1+16q))/2.',
 proof='The transformed generator is d²/dz²+2/z d/dz. Substitution h=z^-1/2 v(sqrt(lambda)z) gives the modified Bessel equation with nu²=1/4+4q. Boundary values h(a)=1,h(B)=0 and Feynman-Kac on compact [a,B] identify the numerator expectation. Divide by h0 for conditioning. The Wronskian and maximum principle give the nonvanishing denominator and unique positive solution.',
 endpoint='For every q>0 and lambda>=0 the conditioned joint transform tends zero as a goes to zero, because h(a) grows as a^(-1/2-nu) while h0 is order a. For q=0 it has the earlier strictly positive physical limit.',
 source=dict(urls=['https://dlmf.nist.gov/10.25','https://dlmf.nist.gov/10.28'],version='DLMF 1.2.8 (2026-09-15)',mechanism='Modified Bessel equation and fundamental pair, realized on the actual CIR two-potential receiver.'),
 guards=['No independent clock factorization: six interval-separated joint-minus-product controls reject it.','This is the actual stopped CIR pair, not an identification with the original geometric force, initialized event or seven-rule recorder.','Real positive endpoints and nonnegative Laplace parameters are mandatory; lower endpoint zero is only a limit.'],native_ports=0)
(D/'cir-joint-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS six certified joint transforms and six independence falsifiers')
