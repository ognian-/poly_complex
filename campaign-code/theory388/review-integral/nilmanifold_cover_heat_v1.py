"""New bounded relation: finite-cover covariance across central metric scales."""
from pathlib import Path
import json,hashlib
import sympy as S
D=Path(__file__).parent;t,u,v,n,q,r=S.symbols('t u v n q r',positive=True);x=[t,u,v]
def metric(t0,r0):return S.Matrix([[q,0,0],[0,r0*r0/q,-r0*r0*t0/q],[0,-r0*r0*t0/q,q+r0*r0*t0*t0/q]])
J=S.diag(n,n*n,n);assert S.simplify(J.T*metric(n*t,r)*J-n*n*metric(t,n*r))==S.zeros(3)
f=t**3*u+u*u*v+t*v**3
def lap(f0,r0):
 inv=metric(t,r0).inv();return S.expand(sum(inv[i,j]*S.diff(f0,x[i],x[j])for i in range(3)for j in range(3)))
delta={t:n*t,u:n*n*u,v:n*v};res=S.expand(lap(f.subs(delta,simultaneous=True),n*r)-n*n*lap(f,r).subs(delta,simultaneous=True));assert res==0
inp=D/'nilmanifold-review-v1.json';out={'schema':'Theory388AdvisoryNilmanifoldFiniteCoverHeatRelation-v1','automatic_promotions':0,'advisory_only':True,'parent_record':'t388-heisenberg-varying-metric-ricci-flow','operand_pin':{'path':str(inp),'sha256':hashlib.sha256(inp.read_bytes()).hexdigest()},'delta_n':['nt','n^2u','nv'],'metric_identity':'delta_n^* g_r(s) = n^2 g_(nr)(s/n^2)','q_identity':'q_(nr)(s/n^2)^3=1+3(nr)^2(s/n^2)=1+3r^2s=q_r(s)^3; positive branches equal','laplace_identity':'Delta_(g_(nr)(s/n^2)) delta_n^* = n^2 delta_n^* Delta_(g_r(s))','time_dependent_heat_identity':'If (partial_s-Delta_(g_r(s)))f(s)=0, then F(tau,x)=f(n^2tau,delta_n x) solves(partial_tau-Delta_(g_(nr)(tau)))F=0.','proof':'Pullback of the fixed horizontal coframe scales byn and central coframe byn^2. The metric identity follows coefficientwise. Pullback local-isometry covariance and Laplacian scaling under constant metric multiples give the operator identity; the time identity follows the chain rule. Explicit symbol/polynomial residual is0.','exact_symbolic_metric_residual_zero':True,'independent_polynomial_operator_residual':str(res),'index':'n^4','guards':['Integern>=1 for a well-defined finite-cover map of the integral Heisenberg quotient','Realr>0 and s>=0 for written geometry','Bothr andnr must lie1/16..16 if using the existing bounded service separately','The metric parameter changes fromr tonr; this is not fixed-metric compact self-similarity','Barorientation, originalWork2/Psi and sourceGamma generators remain separate'],'normalization':'Normalized Haar volume is pushed forward to itself by the finite covering; unnormalized Riemannian volume changes with scale and is not silently identified.','parent_closure':False}
(D/'nilmanifold-cover-heat-relation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('FINITE COVER CHANGED-SCALE HEAT RELATION PASSED')
