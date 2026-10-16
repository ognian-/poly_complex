from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();o=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));B=PolynomialRing(QQ,8,'b');bb=B.gens();KB=B.fraction_field();A=PolynomialRing(KB,names=tuple('a'+str(i)for i in range(8))+('inv',));aa=A.gens()[:8];inv=A.gen(8);K=A.fraction_field();S=PolynomialRing(K,6,'x');G=list(map(S,o['equations']));mons=list(S.monomials_of_degree(2));M=matrix(K,[[f.monomial_coefficient(m)for m in mons]for f in G]);ev=lambda f:KB(f.numerator()(*bb,0))/KB(f.denominator()(*bb,0));N=matrix(KB,[[ev(c)for c in row]for row in M]);ker=N.right_kernel_matrix();eqs=[A(c.numerator())for c in (M*ker.transpose()).list()if c];eqs.append((1+3*aa[4])*inv-1);J=A.ideal(eqs);print('built',len(eqs),time.time()-start,flush=True);gb=J.groebner_basis();point=A.ideal([aa[i]-bb[i]for i in range(8)]+[inv-1/(1+3*bb[4])]);assert J==point

rows=[]
for i in range(8):
 target=aa[i]-bb[i]
 coeff=target.lift(J)
 assert sum(c*f for c,f in zip(coeff,J.gens()))==target
 rows.append(dict(coordinate=i,coefficients=list(map(str,coeff)),multiplier_degrees=[int(c.degree())for c in coeff if c],max_degree=max(int(c.degree())for c in coeff if c)))
 print('lift',i,rows[-1]['max_degree'],time.time()-start,flush=True)
(D/'cubic-generic-lift-output-v2.json').write_text(json.dumps(dict(schema='Theory424CubicGenericMacaulayLift-v1',status='PASS',parameter_variables=list(map(str,bb)),equations=list(map(str,J.gens())),rows=rows,seconds=time.time()-start),indent=2)+'\n')
