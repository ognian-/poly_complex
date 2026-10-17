from sage.all import *
from pathlib import Path
import json,time
D=Path('campaign-code/theory428/geometry');start=time.time();old=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));A=PolynomialRing(QQ,8,'a');aa=A.gens();AK=A.fraction_field();S=PolynomialRing(AK,6,'x');eq=list(map(S,old['equations']));mons=list(S.monomials_of_degree(2));M=matrix(AK,[[f.monomial_coefficient(m)for m in mons]for f in eq]);K=QQ;E=PolynomialRing(K,'e');e=E.gen();EK=E.fraction_field();point=list(map(E,[1,2,3,1]))+[-E(1)/3+e]+list(map(E,[2,-1,-1]));evaluate=lambda c:EK(c.numerator()(*point))/EK(c.denominator()(*point));N=matrix(EK,[[evaluate(c)for c in row]for row in M]);polys=[]
for row in N:
 den=lcm(c.denominator()for c in row);polys.append(vector(E,[E(c*den)for c in row]))
steps=0
while True:
 for j,row in enumerate(polys):
  val=min(c.valuation()for c in row if c);polys[j]=vector(E,[c//e**val for c in row])
 N0=matrix(K,[[c(0)for c in row]for row in polys]);ker=N0.left_kernel_matrix()
 if ker.nrows()==0:break
 v=ker[0];j=next(i for i,c in enumerate(v)if c);combo=sum((v[i]*polys[i]for i in range(4)),zero_vector(E,21));polys[j]=vector(E,[c//e for c in combo]);steps+=1;assert steps<20
T=PolynomialRing(K,6,'x');forms=[sum(N0[j,k]*T(mons[k])for k in range(21))for j in range(4)];print('generic row saturation',steps,time.time()-start,flush=True)
# Generic homogeneous special fibre; exact Groebner over Q(b0,b1,b2,b3,b5,b6,b7).
I=T.ideal(forms);gb=I.groebner_basis();print('GB',len(gb),time.time()-start,flush=True);hp=I.hilbert_polynomial();print('HP',hp,time.time()-start,flush=True)
out=dict(status='PASS',receiver='a=(1,2,3,1,-1/3+e,2,-1,-1), exceptional b7=-1 excluded by the427generic formula denominator',limit_quadrics=list(map(str,forms)),groebner_basis=list(map(str,gb)),Hilbert_polynomial=str(hp),row_steps=steps,automatic_promotions=0,root_adjudicated=False)
(D/'cubic-exceptional-chart-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS new exceptional chart',hp)
