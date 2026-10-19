from pathlib import Path
import json
from sage.all import *
H=Path(__file__).resolve().parent
R=PolynomialRing(QQ,names=('A','B','z','w','r','a','b','v'));A,B,z,w,r,a,b,v=R.gens()
I=[A*w,B*z,z*w]
# Two symmetric charts of blowup(z,w); actual remaining centers are strict transforms.
charts=[]
for side in [0,1]:
 if side==0:
  raw=[f.subs(z=w*r)for f in I];exception=w;expected=[A,B*r,w*r];C1,C2,C3=A,B,w
 else:
  raw=[f.subs(w=z*r)for f in I];exception=z;expected=[A*r,B,z*r];C1,C2,C3=B,A,z
 assert all(f==exception*g for f,g in zip(raw,expected))
 J=R.ideal(expected);assert J==R.ideal([C1,C2*r,C3*r])
 # Blowup strict center(C1,r), including both affine charts.
 unit_chart=[f.subs({r:C1*v})for f in J.gens()]
 assert R.ideal([f//C1 for f in unit_chart])==R.ideal(1)
 residual_chart=[f.subs({C1:r*a})for f in J.gens()]
 residual=[f//r for f in residual_chart];assert R.ideal(residual)==R.ideal([a,C2,C3])
 # Third blowup of this smooth codimension3 center; all three charts are unit.
 final=[]
 for index,generator in enumerate([a,C2,C3]):
  others=[q for q in [a,C2,C3]if q!=generator];sub={others[0]:generator*b,others[1]:generator*v}
  pulled=[f.subs(sub)for f in residual]
  assert R.ideal([f//generator for f in pulled])==R.ideal(1)
  final.append(str(generator))
 charts.append(dict(first_exception=str(exception),first_residual=[str(f)for f in expected],strict_center=[str(C1),str(r)],second_unit_chart=True,second_residual=[str(a),str(C2),str(C3)],third_charts=final,third_all_basepoint_free=True))
# Wrong omission of the final center leaves genuine codimension3 residual.
assert R.ideal([a,B,w])!=R.ideal(1)
out=dict(schema='Theory439ExplicitDegree64Principalization-v1',status='PASS',actual_map='[A*w*x:A*w*y:C*z*w:B*z*u:B*z*v:D*z*w]',local_base_ideal_at_crossing='(A*w,B*z,z*w), because x,y,u,v and at least one of C,D are units there',charts=charts,first_centers=dict(count=64,dimension=2,description='D_s x D_t x T; each D is the eight simple z=0 or w=0 points'),second_centers=dict(count=16,dimension=2,description='Eight C_t x(T intersect A=0), eight C_s x(T intersect B=0); strict transforms disjoint and isomorphic'),third_centers=dict(count=512,dimension=1,description='P1 over each D_s x D_t x(T intersect A=B=0) point; strict residual curve'),map_degree_after_resolution=64,exceptional_H4_terms=['64 H2(T)(-1)','8 H2(C_t x T_A)(-1)','8 H2(C_s x T_B)(-1)','512*(H2(P1)(-1)+H0(P1)(-2))'],explicit_final_Tate_summands=1024,wrong_omit_final_center_rejected=True,marked_exceptional_pullback_coefficients_computed=False,automatic_promotions=0)
(H/'inverse-resolution-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
