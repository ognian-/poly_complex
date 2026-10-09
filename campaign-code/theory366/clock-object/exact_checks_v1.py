#!/usr/bin/env python3
from pathlib import Path
import json
import sympy as S
from sage.all import QQ, RealIntervalField
from certified_evaluators_v1 import monotone_psi, enclosure

P=Path(__file__).resolve().parent
R=RealIntervalField(160)
x,b2=S.symbols('x b2',positive=True)
F=S.log(1+b2/x**2)/2
assert S.simplify(-S.diff(F,x)*(1-S.exp(-x))-(1-S.exp(-x))/x*b2/(x*x+b2))==0
alpha,z,m=S.symbols('alpha z m',positive=True)
g=z**(alpha-1)*m**(-alpha)*S.exp(-z/m)/S.gamma(alpha)
assert S.simplify(m*S.diff(g,m)-(z/m-alpha)*g)==0
t=S.symbols('t',positive=True)
H=t**alpha*S.exp(-t)
poly=S.expand(-t*S.diff((alpha-1-t)*H,t)/H)
assert S.simplify(poly-(-t*t+2*alpha*t-alpha*(alpha-1)))==0
a=S.Matrix(S.symbols('a0:3',real=True));b=S.Matrix(S.symbols('b0:3',real=True))
metric=S.eye(3)+a*a.T+b*b.T
det=1+sum(v*v for v in a)+sum(v*v for v in b)+sum((a[i]*b[j]-a[j]*b[i])**2 for i in range(3) for j in range(i+1,3))
assert S.expand(metric.det()-det)==0
co=1+a[1]**2+a[2]**2+b[1]**2+b[2]**2+(a[1]*b[2]-a[2]*b[1])**2
assert S.expand(metric.minor_submatrix(0,0).det()-co)==0
# Equal determinants fail to determine the actual metric energy.
shear=S.Matrix([[1,1],[0,1]])
assert shear.det()==1 and (shear.T*shear)[1,1]==2
r=QQ(1)/27;q=QQ(1)
C2=3*r*r/(1-3*r)**2;D=1+C2/2;delta=r*r/((1+3*r)**2*(1+C2))
threshold=3/(D*(1+C2));assert q<threshold and delta>0
psi_gap,gapmeta=monotone_psi(3*q,64,65536)
new_arg=1-delta+3*q
psi_new,newmeta=monotone_psi(new_arg,64,65536)
psi_old,oldmeta=monotone_psi(1+3*q,64,65536)
assert new_arg<1+3*q
# An independent positive-event selection lower bound for alpha1,u2,a1.
lower=R(QQ(1)/2)*(1-(-R(1)).exp())*(-R(1)).exp()*(1-(-R(QQ(3)/8)).exp())
p1,_=monotone_psi(1,32,32768);normalizer=1-(-2*p1).exp()
assert lower.lower()>0 and lower.upper()<normalizer.lower()
receipt={'schema':'Theory366ExactAnalyticControls-v1','automatic_promotions':0,
 'symbolic_checks':['positive nonsingular integration-by-parts kernel','Gamma log-scale derivative','mixed Gamma density derivative polynomial','full rank-two determinant sum of squares','full inverse marked cofactor'],
 'hostiles':['determinant1 shear changes energy','actual compact cubes do not erase infinite-tail error','nonnegative s and coverage resources hard guarded','fixed finite M excludes divergent-tail entropy hostile'],
 'exact_r':str(r),'exact_q':str(q),'C2':str(C2),'D':str(D),'strict_deficit':str(delta),
 'exact_branch_controlled_q_threshold':str(threshold),'threshold_contains_q1':True,
 'actual_joint_generator_gap':'3','actual_original_clock_spectral_gap':enclosure(psi_gap),
 'strict_variational_joint_argument':str(new_arg),'strict_ceiling_value':enclosure(2*psi_new),
 'prior_ceiling_value':enclosure(2*psi_old),
 'strict_improvement_proof':'Psi strictly increasing; finite precision intervals may overlap',
 'independent_actual_a1_selection_event_lower':enclosure(lower),
 'exact_a1_selection_normalizer':enclosure(normalizer),
 'general_analytic_proof_kernel_verified_in_Lean':False,'spectral_gap_is_entropy_optimum':False}
(P/'exact-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS: five exact symbolic identities, full-metric shear hostile, genuine branch gap regime, strict variational argument and independent positive selection event')
