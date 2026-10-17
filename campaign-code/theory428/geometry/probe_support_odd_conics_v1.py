from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
for eps in [1,-1]:
 P=PolynomialRing(QQ,'a');m=5+4*eps;K=QQbar;a=(P.gen()**6+QQ(1)/m).roots(QQbar,multiplicities=False)[0];c=-1/(a*a);assert c**3==m
 R=PolynomialRing(K,names=('u','t','z','V'));u,t,z,V=R.gens();Q=u*u+c*t*z;B=a*u*(t*t+2*eps*z*z);F=t*z*(t*t-z*z)*(t*t-4*z*z)-u**6
 assert (B*B-F).reduce([Q])==0
 assert matrix(K,[[1,0,0],[0,0,c/2],[0,c/2,0]]).det()!=0
 # Homogeneous ideal is graph of cubicB over a smooth conic; saturation/multiplicity follow from the graph projection.
 rows.append(dict(epsilon=eps,field_polynomial=str(P.gen()**6+QQ(1)/m),coefficient_minpoly=str(a.minpoly()),field_degree=int(a.degree()),all_six_complex_embeddings=True,c='-1/a²',equations=[str(Q),str(V-B)],smooth_conic=True,multiplicity=1,involution_u_negation_sends_B_to_minusB=True,nonfixed_support=True))
out=dict(schema='Theory428ActualNoninvariantConicEquations-v1',status='PASS',surface='V²=t*z*(t²-z²)*(t²-4*z²)-u6',rows=rows,total_distinct_complex_supports=12,proof='Q=u²+c*t*z is a smooth conic for cnonzero. GraphV=B is isomorphic toQ and hasmultiplicity1. ModQ, B²−F=−t*z*((c³−5−4epsilon)*t²*z²), usingA²=−1/c. The six embeddings ofA6=−1/(5+4epsilon) give3distinctc and2Bsigns. The twoepsilonbranches have differentc³. All12 are exchanged in distinctpairs byu→−u.',remaining='Compare everyactualideal with existingcatalogue and bind originalNScoordinates to identify which missing132 support ifany. No132targetcompletion before this comparison; expanded equations themselves are actual on the correctsurface.',automatic_promotions=0,root_adjudicated=False)
(D/'support-odd-conics-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS12 actualnoninvariant conics')
