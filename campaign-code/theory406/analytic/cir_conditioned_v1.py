"""Actual conditioned CIR: generator, entrance core and first joint clocks."""
from sage.all import QQ,RealIntervalField
import sympy as s
from pathlib import Path
import json
D=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory406/analytic');R=RealIntervalField(180)
z,a,B=s.symbols('z a B',positive=True)
h=a*(B-z)/(z*(B-a)); drift=s.simplify(2/z+2*s.diff(h,z)/h)
tau=((B-a)**2-(B-z)**2)/6
G=lambda x:4*(B+x)/(B-x)*s.log(x/B)
height=G(z)-G(a)
op=lambda f:s.simplify(s.diff(f,z,2)+drift*s.diff(f,z))
assert s.simplify(drift+2/(B-z))==0
assert op(tau)==-1 and s.simplify(op(height)+4/z**2)==0
assert tau.subs(z,a)==0 and s.simplify(height.subs(z,a))==0
rows=[]
for aa,zz,bb in [(QQ(1),QQ(2),QQ(3)),(QQ(2)/3,QQ(5)/4,QQ(7)/3),(QQ(3)/4,QQ(3)/2,QQ(5)/2)]:
    mt=R(((bb-aa)**2-(bb-zz)**2)/6)
    gh=lambda x:4*R(bb+x)/R(bb-x)*(R(x)/bb).log()
    mh=gh(zz)-gh(aa)
    assert mh.lower()>0 and (4*mt/bb**2).upper()<mh.lower() and mh.upper()<(4*mt/aa**2).lower()
    rows.append({'a':str(aa),'z':str(zz),'B':str(bb),'mean_physical_duration':[str(mt.lower()),str(mt.upper())],
                 'mean_inverse_radius_clock':[str(mh.lower()),str(mh.upper())],
                 'pathwise_clock_bounds':'4 tau/B^2 <= H <= 4 tau/a^2'})
out={'schema':'Theory406ConditionedCIRCore-v1','automatic_promotions':0,'checks':rows,
     'actual_generator':'Before conditioning A=dzz+2/z dz. Lower-exit Doob transform A^h=dzz-2/(B-z) dz on (a,B), absorbing a and entrance B.',
     'radial_realization':'Y=B-Z has generator dyy+2/y dy. It is norm(y0 e1+sqrt(2) W_t^3), stopped at R=B-a. This is a same-path BES3 realization of the original conditioned CIR, not an independent second clock.',
     'means':{'tau':str(tau),'H':str(height)},
     'domain':'In radial y coordinates the regular bounded solution has derivative zero at y=0; the stopped generator has Dirichlet boundary at y=R. In z coordinates this is entrance regularity at B and zero boundary at a. Compactly supported smooth interior functions do not alone encode the boundary condition.',
     'force_comparison':'A smooth deterministic physical flow has Gamma(f,f)=0, whereas this conditioned generator has Gamma(z,z)=1. Thus an instantaneous smooth state map with the same physical clock cannot push a deterministic original flow to this diffusion; additional stochastic/homogenization data would be necessary.',
     'guards':['The radial Brownian construction is an external probabilistic realization and does not compile the original seven-rule machine.','The transformed geometric initialization and retained tails remain necessary input to any native adapter.','B is an entrance endpoint after conditioning; replacing it by an absorbing endpoint changes the generator.','a=0 is excluded from the stated domain.'], 'native_ports':0}
(D/'cir-conditioned-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS symbolic Doob generator/two Poisson equations and three actual clock controls')
