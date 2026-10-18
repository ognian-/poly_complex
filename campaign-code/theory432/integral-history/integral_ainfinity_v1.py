"""Minimal coefficient localization and exact metric obstruction for actual historyAinfinity maps."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2]
src=(R/'campaign-code/theory430/integral-history/cup_homotopy_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory430/integral-history/cup_homotopy_v1.py')};exec(src[:src.index('rows=[]')],ns)
counts,z,delta,cup,decode,bounds=[ns[k]for k in ['counts','z','delta','cup','decode','bounds']]
rows=[]
for case in[0,1]:
 dat=json.loads(gzip.decompress((R/f'campaign-code/theory429/integral-history/coupling-chain-{case}-matrices-v1.json.gz').read_bytes()));F={0:decode(dat['F0']).T,1:decode(dat['F1']).T,2:identity_matrix(QQ,486),3:identity_matrix(QQ,324)};hh=decode(dat['H0']).T;den=ZZ(lcm([F[0].denominator(),F[1].denominator(),hh.denominator()]));primes=den.prime_divisors();assert den==F[0].denominator()
 def ff(k,a):return F[k]*a if k in F else z(k)
 def h(k,a):return hh*a if k==1 else z(k-1)
 def B(p,a,q,b):return cup(p-1,h(p,a),q,ff(q,b))+ZZ(-1)**p*cup(p,a,q-1,h(q,b))-h(p+q,cup(p,a,q,b))
 def fn(xs):
  p,a=xs[0];n=len(xs)
  if n==1:return ff(p,a)
  if n==2:return ZZ(-1)**p*B(p,a,*xs[1])
  return ZZ(-1)**p*cup(p-1,h(p,a),sum(t[0]for t in xs[1:])-n+2,fn(xs[1:]))
 checks=[]
 for n,seed in[(6,11),(7,17),(8,23)]:
  xs=[(1,vector(ZZ,[((i+seed*j+3)%13)-6 for i in range(324)]))for j in range(n)];f=fn(xs);d=ZZ(f.denominator());assert (den**n)%d==0 and f
  lhs=-delta(1,f)
  for i in range(1,n):lhs-=cup(1,fn(xs[:i]),1,fn(xs[i:]))
  rhs=z(2)
  for j,(_,a)in enumerate(xs):rhs+=fn(xs[:j]+[(2,-delta(1,a))]+xs[j+1:])
  for j in range(n-1):rhs+=fn(xs[:j]+[(2,-cup(1,xs[j][1],1,xs[j+1][1]))]+xs[j+2:])
  assert lhs==rhs
  pp=next(p for p in prime_range(2,50)if p not in primes);mod=lambda v:vector(GF(pp),[GF(pp)(q.numerator())/GF(pp)(q.denominator())for q in v]);assert mod(lhs)==mod(rhs)
  checks.append(dict(arity=n,seed=seed,denominator=str(d),denominator_divides_D_power=True,reduction_prime=int(pp),bar_identity_QQ_and_mod_prime=True,nonzero=True))
 prime_witnesses=[]
 for p in primes:
  i,j,a=next((i,j,a)for(i,j),a in F[0].dict().items()if a.denominator()%p==0);prime_witnesses.append(dict(prime=int(p),row=int(i),column=int(j),coefficient=str(a)))
 determinant=F[0].det();assert abs(determinant)<1
 assert all(sum(row)==1 and all(x>=0 for x in row)for row in F[0].rows())
 rownorms=[row*row for row in F[0].rows()];mixed=next(i for i,v in enumerate(rownorms)if v<1)
 badentry=prime_witnesses[0];indicator=z(0);indicator[badentry['column']]=1;assert (F[0]*indicator)[badentry['row']].denominator()>1
 rows.append(dict(case=case,D=str(den),minimal_localization_primes=list(map(int,primes)),necessary_arity1_witnesses=prime_witnesses,changed_higher_arity_checks=checks,degree0_rank=int(F[0].rank()),determinant=str(determinant),mixed_stochastic_row=int(mixed),mixed_row_norm_square=str(rownorms[mixed]),all_n_denominator_bound='D^n onintegralinputs by suspendedrecursiveformula',no_metric_refinement='Thefixedf1 cannot preserve any nondegenerate bilinear degree0pairing: determinantabs<1, whereas F^tGF=G withdetGnonzero forcesdetF²=1. HigherTaylorcoefficients cannot repair arity1 metricidentity.',integral_refinement_guard='AnintegralAinfinity map withthisexactf1 is impossible; a differentintegral representative, includingidentity, isnot excluded.'))
 print('case',case,'D',den,'rank',F[0].rank(),flush=True)
out=dict(schema='Theory432ActualHistoryMinimalLocalization-v1',status='PASS',rows=rows,all_arity_theorem='Over Z[1/D], originalintegraldifferential/cup and h,F define the samecofreebarrecursion. No newprimes occur; f_n hasdenominator dividingD^n. ChainhomotopyF-id=dh+hd exists overthisring, hence quasi-isomorphism and every good-prime reduction. The primewitnesses prove minimality amonglocalizations ofZ preservingf1.',source='BandieraSchaetz1607.03654v2 AppendixA cofreebar signs; explicit receiver-local coefficient induction',remaining='Cyclic/Floer pairing andglobalfilteredCechcomparison needactualnewmaps; positive/integral changesoff1 andoriginal95interfacesremain. No nativeconstructororphysicalclock.',automatic_promotions=0)
(D/'integral-ainfinity-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
