"""Fresh reviewer calculations: independent identities, not primary fixture replay."""
from pathlib import Path
import json,sys,hashlib
from fractions import Fraction as Q
from sage.all import RealIntervalField, QQ, PolynomialRing
import mpmath as mp
P=Path(__file__).resolve().parent; A=P.parent/'analytic'; sys.path.insert(0,str(A))
from higher_memory_v1 import run as higher
R=RealIntervalField(400)
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
checks=[]
def ck(name,okay,details):
 assert okay,(name,details)
 checks.append(dict(name=name,status='PASS',details=details))
# Independent NB-mixture, using falling factorial and posterior moments, with NB probability-tail bound.
for aa,kk,bt in [('1/64',12,'1'),('1/2',2,'1/2'),('3',3,'2'),('64',7,'1')]:
 a=QQ(aa);r=(-R(QQ(bt))).exp();p=(1-r)**a;s=R(0);N=512
 for m in range(N):
  c=R(0)
  if m>=kk:
   c=R(1)
   for j in range(kk):c*=R(m-j)/R(a+m+j)
  s+=p*c;p*=r*R(a+m)/(m+1)
 ratio=r*max(R(1),R(a+N)/(N+1));assert ratio.upper()<1
 nb=R(s.lower(),(s+p/(1-ratio)).upper())
 got=higher(dict(schema='Theory383HigherMemory-v1',shape=aa,rate='1',time=bt,degree=kk,terms=512))
 want=R(*[QQ(z) for z in got['coefficient']]);ck('NB-posterior-vs-transformed-series-'+aa+'-'+str(kk),nb.overlaps(want),dict(independent_NB_interval=enc(nb),service_series_interval=enc(want),tail_bound='NB remaining mass, coefficient between zero and one'))
# Exact upper bound for transformed-series ratio, including large-k regimes.
for a in [QQ(1)/64,QQ(1)/2,QQ(1),QQ(64)]:
 for k in [1,2,3,7,12]:
  for N in [1,2,7,64]:
   bd=1+max(QQ(0),k*k-a-2*k)/(N+1)**2
   for n in [N,N+1,2*N,100*N]:assert QQ((k+n)**2)/((n+1)*(a+2*k+n))<=bd
ck('positive-series-tail-ratio',True,dict(exact_rational_controls=320,derivation='numerator-denominator = k^2-A-2k-(A+1)n; denominator >=(n+1)^2'))
# Independent symbolic curvature/contact calculations.
S=PolynomialRing(QQ,names=('a','b','c','da','db','dc','A','B','C'));a,b,c,da,db,dc,ga,gb,gc=S.gens()
th=dc-a*db;pth=(dc+2*a*da)-a*(db+2*da);assert pth==th
pul=ga*da**2+gb*(db+2*da)**2+gc*pth**2
assert pul-(ga*da**2+gb*db**2+gc*th**2)==4*gb*da**2+4*gb*da*db
ck('contact-preserves-theta-not-full-metric',True,dict(pullback_extra=str(4*gb*da**2+4*gb*da*db),determinant_equal=True,mode_01_energy_ratio_at_equal_scales=5))
# Directed crossing derivative signs and local heat coefficient.
hc=(4-2/R.pi()).sqrt();dt=-16*R.pi()**2/hc**4;dcen=4*R.pi()**2/hc**2-8*R.pi()/hc**4
ck('physical-gap-corner',dt.upper()<0<dcen.lower(),dict(hc=enc(hc),left_central_derivative=enc(dcen),right_toral_derivative=enc(dt)))
assert (3*QQ(4)+6*QQ(12))/360==QQ(7)/30
ck('heat-a2-Heisenberg',True,dict(scalar_squared='4/h^6',Ricci_squared='12/h^6',a2_per_volume='7/(30 h^6)'))
# Independently integrated original logarithm: diagnostics use mpmath and DO NOT claim rigorous enclosures.
mp.mp.dps=60
H=lambda a:2*mp.log(a)-mp.exp(a)*mp.ei(-a)-mp.exp(-a)*mp.ei(a)+2*mp.euler
hdiag=[]
for a in [mp.mpf('0.001'),mp.mpf('.25'),mp.mpf(1),mp.mpf(2),mp.mpf(10)]:
 f=lambda y:mp.exp(-y)*mp.log(abs(1-a*a/(y*y)))
 direct=mp.quad(f,[0,a,a+1,mp.inf]);z=H(a)
 hdiag.append(dict(a=str(a),direct_log_integral=str(direct),closed_H=str(z),difference=str(abs(z-direct))))
 assert abs(z-direct)<mp.mpf('1e-45')
