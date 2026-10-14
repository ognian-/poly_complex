"""Genuine original rank-four endpoint periods with certified derivative costs."""
from sage.all import QQ,RealIntervalField,matrix
from pathlib import Path
import json,time
D=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory406/analytic');R=RealIntervalField(200)
class Jet:
    def __init__(self,v,d=0,dd=0):self.v,self.d,self.dd=map(R,[v,d,dd])
    def __add__(self,o):
        if not isinstance(o,Jet):o=Jet(o)
        return Jet(self.v+o.v,self.d+o.d,self.dd+o.dd)
    __radd__=__add__
    def __neg__(self):return Jet(-self.v,-self.d,-self.dd)
    def __sub__(self,o):return self+-o if isinstance(o,Jet)else self+(-o)
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        if not isinstance(o,Jet):o=Jet(o)
        return Jet(self.v*o.v,self.d*o.v+self.v*o.d,self.dd*o.v+2*self.d*o.d+self.v*o.dd)
    __rmul__=__mul__
    def __pow__(self,p):
        p=QQ(p)
        if p.denominator()==1 and p>=0:
            result=Jet(1)
            for _ in range(int(p)):result=result*self
            return result
        if self.v.lower()<=0:raise ValueError('nonpositive fractional-power branch')
        return Jet(self.v**p,p*self.v**(p-1)*self.d,p*(p-1)*self.v**(p-2)*self.d**2+p*self.v**(p-1)*self.dd)
def integrand(a,b,interval,j):
    u=Jet(R(a,b),1);v=1-u
    # The stable exact polynomial avoids a spurious zero at a wide interval.
    S=Jet(3*(R(a,b)-R(1)/2)**2+R(1)/4,6*R(a,b)-3,6)
    x=interval+u**3*S**(-1)
    result=3*u*v*S**(-QQ(4)/3)*x**j
    for k in range(5):
        if k in [interval,interval+1]:continue
        delta=x-k if k<interval else k-x
        result=result*delta**(-QQ(1)/3)
    return result
def integrate(interval,j,N):
    val=R(0)
    for n in range(N):
        a,b=QQ(n)/N,QQ(n+1)/N;m=(a+b)/2
        center=integrand(m,m,interval,j).v/N
        error=abs(integrand(a,b,interval,j).dd).upper()/(24*N**3)
        val+=center+R(-error,error)
    return val
rows=[];mats={}
for N in [64,128]:
    start=time.perf_counter();M=matrix(R,4,lambda i,j:integrate(i,j,N));mats[N]=M
    rows.append({'cells_per_integral':N,'integrals':16,'midpoint_jet_calls':16*N,
                 'interval_second_jet_calls':16*N,'wall_seconds':time.perf_counter()-start,
                 'matrix':[[[str(x.lower()),str(x.upper())]for x in row]for row in M],
                 'determinant':[str(M.det().lower()),str(M.det().upper())]})
assert all(mats[64][i,j].overlaps(mats[128][i,j])for i in range(4)for j in range(4))
out={'schema':'Theory406OriginalMarkedEndpointPeriodDetail-v1','automatic_promotions':0,'checks':rows,
     'actual_receiver':'Literal original root-path endpoint tau0: f(x)=x(x-1)(x-2)(x-3)(x-4), alpha=-1/3, four monomial rows j0..3 and four adjacent intervals.',
     'regularized_integrand':'For x=i+u^3/S, S=u^3+(1-u)^3, the absolute real period is integral_0^1 3u(1-u) S^-4/3 x^j product_(k not i,i+1)|x-k|^-1/3 du.',
     'branch_and_marking':'Choose the local intervalwise determination arg f=pi on odd i and0 on even i, giving exp(-i*pi/3) and1 respectively. These are independently chosen local branches, not asserted boundary values of one global horizontal Pham branch. Closed deck-cycle phases and the original u-fiber Beta factor require the separate root convention comparison. No new Betti marking is inferred.',
     'rank_argument':'After stripping the nonzero branch phases, the determinant is positive: multilinearity expresses it as an integral over ordered disjoint intervals of product positive weights times the Vandermonde product_(a<b)(x_b-x_a)>0. This is an exact rank-four statement independent of enclosure narrowness.',
     'guards':['These are actual original endpoint integrals, not a replacement for the established C/kernel/divisor marking.','The moving-root interior and new b1/b3 characters need their own branch bounds.','Jet evaluations are explicitly counted and are not equated with plain integrand costs.'], 'native_ports':0}
(D/'original-period-detail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS32 actual original endpoint period enclosures; exact Vandermonde rank proof; true jet costs')
