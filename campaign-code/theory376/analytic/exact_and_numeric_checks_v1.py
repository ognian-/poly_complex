"""Receiver checks: exact identities first, numerical diagnostics separately."""
from pathlib import Path
import json, math
import numpy as np
import sympy as S
from scipy.integrate import quad
from scipy.special import gammaln
from scipy.stats import poisson

D=Path(__file__).resolve().parent
q,r,x=S.symbols('q r x',positive=True)
d=q+1
X=[S.Integer(1),x,x*x-d]
for n in range(2,9): X.append(S.expand(x*X[-1]-q*X[-2]))
def phi(poly):
    poly=S.Poly(poly,x); out=0
    for n in range(poly.degree(),-1,-1):
        c=poly.nth(n)
        if c:
            out+=c*(1 if n==0 else d*q**(n-1)*r**n)
            poly=S.Poly(S.expand(poly.as_expr()-c*X[n]),x)
    assert poly.as_expr()==0
    return S.factor(out)
rec=[S.simplify(phi((1+q*r*r-r*x)*X[n])-(1-r*r if n==0 else 0))==0 for n in range(9)]
b=1/(q*r)
mass=q*(1-r*r)/(q*q*r*r-1)
atom=(q+1)*(q*r*r-1)/(q*q*r*r-1)
exact={'radial_signed_measure_identity_degrees_0_to_8':rec,
 'spectral_rescaling_identity':S.simplify(1+q*r*r-r*x-q*r*r*(1+q*b*b-b*x))==0,
 'complementary_mass_sums_to_one':S.simplify(mass+atom-1)==0}
assert all(rec) and all(v for v in exact.values() if isinstance(v,bool))

# Independent numerical spectral integration, not analytic proof authority.
spectral=[]
for qq in (3,1139):
 dd=qq+1; edge=2*math.sqrt(qq)
 def w(xx):return dd*math.sqrt(max(0,4*qq-xx*xx))/(2*math.pi*(dd*dd-xx*xx))
 for rr in (.01,.1,.5,.9):
  mm=0 if rr<=qq**-.5 else (qq+1)*(qq*rr*rr-1)/(qq*qq*rr*rr-1)
  ll=qq*rr+1/rr
  vals=[]
  for j in range(3):
   val=quad(lambda xx:(1-rr*rr)/(1+qq*rr*rr-rr*xx)*w(xx)*xx**j,-edge,edge,epsabs=1e-8)[0]+mm*ll**j
   target=[1,dd*rr,dd+dd*qq*rr*rr][j]
   vals.append({'moment':j,'value':val,'target':target,'relative_error':abs(val-target)/max(1,abs(target))})
  assert max(v['relative_error'] for v in vals)<1e-7
  spectral.append({'q':qq,'r':rr,'atom_mass':mm,'checks':vals})

eps=2.**-20; c2=.75; T=16.; u=4.
t=2.**(-20+3*np.arange(513)/64)
wts=(np.exp(-t[:-1])-np.exp(-t[1:]))/2
rates=t[:-1]*t[1:]/c2; B=float(rates[-1])
theta=float((eps+math.exp(-eps)-math.exp(-T))/2); A=u*theta
L0=math.log(B*c2/eps**2)
mark=np.r_[eps*(L0+2)/2,wts*np.log(B/rates)]
Lam=u*float(mark.sum())
def low(lam):
 if lam==0:return 0.
 z=math.sqrt(c2*lam)
 return eps/2*math.log1p(c2*lam/eps**2)+z*math.atan(eps/z)
def psiplus(lam):return low(lam)+float(wts@np.log1p(lam/rates))
def split_exponent(lam):
 # Fresh direct t integration only over the low interval; atom terms exact.
 vv=quad(lambda v: math.log1p(lam/(eps*v)**2*c2)-math.log1p(lam/B),0,1,epsabs=1e-9)[0]*eps/2
 return A*math.log1p(lam/B)+u*(vv+float(wts@(np.log1p(lam/rates)-math.log1p(lam/B))))
transforms=[]
for lam in (.0001,.01,1.,100.,10000.):
 orig=u*psiplus(lam); split=split_exponent(lam)
 assert abs(orig-split)<1e-10
 transforms.append({'lambda':lam,'exponent':orig,'split_exponent':split,'absolute_error':abs(orig-split)})

# Exact ideal sampler instantiated with numpy PRNG only for a numerical check.
rng=np.random.default_rng(376091)
ns=60000
counts=rng.poisson(Lam,size=ns)
samples=rng.gamma(A,1/B,size=ns)
num=int(counts.sum())
choice=rng.choice(len(mark),size=num,p=mark/mark.sum())
bs=np.empty(num); atom_mask=choice>0; bs[atom_mask]=rates[choice[atom_mask]-1]
lo=np.flatnonzero(~atom_mask)
v1=rng.random(len(lo));v2=rng.random(len(lo));mix=rng.random(len(lo))
tt=eps*v1*np.where(mix<L0/(L0+2),1.,v2)
bs[lo]=tt*tt/c2
rr=np.exp(np.log(bs)*(1-rng.random(num))+0) # overwritten below with one shared interpolation variable
vv=rng.random(num);rr=np.exp((1-vv)*np.log(bs)+vv*math.log(B))
jumps=-np.log(rng.random(num))/rr
np.add.at(samples,np.repeat(np.arange(ns),counts),jumps)
mc=[]
for lam in (.01,.1,1.,10.):
 v=np.exp(-lam*samples); target=math.exp(-u*psiplus(lam)); se=float(v.std(ddof=1)/math.sqrt(ns))
 z=abs(float(v.mean())-target)/se
 assert z<6
 mc.append({'lambda':lam,'empirical':float(v.mean()),'exact':target,'standard_error':se,'z_score':z})
K=60
tail_bound=math.exp(-Lam+(K+1)*(1+math.log(Lam/(K+1))))
M0=u/Lam*(eps*B/2-eps**3/(6*c2)+float(wts@(B-rates)))
M1=u/(2*Lam)*(eps*B*B/2-eps**5/(10*c2*c2)+float(wts@(B*B-rates*rates)))
out={'automatic_promotions':0,'exact_symbolic_checks':exact,
 'numerical_spectral_diagnostics':spectral,
 'cusp_changed_law':{'epsilon':eps,'T':T,'u':u,'B':B,'theta':theta,'Gamma_shape_A':A,
 'Poisson_intensity':Lam,'low_mark_probability':float(mark[0]/mark.sum()),
 'jump_density_bound_H0':M0,'jump_derivative_bound_H1':M1,
 'truncation_K':K,'Poisson_tail_numeric':float(poisson.sf(K,Lam)),
 'Poisson_tail_analytic_rounded_display':tail_bound,'Mellin_strip':(1-A,1.5),
 'transform_identity_diagnostics':transforms,
 'sampler_diagnostic':{'seed':376091,'draws':ns,'jump_draws':num,'Laplace_checks':mc,
 'authority':'numerical diagnostic; ideal sampler proof separate; not a certified random-bit implementation'}}}
(D/'exact-and-numeric-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'all_exact_checks':True,'A':A,'Lambda':Lam,'tail_bound_K60':tail_bound,'MC_max_z':max(z['z_score'] for z in mc)},indent=2))
