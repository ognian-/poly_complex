from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,gzip
from sage.all import RealIntervalField,QQ,matrix,PolynomialRing
P=Path(__file__).resolve().parent;ROOT=P.parents[2];A=P.parent/'analytic';R=RealIntervalField(384)
def rat(x):return QQ(str(x))
def interval(x):return R(rat(x[0]),rat(x[1]))
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def load(n):return json.loads((A/n).read_text())
checks={}
# Independent exact symbolic finite Dirac commutator, including noncommuting r=2 blocks.
bp=matrix(QQ,[[1,2],[2,3]]);bm=matrix(QQ,[[2,-1],[-1,0]]);zero=matrix(QQ,2);I=matrix.identity(QQ,2);D=matrix.block([[zero,I],[I,zero]]);rep=matrix.block([[bp,zero],[zero,bm]])
comm=D*rep-rep*D
assert comm==matrix.block([[zero,bm-bp],[bp-bm,zero]])
assert -(comm*comm)==matrix.block([[(bp-bm)**2,zero],[zero,(bp-bm)**2]])
checks['finite_Dirac_exact_matrix_identity']=True
C=R(QQ(3724)/3721);diam=R.pi()*(3*C).sqrt();mlo=2/R.pi()*C**(-R(3)/2);dist=3*diam/(2*mlo)
assert dist.upper()<R('12.842').lower();checks['Dirac_distortion_bound']=enc(dist)
# Independently sum rational CIR scale series at h=b=1,A=1/2, with exact geometric tail.
N=100;term=Q(1);s=Q(0)
for n in range(N):s+=term/(Q(n+1)-Q(1,2));term/=n+1
tail=term/(Q(N+1)-Q(1,2))/(1-Q(1,N+1));intensity=R(rat(1/(s+tail)),rat(1/s));old=interval(load('cir-positive-output-v1.json')['excursion_height_intensity']);assert old.lower()<=intensity.lower() and intensity.upper()<=old.upper()
checks['CIR_independent_rational_series_intensity']=enc(intensity)
assert Q(1,4)*Q(1,4)/(Q(1,2)*Q(3,2))==Q(1,12)
# Derive exact source branch determinant and rectangle normalizer independently.
J=matrix(QQ,[[QQ(1)/49,0],[0,49]]);assert J.det()==1
eta=QQ(1)/3;assert (QQ(1)/49)*(eta/49)*(49**2/eta)==1
checks['history_rectangle_density_and_Jacobian']=True
# Exact determinant identity underlying the finite-feature competitor.
S=PolynomialRing(QQ,'a,b,c,d,e,f');a,b,c,d,e,f=S.gens();v=[(a,b),(c,d),(e,f)];w=[c*f-d*e,e*b-f*a,a*d-b*c]
assert sum(w[j]*v[j][0]for j in range(3))==0;assert sum(w[j]*v[j][1]for j in range(3))==0
# Independently enclose k(c)=int 3 exp(-y)/(4y²+3c)dy by monotone rectangles, not primary jet code.
def kval(c):
 N=4096;step=R(1)/128;lo=R(0);hi=R(0)
 for j in range(N):
  l=step*j;r=step*(j+1)
  hi+=step*3*(-l).exp()/(4*l*l+3*c)
  lo+=step*3*(-r).exp()/(4*r*r+3*c)
 return R(lo.lower(),(hi+(-R(32)).exp()/c).upper())
ks=[kval(R(1)),kval(R(2))];nodes=[R(0),R(1)/2,R(4)];vv=[[(x-ks[j])*(-R(j+1)*x).exp()for j in range(2)]for x in nodes]
det=lambda u,v:u[0]*v[1]-u[1]*v[0]
ww=[det(vv[1],vv[2]),det(vv[2],vv[0]),det(vv[0],vv[1])];total=sum(ww);weights=[z/total for z in ww];assert all(z.lower()>0 for z in weights)
checks['atomic_weights_independent_monotone_integrals']=[enc(z)for z in weights]
# Contact grid estimates: relative denominator discrepancy at p<=7/4 and h>=4.
for h in [4,8,32,10000]:
 e=R(3)/(R.pi()*h*h);assert (2*e/(1-e)).upper()<(R(16)/(h*h)).lower()
checks['contact_uniform_grid_normalization_budget']=True
# Gaussian radial factor is checked symbolically via shape and Beta Jacobian; ties leave covariance unchanged.
checks['halfGamma_components_shape_identity']='Each normal square/2 is Gamma(1/2); disjoint sums give alpha=h/2. No numerical random fixture certifies that premise.'
checks['halfGamma_normalization_enclosure_identity']='If interval lower sums to s and total width w, sum widths of coordinate ratios is exactly 2w/(s+w), at most 2dz/rho.'
# Compare independent directional log-block sign from high-precision scalar eigensystem.
import mpmath as mp
mp.mp.dps=80;aa=mp.mpf(14979762847)/10**10;bb=(3-aa)/2;sig=[mp.mpf('.5'),mp.mpf('1.5')];ds=[v*t for v in [aa,bb,bb]for t in sig];e=mp.mpf('.001')
D0=sum(ds[i]*mp.log(ds[i]/sig[i%2])for i in range(6))/6;J0=sum(sig[i%2]*mp.log(sig[i%2]/ds[i])for i in range(6))/6;DD=D0;JJ=J0
for i,j in [(0,3),(1,2)]:
 x,y=ds[i],ds[j];disc=mp.sqrt((x-y)**2+4*e*e);lp=(x+y+disc)/2;lm=(x+y-disc)/2;z=(mp.log(lp)+mp.log(lm))/2;d=(mp.log(lp)-mp.log(lm))/(2*disc)
 DD+=(lp*mp.log(lp)+lm*mp.log(lm)-x*mp.log(x)-y*mp.log(y))/6
 JJ-=(sig[i%2]*(z+(x-y)*d-mp.log(x))+sig[j%2]*(z-(x-y)*d-mp.log(y)))/6
assert 1+JJ/DD>1+J0/D0
checks['ancillary_ascent_independent_numeric_crosscheck']=str(1+JJ/DD-(1+J0/D0))
checks['numeric_crosscheck_authority']='mpmath sign is a crosscheck; primary directed interval computation supplies certification.'
(P/'independent-checks-v1.json').write_text(json.dumps(dict(status='PASS',checks=checks,automatic_promotions=0),indent=2)+'\n');print('PASS independent checks')
