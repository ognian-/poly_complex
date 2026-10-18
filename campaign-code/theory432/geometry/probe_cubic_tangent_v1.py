from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();raw=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));A=PolynomialRing(QQ,8,'a');AK=A.fraction_field();S=PolynomialRing(AK,6,'x');eq=list(map(S,raw['equations']));mons=list(S.monomials_of_degree(2));M=matrix(AK,[[f.monomial_coefficient(m)for m in mons]for f in eq]);E=PolynomialRing(QQ,'e');e=E.gen();EK=E.fraction_field();T=PolynomialRing(QQ,6,'x');old=json.load(open('campaign-code/theory430/geometry/cubic-multipath-output-v1.json'))['rows'][0]['limit_quadrics'];oldM=matrix(QQ,[[T(q).monomial_coefficient(T(m))for m in mons]for q in old]);rows=[]
for r,direction in [(2,[1,2,3,4,5,6,7]),(3,[1,-1,2,-2,3,-3,4]),(5,[0,1,0,2,0,3,0]),(2,[0,0,0,0,0,0,0])]:
 pp=[E(0)]*8;pp[4]=-QQ(1)/3+e**r;pp[7]=-1
 for i,j in enumerate([0,1,2,3,5,6,7]):pp[j]+=e*direction[i]
 ev=lambda c:EK(c.numerator()(*pp))/EK(c.denominator()(*pp));N=matrix(EK,[[ev(c)for c in row]for row in M]);polys=[]
 for row in N:
  den=lcm(c.denominator()for c in row);polys.append(vector(E,[E(c*den)for c in row]))
 steps=0
 while True:
  for j,row in enumerate(polys):
   v=min(c.valuation()for c in row if c);polys[j]=vector(E,[c//e**v for c in row])
  N0=matrix(QQ,[[c(0)for c in row]for row in polys]);ker=N0.left_kernel_matrix()
  if not ker.nrows():break
  vv=ker[0];j=next(i for i,c in enumerate(vv)if c);co=sum((vv[i]*polys[i]for i in range(4)),zero_vector(E,21));polys[j]=vector(E,[c//e for c in co]);steps+=1;assert steps<100
 forms=[sum(N0[j,k]*T(mons[k])for k in range(21))for j in range(4)];I=T.ideal(forms);hp=I.hilbert_polynomial();equal=N0.row_space()==oldM.row_space();rows.append(dict(a4_order=r,direction=direction,row_saturation_steps=steps,limit_quadrics=list(map(str,forms)),hilbert_polynomial=str(hp),same_as_completed_nontangent_limit=bool(equal)));print('path',r,direction,'same',equal,flush=True)
out=dict(schema='Theory432CubicHigherOrderTangentialLimits-v1',status='PASS',rows=rows,scope='Four exact one-parameter paths, including orders2,3,5 in a4 and changed other first-order directions.',remaining='Arbitrary higher jets, a4-identically-discriminant chart and full eight-parameter flattening scheme; original Hodge/period marking remains absent.',automatic_promotions=0,seconds=time.time()-start);(D/'cubic-tangent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',time.time()-start)
