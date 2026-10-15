from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('x','y','a','b','s','e','A','B','A2','B2'));x,y,a,b,s,e,A,B,A2,B2=R.gens();F=y*y-s*x*y-x**3;G=b*b-s*a*b-a**3;u=x-a;v=y-b;aa=-s*b-x*x-x*a-a*a;bb=y+b-s*x;M=matrix(R,[[-v,aa],[u,bb]]);N=M.adjugate();assert M*N==-(F-G)*identity_matrix(R,2)
jet=G(a=A*e+A2*e**2,b=B*e+B2*e**2)
q2=jet.coefficient({e:2});q3=jet.coefficient({e:3});assert q2==B*B-s*A*B and q3==2*B*B2-s*(A*B2+A2*B)-A**3
assert q2(s=0)==B*B and q3(s=0,B=0)==-A**3
# Actual normalized cusp arc, whose first nonzero family coefficients are orders2and3.
assert G(s=0,a=e**2,b=e**3)==0
arcM=M.subs({s:0,a:e**2,b:e**3});arcN=N.subs({s:0,a:e**2,b:e**3});assert arcM*arcN==-(y*y-x**3)*identity_matrix(R,2)
# The changed nodal parameter s=2 has two reduced tangent directions B=0,2A.
assert q2(s=2)==B*(B-2*A)
# Counterexample: formal tangent b=e is valid modulo e² but fails modulo e³.
assert G(s=0,a=0,b=e)==e**2
# a=e,b0 survives modulo e³ and fails modulo e⁴; second coefficients cannot remove it once B0.
assert G(s=0,a=e,b=0)==-e**3
out=dict(schema='Theory419ConductorActualCuspJets-v1',status='PASS',automatic_promotions=0,receiver='Actual Abel sheaf I_Delta tensorO(2r) on genus2 Ferrand node-to-cusp family; same-curvature local matrix factorization',parameter_equation=str(G),second_order_obstruction=str(q2),third_order_obstruction=str(q3),cusp_tangent_cone='B²=0; reduced tangent has B0, whose cubic obstruction is−A³',actual_normalized_arc=dict(a='e²',b='e³',first_nonzero_deformation_order=2,matrix=[list(map(str,row))for row in arcM]),changed_node='s2: tangent cone B(B−2A); the two branches are distinct',source_mechanism='1101.5847v2 same-curvature Hom/matrix-factorization guard, applied to actual singular Abel parameter jets; no unrestricted smoothness theorem.',hostiles=['A first-order parameter does not automatically lift to an actual family.','Scalar rigidification at the retained smooth section cannot remove the equation b²−sab−a³.','This computes the actual Abel slice; it does not prove the whole relative compactified Jacobian presentation or a same-W/Floer adapter.'],remaining=['Boundary-glued relative compactified-Jacobian representation and its elliptic Picard0/basechange comparison.','Original15/6 maps and global same-W Cech data remain.'])
(D/'conductor-jets-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual cusp second/third obstructions and normalized arc')
