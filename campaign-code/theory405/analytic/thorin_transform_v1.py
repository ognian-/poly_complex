"""Certified original law transform and a bounded-observer parameter chart."""
from sage.all import QQ, RealBallField, RealIntervalField, matrix
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(240);I=RealIntervalField(240)
def enc(x):
 x=I(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def F(x):
 u=R(x).sqrt();return 2*(u.log()+R.euler_constant()-u.cos()*u.Ci()-u.sin()*(u.Si()-R.pi()/2))
def J(u):
 u=R(u);return u.sin()*u.Ci()-u.cos()*(u.Si()-R.pi()/2)
def L(c,alpha,b):return (-R(alpha)*F(R(b)*c)).exp()
rows=[]
for alpha,b in [(QQ(5)/2,QQ(3)/4),(QQ(7)/3,QQ(2)/5),(QQ(11)/4,QQ(5)/3)]:
 cs=[QQ(1)/3,QQ(5)/4]
 means=[L(c,alpha,b) for c in cs]
 # Derivative of F(bc) with respect to b is c J(sqrt(bc))/sqrt(bc).
 Dm=matrix(R,[[ -means[k]*F(R(b)*c),-means[k]*alpha*c*J((R(b)*c).sqrt())/(R(b)*c).sqrt()] for k,c in enumerate(cs)])
 cov=matrix(R,2,2,lambda i,j:L(cs[i]+cs[j],alpha,b)-means[i]*means[j])
 metric=Dm.transpose()*cov.inverse()*Dm
 assert not Dm.det().contains_zero() and cov.det()>0 and metric.det()>0
 # Independent copies have zero covariance; same-copy covariance is positive.
 assert cov[0,1]>0
 rows.append(dict(alpha=str(alpha),b=str(b),observation_parameters=list(map(str,cs)),means=list(map(enc,means)),parameter_Jacobian=[[enc(x) for x in row]for row in Dm],Jacobian_determinant=enc(Dm.det()),same_copy_covariance=[[enc(x) for x in row]for row in cov],covariance_determinant=enc(cov.det()),bounded_observer_information=[[enc(x) for x in row]for row in metric],information_determinant=enc(metric.det())))
out=dict(schema='Theory405OriginalThorinBoundedObserverChart-v1',automatic_promotions=0,checks=rows,
 receiver='Original k=1,r=2 time-five Thorin family, Y exponential(1), -log L(c)=alpha E log(1+bc/Y²), alpha,b>0.',
 exact_transform='Set u=sqrt(bc), J(u)=sin(u)Ci(u)-cos(u)(Si(u)-pi/2), F(bc)=2[log u+EulerGamma-cos(u)Ci(u)-sin(u)(Si(u)-pi/2)]. Then L(c)=exp(-alpha F(bc)) for c>0.',
 proof='The Laplace representation of J is integral_0^infinity exp(-u t)/(1+t²)dt. Differentiate the displayed F using Ci prime=cos(u)/u and Si prime=sin(u)/u: dF/du=2J. Its limit at zero is zero. This identifies the original positive-Fubini transform, including branch and constant. Arb evaluates the special functions with real positive arguments.',
 novelty='Two finite bounded observations exp(-c1 X), exp(-c2 X), rather than asymptotic endpoints, now have a certified nonsingular parameter Jacobian at three actual positive parameter pairs. The inverse-function theorem gives local parameter identifiability there. The same-copy covariance-weighted matrix Dm^T Cov^-1 Dm is strictly positive.',
 guards=['This is a local two-parameter chart with k=1,r=2 fixed, not global/noisy identifiability of all parameters.','The bounded-observer information matrix is not automatically the full Fisher information or original RKHS metric.','An exact Ci/Si Laplace transform does not imply a finite Gamma-product Mellin transform or a whole-law Fox-H formula.','Negative c, c=0 derivative substitution and independent-copy covariance substitution are ineligible.','Original physical observation and seven-rule random-stream realization remain pending.'],native_ports=0,
 sources=[dict(path='../poly-assist/sources/arxiv/2609.24681v1/source/main.tex',mechanism='Damped Stein/Thorin transform differentiation on the same original law'),dict(url='https://dlmf.nist.gov/6.2',mechanism='Sine/cosine integral definitions and branches'),dict(url='https://dlmf.nist.gov/6.7',mechanism='Auxiliary Laplace integral')])
(D/'thorin-transform-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 3 original-law finite-observer charts with certified positive information')
