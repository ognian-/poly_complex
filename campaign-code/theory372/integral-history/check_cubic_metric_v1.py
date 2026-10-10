from pathlib import Path
import json,hashlib
import sympy as s
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
y,u,w=s.symbols('y u w',real=True);d=1+3*y*y
J=s.Matrix([[1/d,0,0],[6*y*u/d,d,0],[0,0,1]])
g=s.simplify(J.T*J);A=s.simplify(g.inv());assert s.simplify(J.det())==1 and s.simplify(g.det())==1
Dx=lambda f:s.diff(f,y)/d
Du=lambda f:s.diff(f,u)
Dw=lambda f:s.diff(f,w)
partials=[Dx,Du,Dw]
b=s.Matrix([s.simplify(sum(partials[i](A[i,j])for i in range(3)))for j in range(3)])
assert s.simplify(b-s.Matrix([6*y,6*u*(9*y*y-1)/d**2,0]))==s.zeros(3,1)
# Generic full two-jet, not only coordinate or scalar tests.
q=s.Matrix(s.symbols('q_y q_v q_w'));hxx,hvv,hww,hxv,hxw,hvw=s.symbols('q_yy q_vv q_ww q_yv q_yw q_vw');H=s.Matrix([[hxx,hxv,hxw],[hxv,hvv,hvw],[hxw,hvw,hww]])
F=[y,d*u,w]
HF=[s.Matrix(3,3,lambda i,j:s.simplify(partials[i](partials[j](f))))for f in F]
pulled_H=J.T*H*J+sum((q[k]*HF[k]for k in range(3)),s.zeros(3))
chain_laplace=s.simplify(sum(A[i,j]*pulled_H[i,j]for i in range(3)for j in range(3))+(b.T*J.T*q)[0]);assert s.simplify(chain_laplace-s.trace(H))==0
assert s.simplify(J*A*J.T)==s.eye(3)
# Γ_g(F_i,F_j)=delta_ij, Δ_g F_i=0 for entire domain.
coord_gamma=s.simplify(J*A*J.T)
coord_laplace=[s.simplify(sum(A[i,j]*HF[k][i,j]for i in range(3)for j in range(3))+(b.T*J.T)[k])for k in range(3)]
assert coord_laplace==[0,0,0]
point=g.subs({y:1,u:0});assert point==s.diag(s.Rational(1,16),16,1)
flat_mismatch=s.Rational(-3,32);assert s.simplify(Dx(Dx(y))).subs({y:1})==flat_mismatch
bad_no_drift=s.simplify(sum(A[i,j]*HF[0][i,j]for i in range(3)for j in range(3)));assert s.simplify(bad_no_drift+6*y/d)==0
# Explicit compact trace bound and proper inverse are inherited theorem inputs, not replayed.
out=dict(schema='Theory372CubicPullbackMetricAndHeat-v1',status='PASS',automatic_promotions=0,actual_map='F(x,u,w)=(h(x),(1+3h(x)^2)u,w), h+h^3=x',domain='Entire R3 real smooth diffeomorphism; d=1+3y²>0; y=h(x)',Jacobian=[[str(z)for z in row]for row in J.tolist()],metric=[[str(z)for z in row]for row in g.tolist()],inverse_metric=[[str(z)for z in row]for row in A.tolist()],det_metric='1',volume='dx du dw exactly; no scalar-density substitution',Laplace_drift=[str(z)for z in b],generic_full_2jet_identity=True,Gamma_full_tensor_identity=True,coordinate_Laplacians=[int(x)for x in coord_laplace],hostiles=dict(flat_heat_mismatch_at_x2=str(flat_mismatch),omitted_drift_on_h=str(bad_no_drift),metric_at_x2_u0=[[str(z)for z in row]for row in point.tolist()],uniform_ellipticity=False,reason='Atu=0 metric eigenvalues d^-2,d²,1; y→infinity gives0 andinfinity. det1 doesnotbounddistortion.',torus_descent=False,torus_reason='F(x+1,u,w)−F(x,u,w) isnot a constant integer decktranslation.'),full_closed_form_theorem='Uφ=φ∘F is unitary from L2(targetLebesgue) to L2(sourceLebesgue), maps Cc∞ onto Cc∞ and identifies Eg(Uφ,Uψ)=Eflat(φ,ψ). Closing forms yields self-adjoint Hg=U Hflat U^-1, exact heat/fractional spectral multiplier conjugacy, and actual global kernel (4πt)^(-3/2)exp(-|F(x)-F(z)|²/(4t)) with sourceLebesgue dz.',global_geometry='F:(R3,g)→(R3,Euclidean) is global isometry; completeflat Ricci0 carrier despite unbounded coefficients. It is a changed metric receiver, not a new nonflat Ricci-flow construction.',normal_state_theorem='Composition is a normal *-isomorphism of commutative L∞ algebras preserving semifinite Lebesgue trace. For admitted integrable matrix-valued density fields on a finite-dimensional ancilla, transported states and reference fields preserve relative entropy whenever defined; no finite normalized trace on R3 identity is asserted.',original_poly_RDIC_metric_bound=False,native_R3_marked_chain_adapter='separate new singular-chain/prism construction',benchmark_gate_discharges=0,full_parent_closed=False)
(O/'cubic-pullback-metric-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',full_2jet=True,full_Gamma_tensor=True,drift=[str(z)for z in b])))
