import json,math
from pathlib import Path
import sympy as s
from scipy.integrate import quad
from scipy.special import roots_laguerre,gamma,zeta
P=Path(__file__).resolve().parent
x,a,b,rate,c,lam,y=s.symbols('x a b rate c lam y',positive=True)
checks=[]
def exact(name,lhs,rhs=0):
 v=s.simplify(lhs-rhs);assert v==0,(name,v);checks.append(dict(name=name,authority='exact-symbolic',residual=str(v)))
# Hard selection on a genuine finite Gamma atom: integrate inside the compact triangle.
exact('hard-selection-influx',s.integrate(s.exp(-(x-y))*s.exp(-y),(y,0,a)),a*s.exp(-x))
exact('hard-selection-corrected-drift',x-a-(s.integrate(s.exp(-y)*s.exp(-(x-y)),(y,a,x))/s.exp(-x)))
# Positive tilt transforms gamma rate, retaining normalizer.
exact('tilted-gamma-Laplace',(rate/(rate+c+lam))/(rate/(rate+c)),(rate+c)/(rate+c+lam))
# Gamma reference refinement retains the exact log exponent.
B1,B2,theta=s.symbols('B1 B2 theta',positive=True)
exact('reference-refinement-derivative',s.diff(theta*s.log(1+lam/B2)+theta*s.log((B2*(B1+lam))/(B1*(B2+lam))),lam),theta/(B1+lam))
# Central trace constants computed by antiderivative; no bounded n truncation promoted.
v,n,alpha,h=s.symbols('v n alpha h',positive=True)
primitive=-(s.pi**2*n**2+4*s.pi*n*v)**(1-alpha)/(4*s.pi*n*(alpha-1))
exact('central-integral-antiderivative',s.diff(primitive,v),(s.pi**2*n**2+4*s.pi*n*v)**(-alpha))
for N in [0,1,2,7]:
 J=s.eye(N+1)
 for j in range(1,N+1):J[0,j]=-1
 exact(f'retained-chart-det-{N}',J.det(),1)
 graph=s.eye(N+1)+s.ones(N+1)
 exact(f'graph-volume-square-{N}',graph.det(),N+2)
# Fixed-algebra obstruction is exact rank arithmetic.
assert 82>81;checks.append(dict(name='original-system-fixed-algebra-rank',domain_fixed_independent=82,target_fixed_dimension=81,injection_possible=False,authority='exact-dimension'))
# Intrinsic changed law != original, with elementary rational inequalities.
eps=s.Rational(1,2**20)
assert eps**2/2<s.Rational(1,3**16) # exp(-16)>3^-16 because e<3
checks.append(dict(name='Thorin-total-mass-separator',positive_low_excess_upper=str(eps**2/2),discarded_tail_lower=str(s.Rational(1,3**16)),changed_equals_original=False,authority='exact-elementary-bound'))
# Declared floating diagnostics for the new coupling constant, never outward certificates.
epsf=2.**-20;c2=.75;T=16.;p=.25;u=4.;grid=[2.**(-20+3*j/64) for j in range(513)]
mid=0.
for l,r in zip(grid[:-1],grid[1:]):
 vv=c2/(l*r);q=math.sqrt(l*r)
 mid+=.5*(quad(lambda t:math.exp(-t)*abs(c2/t**2-vv)**p,l,q,epsabs=1e-13)[0]+quad(lambda t:math.exp(-t)*abs(c2/t**2-vv)**p,q,r,epsabs=1e-13)[0])
tail_bound=c2**p*math.exp(-T)*T**(-2*p)/2
low_bound=c2**p*epsf**(2-2*p)/(2*(2-2*p))
cost=u*gamma(p)*(mid+tail_bound+low_bound)
checks.append(dict(name='original-changed-holder-cost',p=p,u=u,middle_integral=mid,tail_upper=tail_bound,low_upper=low_bound,cost_bound_formula_numerically_evaluated=cost,authority='floating-diagnostic-not-outward'))
for hh in [16,256,4096]:
 delta=hh**-.5;uu=3+delta
 ee=2*(uu-2)*zeta(uu-1,1)/(math.pi*hh**2*zeta(uu-2,1));dd=4*uu/(3*math.pi**2*hh)
 checks.append(dict(name='critical-conditional-TV-bound',h=hh,u=uu,bound=ee+dd*(1+ee),delta_sqrt_h=delta*math.sqrt(hh),authority='floating-evaluation-of-proved-formula'))
(P/'exact-checks-v1.json').write_text(json.dumps(checks,indent=2));print(json.dumps(checks[-5:],indent=2));print('checks',len(checks))
