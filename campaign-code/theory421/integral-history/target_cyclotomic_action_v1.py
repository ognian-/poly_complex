from sage.all import *
from pathlib import Path
import json,runpy
D=Path(__file__).parent;compute=runpy.run_path('campaign-code/theory420/geometry/hyperelliptic_cech_service_v1.py')['compute'];R=PolynomialRing(QQ,'T');T=R.gen();rows=[]
for g in [2,3]:
 counts=[]
 for n in range(1,2*g+1):
  k=GF(3**n,'a');counts.append(1+sum(1 if x**(2*g+1)-1==0 else 2 if (x**(2*g+1)-1).is_square()else 0 for x in k))
 powers=[3**n+1-counts[n-1]for n in range(1,2*g+1)];c=[QQ(1)]
 for j in range(1,2*g+1):c.append(-sum(c[j-k]*powers[k-1]for k in range(1,j+1))/j)
 cp=sum(c[j]*T**(2*g-j)for j in range(2*g+1));print(g,cp,flush=True)
 # Frobenius candidate sqrt(-3)=F³/3 requires exact integrality of this marked lattice.
 data=compute(g,precision=9);F=matrix(ZZ,data['F']);p=3**9
 if g==3:
  assert cp==T**6+27;C=F**3;minv=min(a.valuation(3)for a in C.list()if a);assert minv==0
  witness=next((i,j,int(C[i,j]%3))for i in range(6)for j in range(6)if C[i,j]%3)
  action=dict(candidate='sigma=(−I+F³/3)/2',rational_relation='sigma²+sigma+I=0 from F6=−27I',integral=False,F3_min_valuation=int(minv),nondivisible_entry=witness,changed_precision=9)
 else:action=dict(candidate='Q3[F] quadratic subfield test',factorization=str(cp.factor()))
 rows.append(dict(genus=g,point_counts=counts,Frobenius_polynomial=str(cp),action_probe=action))
out=dict(schema='Theory421ActualTargetCyclotomicAction-v1',status='PASS-EXACT-BOUNDED-OBSTRUCTION',rows=rows,automatic_promotions=0,receiver='Actual A5/J7 curves y²=x^(2g+1)−1 overF3; original integral Cech basis.',proof='Finite point counts through2g determine Weil polynomial by Newton identities. J7 has rational Frobenius-polynomial cube root action, but one actual F³ entry is a3-adicunit, so this specific sigma fails integrality. This is a changed target-action probe, not a curve-automorphism argument.',remaining='Other F/V-commuting rational conjugates or nonpolynomial specialfiber Jacobian endomorphisms, stable integral lattice modification and originalAS3 marked coefficient map remain. No nonexistence of all targetOactions is claimed.')
(D/'target-cyclotomic-action-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS rationalJ7actionintegralityhostile')
