"""Actual K3 C-factor period: exact series, ODE and guarded recognition.

All series enclosures are rational. Special-function floating values are
independent diagnostics only. This file does not recognize arbitrary periods.
"""
from sage.all import QQ, ZZ, PolynomialRing, RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent
R=RealIntervalField(240)
def coefficients(N):
    c=[QQ(1)]
    for n in range(N): c.append(c[-1]*(QQ(n)+QQ(1)/3)**2/(n+1)**2)
    return c
def enclosure(z,N,derivative=0):
    z=QQ(z)
    if not 0<z<1 or N<derivative+1: raise ValueError('0<z<1; enough terms')
    c=coefficients(N+1)
    # For derivative order j, ratio of positive terms tends to z and is
    # at most z*(n+1)/(n+1-j); use its maximum at n=N for the tail.
    def fall(n,j):
        a=ZZ(1)
        for k in range(j):a*=n-k
        return a
    s=sum(c[n]*fall(n,derivative)*z**(n-derivative) for n in range(derivative,N))
    first=c[N]*fall(N,derivative)*z**(N-derivative)
    ratio=z*QQ(N+1)/(N+1-derivative)
    if ratio>=1: raise ValueError('increase N for derivative tail')
    return s,s+first/(1-ratio)
def rational_candidates(lo,hi,Q):
    if hi-lo>=QQ(1)/Q**2: raise ValueError('interval lacks separation width')
    out=set()
    for q in range(1,Q+1):
        for p in range((lo*q).ceil(),(hi*q).floor()+1):out.add(QQ(p)/q)
    assert len(out)<=1
    return sorted(out)
P=PolynomialRing(QQ,'z');z=P.gen();cs=coefficients(80)
F=sum(cs[n]*z**n for n in range(81))
ode=z*(1-z)*F.derivative(2)+(1-QQ(5)/3*z)*F.derivative()-QQ(1)/9*F
assert all(ode[n]==0 for n in range(80))
rows=[]
for a in [QQ(3)/2,QQ(2),QQ(5)/2,QQ(3)]:
    zz=1/a**2; es=[enclosure(zz,96,j)for j in range(3)]
    vals=[R(lo,hi)for lo,hi in es]
    resid=zz*(1-zz)*vals[2]+(1-QQ(5)/3*zz)*vals[1]-QQ(1)/9*vals[0]
    assert resid.contains_zero()
    # B(1/3,2/3)=2*pi/sqrt(3), so I=pi*a^(-2/3)/sqrt(3)*F.
    I=R.pi()/R(3).sqrt()*R(a)**(-QQ(2)/3)*vals[0]
    rows.append(dict(a=str(a),z=str(zz),F_interval=list(map(str,es[0])),
        F_derivative_intervals=[list(map(str,e))for e in es[1:]],
        integral_interval=[str(I.lower().exact_rational()),str(I.upper().exact_rational())],
        ODE_interval_contains_zero=True,strict_positive_period=True,
        exact_rational_truncation_terms=96))
# Actual bounded recognition: a candidate is accepted only with membership
# promise proved elsewhere. Without that promise even a unique rational is
# only a candidate, as a nearby irrational gives an explicit hostile.
Q=100;r=QQ(7)/23;eps=QQ(1)/10**8
assert rational_candidates(r-eps,r+eps,Q)==[r]
irr=R(r)+R(2).sqrt()*R(eps)/4
assert irr.lower()>r and irr.upper()<r+eps
out=dict(schema='Theory403ActualK3HypergeometricPeriod-v1',
 receiver='C_a:z^6=t(t^2-1)(t^2-a^2), a>1 real; dt/z^2 positive branch on0<t<1',
 substitution='x=t^2; I(a)=a^(-2/3)/2 B(1/3,2/3) 2F1(1/3,1/3;1;a^-2)',
 normalized_ODE='z(1-z)Fzz+(1-5z/3)Fz-F/9=0',
 unnormalized_ODE='9a(a^2-1)Iaa+3(7a^2-3)Ia+4aI=0',
 marked_cycle='delta_C=(1-sigma_C)gamma_C with sigma_C:z->zeta6*z; integral=(1-zeta6^-2)I(a). On D:v^2=1-r^6 use delta_D=(1-tau_v)gamma_D, period=(2/3)B(1/6,1/2). Their product pushes through the actual map to the K3 integral2-cycle; this nonzero holomorphic period is a transcendental witness, not an algebraic divisor.',
 source='DLMF15.6.1 Euler integral and15.10.1; receiver and marked-cycle formula from399 geometry are fixed inputs',
 checks=rows,exact_series_ODE_coefficients_checked=80,
 rational_recognition=dict(denominator_bound=Q,interval=list(map(str,[r-eps,r+eps])),candidate=str(r),
   theorem='Two different reduced rationals with denominators<=Q differ by>=1/Q^2. An interval shorter than1/Q^2 contains at most one. Acceptance as exact requires a proved rationality and denominator bound, absent for general periods.',
   nearby_irrational_hostile='7/23+sqrt(2)/400000000 lies in the same interval, so numerical isolation alone does not establish equality.'),
 guards=['Positive real branch only; complex continuation needs specified path and monodromy.','The ODE and exact initial series certify symbolic relations in their generated differential module; they do not prove arbitrary arithmetic relations among periods.','Actual ideal reconstruction still needs a marked class comparison and a priori degree/height or symbolic identity certificate.','No transfer to curved octic periods is inferred from sharing hypergeometric notation.'],
 automatic_promotions=0,native_ports=0)
(D/'geometric-period-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('K3 period: four rational parameters, exact positive tails, ODE, recognition hostile')
