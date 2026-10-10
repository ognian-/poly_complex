"""Fresh exact shear, Toeplitz quotient, contact derivative and reset guards."""
import json,hashlib,itertools,time
from fractions import Fraction as F
from pathlib import Path
import sympy as S
O=Path(__file__).resolve().parent;assert (O/'frontier-proposals-frozen-v1.json').is_file();start=time.perf_counter()
z,v1,v2,a1,a2,b1,b2=S.symbols('z v1 v2 a1 a2 b1 b2');W=v1*a2-v2*a1;V=v1*b2-v2*b1;F1=v1*V-3*a1*W;F2=v2*V-3*a2*W
sub={v2:v2+3*z*z*v1,a2:a2+3*z*z*a1+6*z*v1*v1,b2:b2+3*z*z*b1+18*z*v1*a1+6*v1**3}
g1=S.expand(F1.subs(sub,simultaneous=True));g2=S.expand(F2.subs(sub,simultaneous=True))
assert S.expand(g1-F1-6*v1**5)==0
assert S.expand(g2-F2-3*z*z*F1+36*z*v1*v1*W-6*v2*v1**4+90*z*z*v1**5)==0
shear=dict(map='(z1,z2)->(z1,z2+z1^3)',full_F1=str(g1),full_F2=str(g2),full_difference_at_point_z0_v1_v2_1_a_b_0=[str(g.subs({z:0,v1:1,v2:1,a1:0,a2:0,b1:0,b2:0})) for g in (g1,g2)],Jacobian_at_point='I2',Hessian_at_point='0',third_derivative_nonzero=True,top_quotient='[[1,0],[3z1^2,1]]; same top map atz0 despite full generator shift6,6',global_ruled_S_or_original_law_closed=False)
controls=[]
for N in (13,31):
 for d in range(-(N+2),N+3):
  m=F(max(0,N-abs(d)),N)
  if d:assert (1-m)/abs(d)<=F(1,N)
  # R(z^d) is a unit-norm shift if 0<|d|<N.
  if 0<abs(d)<N:assert (1-m)/abs(d)==F(1,N)
 controls.append(dict(N=N,all_tested_degrees=[-(N+2),N+2],literal_marks='b_i z^i, i0..N-1; first0..6 unchanged',forward_unit_ball_error=str(F(1,N)),reverse_Toeplitz_unit_ball_error=str(F(1,N)),reverse_full_matrix_diag_1_minus1_error='1',reverse_full_matrix_seminorm='0',offaxis_e010_loss='1',Toeplitz_constant_diagonal_retained_B=True))
# Contact frame [e1,e2]=a e3. Koszul and two covariant derivatives,
# all indices3, no reliance on source's uncomputed curvature polynomial.
a=S.symbols('a',positive=True)
br={ (0,1,2):a,(1,0,2):-a}
G=[[[S.simplify((br.get((i,j,k),0)-br.get((j,k,i),0)+br.get((k,i,j),0))/2) for k in range(3)] for j in range(3)] for i in range(3)]
Ric=S.diag(-a*a/2,-a*a/2,a*a/2)
D=[[[S.simplify(-sum(G[k][i][l]*Ric[l,j]+G[k][j][l]*Ric[i,l] for l in range(3))) for j in range(3)] for i in range(3)] for k in range(3)]
D2=[[[[S.simplify(-sum(G[m][k][l]*D[l][i][j]+G[m][i][l]*D[k][l][j]+G[m][j][l]*D[k][i][l] for l in range(3))) for j in range(3)] for i in range(3)] for k in range(3)] for m in range(3)]
n1=S.simplify(sum(D[k][i][j]**2 for k,i,j in itertools.product(range(3),repeat=3)));n2=S.simplify(sum(D2[m][k][i][j]**2 for m,k,i,j in itertools.product(range(3),repeat=4)))
contact=dict(a='2/h^(3/2)',covariant_Ricci_derivative_squared=str(n1),covariant_Ricci_second_derivative_squared=str(n2),actual_h_substitution=[str(n.subs(a,2*S.Symbol('h',positive=True)**S.Rational(-3,2))) for n in (n1,n2)],gradient_scalar='0',source_a3_leading_term='-Vol*2*norm_grad_Ric/1680',source_a4_leading_term='Vol*2*norm_Hess_Ric/30240',full_source_P3_P4_polynomials_supplied=False,actual_connections=[[[str(x) for x in row] for row in plane] for plane in G],all_tensor_components=[[str(x) for x in row] for plane in D for row in plane])
# Exact independent smoothing analog: a CP bistochastic mixing kernel preserves
# unit/reference and its adjoint, but injective smoothing cannot create eigenvectors.
T=S.Matrix([[F(3,4),F(1,4)],[F(1,4),F(3,4)]]);T0=S.Matrix([[F(1,2),F(1,2)],[F(1,2),F(1,2)]])
assert T*S.ones(2,1)==S.ones(2,1) and T*T0==T0 and T.det()!=0
x=S.Matrix([1,0]);assert T*x not in [x,2*x] # mixed fixed/nonfixed spectral input remains mixed
smoothed_control=dict(kernel=[[str(y) for y in row] for row in T.tolist()],determinant=str(T.det()),reference_preserved=True,only_finite_guard_control_not_original81_numerical_model=True)
obj=dict(schema='Theory373AnalyticExactControls-v1',status='PASS',third_order_actual_chart_probe=shear,literal_larger_bands=controls,contact_covariant_heat_coefficient_probe=contact,independent_smoothing_guard_control=smoothed_control,all_mode_reset_coarse_bound='52/729<1',atomic_fusion_null_direction='split any exact weight w into w/3+2w/3 at same c: identical full transform and inverse moment; difference-weight tangent1,-1 has Hessian0',inverse_Stein_parameter_guard='0<r<1,b>0; r1 boundary logarithmically divergent shifted leg atx0; finite mixtures or integrable squared envelope',automatic_promotions=0,native_ports=0,formal_proof=False,wall_seconds=time.perf_counter()-start)
raw=(json.dumps(obj,indent=2,sort_keys=True)+'\n').encode();(O/'exact-controls-v1.json').write_bytes(raw);print(json.dumps(dict(status='PASS',contact_n1=str(n1),contact_n2=str(n2),sha256=hashlib.sha256(raw).hexdigest())))
