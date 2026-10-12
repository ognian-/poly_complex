"""Reconstruct the original Fourier obstruction and bound with changed quadrature."""
from pathlib import Path
import json
from sage.all import QQ, PolynomialRing, matrix, vector, RealIntervalField
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
P=PolynomialRing(QQ,'z');z=P.gen();K=P.fraction_field();z=K(z)
coords=vector(K,[z,1,1]);invcoords=vector(K,[1/z,1,1]);a=coords/(64+sum(coords));b=invcoords/(64+sum(invcoords))
H=matrix.identity(K,3)+(a.column()*b.row()+b.column()*a.row())/2;HI=H.inverse();B=K(0)
for j in range(3):
 da=vector(K,[(int(i==j)-a[j])*a[i] for i in range(3)])
 db=vector(K,[(-int(i==j)+b[j])*b[i] for i in range(3)])
 DH=(da.column()*b.row()+a.column()*db.row()+db.column()*a.row()+b.column()*da.row())/2
 B+=(-HI*DH*HI)[j,0]+HI[j,0]*(HI*DH).trace()/2
Af=9*(HI[0,0]*(z+1/z)/2+B*(z-1/z)/2)
num,den=Af.numerator(),Af.denominator();assert num.gcd(den)==1 and len(den.exponents())>1
expect=2*P.gen()*(8711*P.gen()**4+1150644*P.gen()**3+38010466*P.gen()**2+1150644*P.gen()+8711)**2
assert den.monic()==expect.monic()

R=RealIntervalField(256)
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
old=json.loads((ROOT/'campaign-code/theory388/analytic/angular-output-v1.json').read_text())
energy=R(*map(QQ,old['actual_Rayleigh']));threshold=R(*map(QQ,old['threshold']))
C=R(QQ(3724)/3721);D0=R(QQ(7445)/7442);gap=9/(C*D0**2)
anorm=R(3).sqrt()/61;dnorm=(1+anorm)/61;trace_nuclear_bound=2*anorm*dnorm
beta=(3+R(3).sqrt()/2)*trace_nuclear_bound
V=162*C**(R(3)/2)*(R(QQ(1)/3721)**2+beta**2);jensen=V/(4*gap**2)
def psi(s):
 # Direct midpoint reconstruction: |(e^-x g)''| <= e^-l(g(l)+4/l+6/l²).
 # This derivative bound applies uniformly to the interval parameter s.
 eps=QQ(1)/2**36;l=eps;total=R(0);error=R(0);A=3*s/4;n=2048;end_global=QQ(40)
 while l<end_global:
  right=min(2*l,end_global);h=(right-l)/n
  for i in range(n):
   left=l+i*h;mid=left+h/2;rr=R(left)
   total+=R(h)/2*(-R(mid)).exp()*(1+A/R(mid)**2).log()
   second=(-rr).exp()*((1+A/rr**2).log()+4/rr+6/rr**2)
   error+=R(h)**3*second/48
  l=right
 tail0=R(eps)/2*((1+A/R(eps)**2).log()+2)
 tailinf=(-R(end_global)).exp()/2*(1+A/R(end_global)**2).log()
 return R((total-error).lower(),(total+error+tail0+tailinf).upper())
pe=psi(energy);pl=psi(R(QQ(2973)/200));kappa=R((pe-jensen).lower(),pe.upper())/pl
assert kappa.lower()>threshold.upper()
out={'status':'PASS','fourier_denominator':str(den),'same_denominator_up_to_nonzero_scalar':True,'numerator_denominator_gcd':str(num.gcd(den)),'quadrature':{'subdivisions_per_octave':2048,'lower_cutoff_bits':36,'upper_cutoff':40},'jensen_error':enc(jensen),'kappa':enc(kappa),'threshold':enc(threshold),'positive_margin':enc(kappa-threshold),'trace_derivative_bound_justification':'nuclear norm of d Re(aa*) <=2||a||||da||; no unjustified rank3 trace factor dropped','automatic_promotions':0}
(OUT/'angular-fourier-review-results-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
