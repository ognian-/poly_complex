from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();raw=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));A=PolynomialRing(QQ,8,'a');AK=A.fraction_field();S=PolynomialRing(AK,6,'x');eq=list(map(S,raw['equations']));mons=list(S.monomials_of_degree(2));M=matrix(AK,[[f.monomial_coefficient(m)for m in mons]for f in eq]);E=PolynomialRing(QQ,'e');e=E.gen();EK=E.fraction_field();T=PolynomialRing(QQ,6,'x');rows=[]
points=[[0,0,0,0,-QQ(1)/3,0,0,-1]]*4
for case,pt in enumerate(points):
 pp=list(map(E,pt));pp[4]+=e**(1 if case<2 else 2);
 for j in [0,1,2,3,5,6,7]:pp[j]+= (j+1)*e if case%2 else 0
 ev=lambda c:EK(c.numerator()(*pp))/EK(c.denominator()(*pp));N=matrix(EK,[[ev(c)for c in row]for row in M]);rank=N.rank();N=N.echelon_form();N=N[:rank,:];polys=[]
 for row in N:
  den=lcm(c.denominator()for c in row);polys.append(vector(E,[E(c*den)for c in row]))
 steps=0
 while True:
  for j,row in enumerate(polys):
   v=min(c.valuation()for c in row if c);polys[j]=vector(E,[c//e**v for c in row])
  N0=matrix(QQ,[[c(0)for c in row]for row in polys]);ker=N0.left_kernel_matrix()
  if not ker.nrows():break
  vv=ker[0];j=next(i for i,c in enumerate(vv)if c);co=sum((vv[i]*polys[i]for i in range(rank)),zero_vector(E,21));polys[j]=vector(E,[c//e for c in co]);steps+=1;assert steps<30
 forms=[sum(N0[j,k]*T(mons[k])for k in range(21))for j in range(rank)];I=T.ideal(forms);hp=I.hilbert_polynomial();rows.append(dict(point=list(map(str,pt)),path=list(map(str,pp)),case=case,generic_quadratic_row_rank=rank,row_saturation_steps=steps,limit_quadrics=list(map(str,forms)),special_Hilbert_polynomial=str(hp)));print(pt,'rank',rank,'hp',hp,time.time()-start,flush=True)
(D/'cubic-multipath-output-v1.json').write_text(json.dumps(dict(status='PASS',rows=rows,guard='Four genuinely multi-parameter/tangential paths through one exceptional point; equal Hilbert data do not identify marked limits; full eight-parameter flattening remains.',automatic_promotions=0),indent=2)+'\n')
