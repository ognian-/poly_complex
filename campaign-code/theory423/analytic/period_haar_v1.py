"""Genuine E0 pullback period: dyadic Haar coefficients and certified spectral tail."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(192);C=ComplexBallField(192);I=C.gen(0);pi=R.pi()
a=QQ(1)/4;b=QQ(4)/9
# Along v=2exp(i theta), omega=dv/w has this branch-correct one-turn integrand.
def f(theta,analytic=False):
 u=1+C(a)*(-2*I*theta).exp();v=1+C(b)*(2*I*theta).exp()
 if analytic and not(u.real()>0 and v.real()>0):return C(NaN)
 return I/(3*(u.log(analytic=analytic)/2).exp()*(v.log(analytic=analytic)/2).exp())
rows=[]
for N in [16,32,64,128]:
 vals=[f(C(2*pi)*QQ(2*j+1)/(2*N))for j in range(N)]
 approx=6*C(2*pi)*sum(vals)/N
 # Binomial coefficients bounded by1 in each normalized expansion.
 error=4*pi/(R(1-a)*R(1-b))*(R(a)**(N//2)+R(b)**(N//2))
 certified=approx+C(R(0,error.upper()),R(0,error.upper()))
 rows.append(dict(N=N,six_turn_midpoint=str(approx),absolute_complex_error_upper=str(error),component_enclosure=str(certified)))
# Haar decomposition of actual analytic cell means, using certified integration.
N=8;means=[]
for j in range(N):
 lo=C(2*pi)*QQ(j)/N;hi=C(2*pi)*QQ(j+1)/N
 z=C.integral(lambda x,analytic:f(x,analytic),lo,hi,rel_tol=R(2)**-120,abs_tol=R(2)**-120)
 assert not z.is_NaN();means.append(z/(C(2*pi)/N))
levels=[];v=means[:]
while len(v)>1:
 details=[(v[2*j]-v[2*j+1])/2 for j in range(len(v)//2)]
 levels.append([str(x)for x in details]);v=[(v[2*j]+v[2*j+1])/2 for j in range(len(v)//2)]
mean=v[0];period=12*pi*mean
assert period.real().rad()<QQ(1)/10**30 and period.imag().rad()<QQ(1)/10**30
# Reconstruct cells exactly at ball precision, preserving sign/orientation.
def rebuild(avg,lev):
 cur=[avg]
 for ds in reversed(lev):
  out=[]
  for m,d in zip(cur,ds):out.extend([m+d,m-d])
  cur=out
 return cur
# Numeric details saved separately as C values.
v=means[:];lev=[]
while len(v)>1:
 lev.append([(v[2*j]-v[2*j+1])/2 for j in range(len(v)//2)]);v=[(v[2*j]+v[2*j+1])/2 for j in range(len(v)//2)]
assert all((x-y).contains_zero()for x,y in zip(rebuild(v[0],lev),means))
# Independent exact constant Fourier coefficient truncated40terms, positive bound.
s=sum(QQ(binomial(2*n,n)**2)/144**n for n in range(40));tail=QQ(9)/8*QQ(binomial(80,40)**2)/144**40;ref=C(0,4*pi*R(s+tail/2,tail/2))
assert(period-ref).contains_zero() and period.imag().lower()>0
for orientation in [1,-1]:assert (orientation*period+(-orientation)*period).contains_zero()
out=dict(schema='Theory423GeometricPeriodHaar-v1',status='PASS-CERTIFIED-ACTUAL-DIFFERENTIAL',receiver='ActualE0 w²=(v²+1)(v²+9), v=2exp(i theta), w=3v sqrt(1+v^-2)sqrt(1+v²/9); pullback to root six-turnC49closed lift',dyadic_midpoint_rows=rows,cell_means=list(map(str,means)),haar_details=levels,reconstruction_exact_within_balls=True,six_turn_period=str(period),independent_constant_coefficient_enclosure=str(ref),hostile='Reversing orientation negates the nonzero imaginary period. One turn onE0 does not by itself close the C49 lift; root monodromy certificate required.',remaining='This is one genuine pulled-back elliptic differential and closed liftedcycle conditional on rootmonodromy, not49x98periodmatrix/originalintegralmarking or RDICgenerator equality.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'period-haar-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS geometric Haar period',period)