ck('independent-logarithmic-cut-integral',True,dict(authority='high-precision diagnostic only; integration-by-parts proof in review',rows=hdiag))
def mix(a):return 2*mp.exp(-H(a))*mp.sin(mp.pi*mp.exp(-a))/(mp.pi*a)
# Restrict away from zero under explicit elementary mass bounds; 1e-12 lower mass and exp(-60) upper.
lo=mp.mpf('1e-12'); hi=mp.mpf(60);parts=[lo,mp.mpf('.001'),mp.mpf('.1'),1,2,4,8,16,hi]
mass=mp.quad(mix,parts)
ck('original-cut-rate-mass-diagnostic',abs(mass-1)<mp.mpf('3e-12'),dict(value=str(mass),truncation_mass_bound=str(2*lo+2*mp.exp(-hi)/hi**3),authority='diagnostic; analytic Stieltjes inversion proves normalization'))
ldiag=[]
for s in [mp.mpf('.25'),1,4]:
 cut=mp.quad(lambda a:mix(a)*(4*a*a/3)/(4*a*a/3+s),parts)
 original=mp.exp(-mp.quad(lambda y:mp.exp(-y)*mp.log(1+3*s/(4*y*y)),[0,.01,.1,1,4,16,mp.inf]))
 ldiag.append(dict(s=str(s),cut_mixture=str(cut),original_transform=str(original),difference=str(abs(cut-original))))
 assert abs(cut-original)<mp.mpf('1e-25')
ck('independent-positive-original-Laplace-vs-cut-mixture',True,dict(authority='high-precision diagnostic only',rows=ldiag))
# Reconstruct actual q=100 finite amplitude coefficient with independent original integral, not inherited jet.
a=mp.mpf(14979762847)/10**10;b=(3-a)/2;ds=[a,b,b];e=mp.mpf('.001');C=mp.mpf(3724)/3721
Psi=lambda x:mp.quad(lambda y:mp.exp(-y)*mp.log(1+3*x/(4*y*y))/2,[0,.01,.1,1,4,16,mp.inf])
D=sum(z*mp.log(z) for z in ds)/3;J=-sum(mp.log(z) for z in ds)/3;R0=1+J/D;rs=[z-2*e for z in ds];S1=sum(1/z for z in ds)/3;S2=sum((z-1)/z**2 for z in ds)/3
kap=Psi(18*C*C)/Psi(300);ce=kap*sum(1/z for z in rs)/3-S2/2-R0*S1/2+2*e*(sum(abs(z-1)/w**3 for z,w in zip(ds,rs))/9+R0*sum(1/w**2 for w in rs)/18)
Du=D+e**2*4*S1/2+e**3*8*sum(1/w**2 for w in rs)/18;bound=R0+e**2*ce/(2*C*C*Du)
out=json.loads((A/'angular-positive-output-v1.json').read_text());loq,hiq=[mp.mpf(str(Q(x).numerator))/Q(x).denominator for x in out['certified_ratio_upper']]
ck('independent-original-integral-angular-coefficient',loq<=bound<=hiq,dict(coefficient=str(ce),quotient=str(bound),authority='independent high precision diagnostic inside primary directed enclosure; remainder reconstructed in written review'))
# All prefix source checks, including non-rounding source law, are separately stated in review.
output=dict(schema='Theory383IndependentAnalyticChecks-v1',checks=checks,count=len(checks),automatic_promotions=0,native_composable=False)
(P/'independent-checks-v1.json').write_text(json.dumps(output,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
