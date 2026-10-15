from sage.all import *
from itertools import combinations
from pathlib import Path
import json
D=Path(__file__).parent;K=QuadraticField(-11,'r');rr=K.gen();P=Qp(3,35);rt=next(v for v in P(-11).sqrt(all=True)if(v-1).valuation()>0);emb=K.hom([rt],P)
model=json.load(open('campaign-code/theory400/geometry/remaining-junctions-v1.json'))['crystalline_exact_model'];weights=[1,2,3,4,5,10,9,8,7,6];coef={k:K(model['matrix_coefficients'][str(k)])for k in weights};labels=list(combinations(range(10),2));idx={v:i for i,v in enumerate(labels)};FF=matrix(K,45)
for j,(a,b)in enumerate(labels):
 ka,kb=weights[a],weights[b];im=[weights.index(3*ka%11),weights.index(3*kb%11)];sgn=1 if im[0]<im[1]else-1;FF[idx[tuple(sorted(im))],j]=sgn*coef[ka]*coef[kb]
def eliminate(d,precision=7):
 mod=3**precision;A=matrix(Integers(mod),d);U=identity_matrix(Integers(mod),45);V=matrix(U);es=[]
 def val(a):return precision if not a else ZZ(int(a)).valuation(3)
 for k in range(45):
  e,i,j=min((val(A[i,j]),i,j)for i in range(k,45)for j in range(k,45))
  if e==precision:break
  A.swap_rows(k,i);U.swap_rows(k,i);A.swap_columns(k,j);V.swap_columns(k,j)
  pivot=int(A[k,k]);unit=ZZ(pivot//3**e).inverse_mod(mod);A.rescale_row(k,unit);U.rescale_row(k,unit)
  for i in range(k+1,45):
   if A[i,k]:
    a=int(A[i,k])//3**e;A.add_multiple_of_row(i,k,-a);U.add_multiple_of_row(i,k,-a)
  for j in range(k+1,45):
   if A[k,j]:
    a=int(A[k,j])//3**e;A.add_multiple_of_column(j,k,-a);V.add_multiple_of_column(j,k,-a)
  es.append(int(e))
 assert A==U*matrix(Integers(mod),d)*V and all(not A[i,j]for i in range(45)for j in range(45)if i!=j)
 return es,U,V,A
rows=[]
for n,r in [(3,3),(4,4),(6,5),(6,7),(8,8),(12,12),(18,18),(2,2)]:
 Fn=FF**n;ev=[ZZ(emb(next(v for v in Fn.column(j)if v)).valuation())for j in range(45)];N=diagonal_matrix(K,[3**max(r-e,0)for e in ev]);dd=N-Fn*N/3**r
 dmod=matrix(ZZ,45,45,[int(emb(v).lift())%(3**7)for v in dd.list()]);es,U,V,A=eliminate(dmod)
 rationalrank=dd.rank();assert len(es)==rationalrank
 tors=[e for e in es if e>0]
 rows.append(dict(iterate=n,level=r,rational_kernel_rank=45-rationalrank,pivot_valuations=es,torsion_exponents=tors,higher_Bockstein_ranks={str(k):es.count(k)for k in range(1,7)},original_domain_surviving_columns_mod3=[list(map(int,V.column(j).change_ring(GF(3))))for j,e in enumerate(es)if e>0],original_codomain_detecting_rows_mod3=[list(map(int,U.row(j).change_ring(GF(3))))for j,e in enumerate(es)if e>0],U_mod3_7=[list(map(int,row))for row in U],V_mod3_7=[list(map(int,row))for row in V],diagonal_mod3_7=list(map(int,A.diagonal()))))
 print(n,r,tors,flush=True)
out=dict(schema='Theory417C11HigherBockstein-v1',status='PASS',automatic_promotions=0,receiver='Actual C11 exterior-square two-term Nygaard matrices with original allprecisionCechunitgauge',precision=7,rows=rows,meaning='Exact Z/3^7 unimodular U,V satisfyUDV=diag3^e, plus independently exact rational rank; e≤6 are exact valuations. In these retained chainbases kth Bockstein acts isomorphically on pivots with e=k and vanishes on the other surviving coordinates. Finite coefficient columns/rows explicitly transport to original receiver.',guards=['This is the two-term linear return complex, not full derivedsyntomic/PD or solidcomparison.','Column transformations retained: pivot valuations alone do not supply actual connectingmap.','No coefficient-semilinear comparison is claimed over arbitraryextension; fixed F3-return gauge.'],remaining='Construct actual maps from the current AS3/Witt dt/cup complexes to this full filtered receiver and original95 endpoints; integralA5 marking remainsdistinct.')
(D/'C11-higher-Bockstein-output-v1.json').write_text(json.dumps(out,indent=1)+'\n');print('PASS C11 higherBockstein actualbasis')
