import sympy as S,json
from pathlib import Path
D=Path(__file__).parent
A,q,a,u,v,x,y,C,E,z=S.symbols('A q a u v x y C D z')
r1=-a*A*u*x+C**2*q*z**2;r2=-a*A*v*y+E**2*q*z**2
J=S.Matrix([[S.diff(r,A),S.diff(r,q)]for r in [r1,r2]]);det=S.factor(J.det());assert S.expand(det-a*z*z*(C*C*v*y-E*E*u*x))==0
assert S.simplify(det.subs({x:1,y:0,z:1,C:0,E:1}))==-a*u
out={'schema':'Theory406OcticRefinedCorner-v1','actual_leaf':'[Aqx:Aqy:Czq:u:v:Dzq], selected u4±i v4 branch, other quartic invertible','local_target_regular_embedding':'Q1,Q2 cut the chosen target branch near its contracted point because F=Q-dependent expression+Wplus Wminus and the other W is a unit.','pulled_sections':['q*('+str(r1)+')','q*('+str(r2)+')'],'residual_normal_matrix':[[str(a)for a in row]for row in J.tolist()],'determinant':str(det),'open_guards':['B*z*u*v!=0','a4=−2','other quartic unit','z²(C²vy−D²ux)!=0'],'residual_cycle':'On the determinant-unit open, ideal(r1,r2)=(A,q); the codimension2 corner V(A,q) occurs with exact multiplicity1.','excess_cycle_formula':'For common divisor E=(q), localized excess is i_* c1(f*N_Z/X−N_E/Y)=i_*(4H−E)|E.','generic_contracted_divisor':'q=0 with B,z units is strict transform of Ct point w=0, not itself a blowup exceptional divisor. Away from centers normal is the constant tangent line of Ct and f*O(1)|E is trivial, so this generic excess c1 vanishes there.','new_producer':'Actual multiplicity-one codimension2 corner plus exact normal determinant guard; remaining global correction comes from crossings and other7charts.','all24_columns':False,'global_excess_falsely_zero':False,'automatic_promotions':0}
(D/'octic-refined-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual signed octic residual corner, determinant',det)
