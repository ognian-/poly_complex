from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(ZZ,names=('g','a','b','c','d','x','y','z'));g,a,b,c,d,x,y,z=R.gens();K=R.fraction_field();T=matrix(K,[[1,g],[0,1]]);E=matrix(K,[[1,0],[0,0]]);delta=lambda A:T*A*T.inverse()-A
# Actual determinant-one formal chart around T; (1+x) is a formal unit.
M=matrix(K,[[1+x,g+y],[z,(1+(g+y)*z)/(1+x)]]);assert M.det()==1
J=[(T.inverse()*M.apply_map(lambda p:p.derivative(v))).subs({x:0,y:0,z:0})for v in [x,y,z]];assert all(A.trace()==0 for A in J)
assert matrix(QQ,[vector(QQ,A.list())for A in [j.subs(g=1)for j in J]]).rank()==3
# Integral deformation retract of trace homotopy fiber onto cellular sl2.
A=matrix(K,[[a,b],[c,d]]);P0=lambda A:A-A.trace()*E
P1=lambda A,zz:A-A.trace()*E-zz*delta(E)
assert P1(delta(A),A.trace())==delta(P0(A))
assert A-P0(A)==A.trace()*E
assert A-P1(A,z)==A.trace()*E+z*delta(E)
# Homotopy h1(A,z)=zE,h2(t)=(tE,0), hence id−iP=dh+hd in all degrees.
rows=[]
H=matrix(ZZ,[[1,0],[0,-1]]);N=matrix(ZZ,[[0,1],[0,0]]);F=matrix(ZZ,[[0,0],[1,0]])
for gg in [1,2,3,5]:
 cols=[]
 for A in [H,N,F]:
  v=delta(A.change_ring(K)).subs(g=gg);cols.append(vector(ZZ,[v[0,0],v[0,1],v[1,0]]))
 B=matrix(ZZ,cols).transpose();S,U,V=B.smith_form();assert U*B*V==S
 rows.append(dict(g=gg,sl2_differential=[list(map(int,r))for r in B],smith=[abs(int(v))for v in S.diagonal()if v]))
out=dict(schema='Theory419IntegralTraceFixedDeterminant-v1',status='PASS',automatic_promotions=0,receiver='Original moment-circle T=I+gN, integral fixed-determinant representation groupoid',formal_representation_chart=[list(map(str,row))for row in M],determinant_exactly_one=True,formal_unit='1+x; this chart includes every deformation reducing to T over a nilpotent ideal',tangent_matrices=[list(map(str,A.list()))for A in J],deformation_retract={'P0':'A−tr(A)E11','P1':'(B,z)→B−tr(B)E11−z(AdT(E11)−E11)','h1':'(B,z)→zE11','h2':'t→(tE11,0)','identity':'id−iP=d h+h d'},rows=rows,groupoid='Objects M in SL2 lifting T; arrows G in SL2 lifting a retained centralizer gauge, with Mprime=G M G^-1. This exact groupoid retains nonlinear determinant and conjugation.',hostiles=['The formal chart requires a11 a unit; does not cover arbitrary SL2 matrices with a11=0.','No division by2 or exponential logarithm is used overZ.','An integral groupoid and chain retract do not supply an integral dgLie/Linfinity transfer or Floer/Novikov/brane data.'],remaining=['Transferred higher operations and actual categorical/Floer adapter, physical six insertions and joint compact Chern constraints.'])
(D/'trace-groupoid-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS integral trace retract and exact fixed determinant groupoid')
