from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();B=324;orders=[n for n in range(2,2*B*B+1)if euler_phi(n)<=B];print('orders',len(orders),'max',max(orders),time.time()-start,flush=True);rows=[]
for r in json.load(open(D/'cm19-frobenius-split-output-v1.json'))['rows']:
 prime=r['prime'];F=GF(1000003);T=PolynomialRing(F,'t');t=T.gen();S=PolynomialRing(T,'x');x=S.gen();Q=PolynomialRing(ZZ,'x');P=Q(r['Frobenius_polynomial']);f=S(P.list());g=sum(T(P[i])*t**i*x**i for i in range(19));rr=T(f.resultant(g));assert rr.degree()==324;hits=[]
 for n in orders:
  cp=T(cyclotomic_polynomial(n))
  if not rr%cp:hits.append(n)
 assert not hits,(prime,hits)
 rows.append(dict(prime=prime,auxiliary_reduction_prime=1000003,ratio_resultant_degree=rr.degree(),ratio_resultant_coefficients=list(map(int,rr)),cyclotomic_orders_tested=len(orders),largest_tested_order=max(orders),nontrivial_cyclotomic_divisors=[],all_powers_of_Frobenius_have_distinct_conjugates=True,absolutely_simple=True))
 print('PASS no-root-unity-ratios',prime,time.time()-start,flush=True)
out=dict(schema='Theory429CM19AbsoluteSimplicityCertificates-v1',status='PASS',rows=rows,finite_bound='A ratio of two degree18 algebraicnumbers hasdegree≤324. If rootunityofordern thenphi(n)≤324. Sincephi(n)^2≥n/2, n≤209952. Every suchn ischecked.',reduction_proof='If a cyclotomicpolynomial divides the integer ratioresultant in characteristiczero, it dividesits reductionmod1000003. No divisor survives; leadingcoefficients nonzero. Thus no distinctFrobeniusconjugates have rootunityratio.',conclusion='BothordinaryirreducibleFrobeniusreductions areabsolutelysimple. Theirgeometricendomorphismalgebras aretheirdegree18Frobeniusfields. Distinctfielddiscriminants plus knownRMdegree9 imply EndbarQ(J)=Q(zeta19+zeta19^-1), hence this actualgenus9donor isnotCM.',guard='This concerns the literalnew427quotient W²=(Z−2)(D19(Z)+6), not allCM19 targets or allPrymcorrespondences. Specialization injection and ordinarysimpleTate theorem are namedexternalproof inputs.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'cm19-absolute-simplicity-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
