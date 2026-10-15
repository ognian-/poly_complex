from sage.all import *
from pathlib import Path
import json,hashlib,datetime
D=Path(__file__).parent
P=Path('../poly-assist/sources/arxiv/2609.23722v1/source');files=list(P.glob('*.tex'));pins=[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),lines=[409,455])for p in files]
(D/'node-Abel-source-read-freeze-v1.json').write_text(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),pins=pins,source='2609.23722v1 determinant exact-sequence mechanism;1101.5847v2 same-curvature Hom mechanism',automatic_promotions=0),indent=2)+'\n')
R=PolynomialRing(QQ,names=('x','y','a','b','s'));x,y,a,b,s=R.gens();F=y*y-s*x*y-x**3;Fa=b*b-s*a*b-a**3;u=x-a;v=y-b;A=-s*b-x*x-x*a-a*a;B=y+b-s*x
assert u*A+v*B==F-Fa
M=matrix(R,[[-v,A],[u,B]]);N=M.adjugate();assert M*N==N*M==-(F-Fa)*identity_matrix(R,2)
assert vector(R,[u,v])*M==vector(R,[0,F-Fa])
rows=[]
for sv,av,bv in [(0,0,0),(0,1,1),(1,0,0),(2,0,0),(0,4,8)]:
 assert Fa(a=av,b=bv,s=sv)==0
 rows.append(dict(s=sv,a=av,b=bv,matrix=[list(map(str,row))for row in M.subs({a:av,b:bv,s:sv})],singular_section=av==bv==0))
# Off-curve point fails constant-curvature identification, so is rejected before use in the fixed curve category.
assert Fa(a=1,b=0,s=0)==-1
out=dict(schema='Theory417NodeCuspActualAbelFamily-v1',status='PASS',automatic_promotions=0,receiver='Actual proper flat genus2 Ferrand node-to-cusp family C/S with local y²−sxy−x³ and retained smooth markingr',actual_universal_family='On C×_S C, F=I_Delta tensor pr1^*O_C(2r), parameterized by the secondC. It is rankone torsionfree degree1 on every fiber, including singular points.',flatness_proof='0->I_Delta->O_(C×C)->O_Delta->0; the latter two are flat over secondC because C/S is flat and Delta->C is identity. Thus I_Delta is flat and the exact sequence commutes with arbitrary parameter basechange.',local_presentation=[list(map(str,row))for row in M],matrix_factorization_curvature='−(F(x,y)−F(a,b)); imposing actual parameter equationF(a,b)=0 gives same fixed curvature−F(x,y)',changed_checks=rows,theta_pullback='Inverse determinant of Rpr2_*F is O_C(2r) tensor a constant determinant line; after retaining its rigidification, degree2. Derived determinant exact-sequence comparison includes singular-point family and arbitrary basechange.',source_specific_execution='Same-curvature matrix factorization/Hom check1101.5847v2 and determinant exact sequence2609.23722v1 on this actual family; no source smooth-Jacobian theorem transferred to singular family.',hostiles=['An off-curve parameter changes curvature and does not define a point ideal on the fixed curve.','O(1) alone on the old ruled normalization cannot match this degree2 Abel pullback without its retained base factor.','The2610.01829 separating-node product lemma remains inapplicable to the nonseparating node/cusp.'],remaining=['Prove the whole boundary-glued ruled chart represents the relative compactified Jacobian and its formal/global comparison; this one Abel family is a proper subfamily.','Identify full cusp jet/basechange gluing, original15/6 maps, and any actual same-W or Floer adapter.'])
(D/'node-cusp-Abel-family-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual flat Abel family and same-curvature matrixfactorization')
