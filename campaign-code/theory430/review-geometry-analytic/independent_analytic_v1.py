from sage.all import *
from pathlib import Path
import json,mpmath as mp,sys
D=Path(__file__).parent;mp.mp.dps=70;rows=[];R=RealBallField(192)
def read(n):return json.load(open(D/(n+'-changed-output-v1.json')))
def contains(n,ball,val):
 b=R(ball);x=RealField(220)(str(val));assert b.lower()<=x<=b.upper(),(n,ball,str(val));rows.append(dict(name=n,value=mp.nstr(val,55),inside_producer_interval=True))
# Direct expectation with integrable split at its logarithmic singularity independently checks Ei convention.
def Ap(a):return 2*mp.log(a)-mp.exp(-a)*mp.ei(a)+mp.exp(a)*mp.e1(a)+2*mp.euler
for a in [mp.mpf(1)/8,mp.mpf(3)/2,mp.mpf(5)]:
 v=mp.quad(lambda r:mp.exp(-r)*mp.log(abs(1-a*a/(r*r))),[0,a,a+1,mp.inf]);err=abs(v-Ap(a));assert err<mp.mpf('1e-60');rows.append(dict(name='Thorin-boundary-expectation-a'+str(a),absolute_error=str(err)))
# Independent high precision positive inversion using real E1/Ei and untruncated integration.
a=mp.mpf(3)/4;x=mp.mpf(3)/2
def ker(z,j):
 if z==0:return mp.mpf(0)
 tt=4*z*z/3
 return (8*z/(3*mp.pi))*tt**j*mp.exp(-x*tt-a*Ap(z))*mp.sin(mp.pi*a*(-mp.expm1(-z)))
f=mp.quad(lambda z:ker(z,0),[0,mp.mpf(1)/4,1,4,10,mp.inf]);f1=-mp.quad(lambda z:ker(z,1),[0,mp.mpf(1)/4,1,4,10,mp.inf]);data=read('gamma');contains('changed-Thorin-density',data['actual_density'],f);contains('changed-Thorin-score',data['actual_base_score'],f1/f)
# Exact Gamma/Beta identity independently numerical at altered differential scale5/3.
cm=read('cm');om=(mp.mpf(5)/3)*mp.beta(mp.mpf(1)/6,mp.mpf(1)/2)/3;contains('scaled-real-CM-period',cm['real_closed_oval_period'],om)
# CDF via a different incomplete-gamma implementation.
bits=read('bits');cdf=mp.gammainc(mp.mpf(7)/3,0,mp.mpf(5)/2)/mp.gamma(mp.mpf(7)/3);lo,hi=map(QQ,bits['CDF_interval']);assert mp.mpf(str(lo.numerator()))/int(lo.denominator())<cdf<mp.mpf(str(hi.numerator()))/int(hi.denominator());rows.append(dict(name='changed-GammaCDF-independent-specialfunction',inside_interval=True))
# Full reset/dephasing derivative reconstructed from the actual evolving state spectrum.
d=mp.mpf(1)/100;w=mp.mpf(9)/20;q=mp.mpf(2)/5;lam=mp.mpf(17)/10;norm=2+25*d*d;b=1/norm
HQ=lambda t:sum((b+sgn*d*mp.exp(-lam*t)/(2*norm))*mp.log((b+sgn*d*mp.exp(-lam*t)/(2*norm))/b)for sgn in [-1,1])
def HH(t):
 ww=q+(w-q)*mp.exp(-t)
 return ww*mp.log(ww/q)+(1-ww)*mp.log((1-ww)/(1-q))+HQ(t)
np=read('npt');ep=-mp.diff(HH,0);contains('changed-NPT-full-semigroup-production',np['full_production'],ep);contains('changed-NPT-quotient',np['quotient'],ep/HH(0));assert QQ(np['strict_NPT_determinant'])<0
# Actual unequal PF head constants imported only as receiver input, numerical entropy differentiation is independent.
sys.path.insert(0,str(Path('campaign-code/theory430/analytic').resolve()));import entropy_boundary_v1 as old
p=mp.mpf(str(old.old.pi[3].numerator()))/int(old.old.pi[3].denominator());q=mp.mpf(str(old.old.pi[79].numerator()))/int(old.old.pi[79].denominator());data=read('entropy');lam=mp.mpf(str(R(data['actual_decay_eigenvalue']).center()));tt=mp.mpf(1)/64
# The ball center is more than enough at stated70digit reconstruction except comparison uncertainty; compare numeric residual instead of claiming rigor.
def ent(t):
 gg=mp.sqrt((p-q)**2+4*p*q*mp.exp(-2*lam*t));rr=[(p+q-gg)/2,(p+q+gg)/2]
 return sum(v*mp.log(v)for v in rr)-p*mp.log(p)-q*mp.log(q)
prod=-mp.diff(ent,tt);receipt=R(data['positive_time_production']);assert abs(prod-mp.mpf(str(receipt.center())))<mp.mpf('1e-48');rows.append(dict(name='nonfaithful-family-positive-time-derivative',absolute_difference=str(abs(prod-mp.mpf(str(receipt.center())))),authority='independent numerical reconstruction, receiver lambda ball center'))
(D/'independent-analytic-output-v1.json').write_text(json.dumps(dict(status='PASS',checks=rows,automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows),'independent analytic checks')
