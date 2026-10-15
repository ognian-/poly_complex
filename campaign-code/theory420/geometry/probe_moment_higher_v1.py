from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;H=matrix(ZZ,[[1,0],[0,-1]]);E=matrix(ZZ,[[0,1],[0,0]]);F=matrix(ZZ,[[0,0],[1,0]]);P=matrix(ZZ,[[1,0],[0,0]]);bs=[H,E,F];rows=[]
for g in [1,2,3,5]:
 T=matrix(ZZ,[[1,g],[0,1]]);ad=lambda a:T*a*T.inverse();d=lambda a:ad(a)-a;pr=lambda a:a-a.trace()*P
 bracket00=lambda a,b:a*b-b*a
 bracket01=lambda a,b:pr(a*b-b*ad(a))
 witness=[]
 for i,a in enumerate(bs):
  for j,b in enumerate(bs):
   for k,c in enumerate(bs):
    jac=bracket01(a,bracket01(b,c))-bracket01(b,bracket01(a,c))-bracket01(bracket00(a,b),c)
    if jac!=0:witness.append(dict(basis_indices=[i,j,k],Jacobiator=[list(map(int,r))for r in jac]))
 assert witness
 rows.append(dict(g=g,projected_cellular_bracket_Jacobi_fails=True,witness=witness[0]))
R=PolynomialRing(ZZ,names=('e','a','b','c','d'));e,a,b,c,dd=R.gens();A=matrix(R,[[a,b],[c,-a]]);B=matrix(R,[[0,0],[0,a*a+b*c]]);det=(identity_matrix(R,2)+e*A+e*e*B).det();assert det.coefficient({e:2})==0
# Matrix chart integral correction works; exponential would demand1/2.
assert H*H==identity_matrix(ZZ,2)
out=dict(schema='Theory420MomentHigherOperationGate-v1',status='PASS-BOUNDED-OBSTRUCTION',receiver='actual moment circle unipotent rank2 local system, integral fixed determinant deformation chart',rows=rows,second_order_determinant='tr(B)=a²+bc for tracezero A=[[a,b],[c,−a]]',integral_correction='B=diag(0,a²+bc)',exponential_hostile='A=H gives A²/2=I/2, not integral',source='2609.29011v1 fixed-determinant homotopy fiber;2102.05016v3 cyclic trace requires its actual dgLie model, not a projected cellular cup bracket',conclusion='Naive tracefree projection of the actual twisted cellular commutator violatesJacobi on changedg1,2,3,5. Integral exactSL2 chart supplies quadratic determinant correction but does not make this projected bracket a dgLie.',remaining='Construct coherent transferred higher/bracket/divided operations using an actual resolution and compare to ambientFloerAinfinity/brane/Novikov/quilt and allsixphysicalinsertions.',automatic_promotions=0)
(D/'moment-higher-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual Jacobi witnesses and integral determinant correction')
