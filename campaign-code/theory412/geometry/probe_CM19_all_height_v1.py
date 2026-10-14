from sage.all import *
from pathlib import Path
import json,numpy as np,time,math
D=Path(__file__).parent;start=time.time();E=CyclotomicField(19);z=E.gen()
def census(p, selected):
 d=next(a for a in range(2,p)if kronecker(a,p)==-1);F=GF(p);R=PolynomialRing(F,'a');a=R.gen();K=GF(p*p,'a',modulus=a*a-d);gg=K.multiplicative_generator();g0,g1=map(int,gg._vector_());N=p*p;X=np.arange(N,dtype=np.int64)%p;Y=np.arange(N,dtype=np.int64)//p
 char=np.full(N,-1,dtype=np.int64);u,v=1,0
 for j in range(N-1):char[u+p*v]=j%19;u,v=(u*g0+d*v*g1)%p,(u*g1+v*g0)%p
 assert (u,v)==(1,0) and np.count_nonzero(char<0)==1
 rel=int(discrete_log(F(gg**(p+1)),F.multiplicative_generator()))%19;c1=np.full(p,-1,dtype=np.int64);u=1;g=int(F.multiplicative_generator())
 for j in range(p-1):c1[u]=j%19;u=u*g%p
 def mul(U,V,W,Z):return ((U*W+d*V*Z)%p,(U*Z+V*W)%p)
 b0,b1=X.copy(),Y.copy();h0,h1=(1-X)%p,(-Y)%p
 for j in range(18):b0,b1=mul(b0,b1,h0,h1)
 rows=[]
 for lam in selected:
  f0,f1=mul(b0,b1,(1-lam*X)%p,(-lam*Y)%p);codes=char[f0+p*f1];cnt=np.bincount(codes[codes>=0],minlength=19);cnt1=[0]*19
  for t in range(p):
   yy=t*pow(1-t,18,p)*(1-lam*t)%p
   if yy:cnt1[int(c1[yy])]+=1
  tr=-sum(ZZ(cnt1[j])*z**j for j in range(19));tr2=-sum(ZZ(int(cnt[j]))*z**(rel*j)for j in range(19));det=(tr*tr-tr2)/2;ratio=tr*tr/det;disc=tr*tr-4*det
  # Both separate conditions retained; nonintegrality alone does not remove rational eigenline.
  integ=bool(ratio.is_integral());sq=bool(disc.is_square())
  rows.append({'lambda':lam,'trace':str(tr),'determinant':str(det),'ratio_integral':integ,'disc_square':sq,'excluded':not sq and not integ,'Fp_counts':cnt1,'Fp2_counts':list(map(int,cnt))})
 out={'prime':p,'rows':rows,'unexcluded_residues':[r['lambda']for r in rows if not r['excluded']],'norm_character_relabelling':rel};print('census',p,out['unexcluded_residues'],'elapsed',time.time()-start,flush=True);return out

primes=[191,229,419,457];M=prod(primes);a=2*M+1;b=2;p=571
assert gcd(a,b)==1 and a not in[0,b] and gcd(a*b*(a-b),M)==1
assert all((a*inverse_mod(b,q))%q==(q+1)//2 for q in primes)
lam=int((a*inverse_mod(b,p))%p);assert lam not in[0,1]
new=census(p,[lam]);assert new['rows'][0]['excluded']
newM=M*p
survivor_a=2*newM+1
assert all((survivor_a*inverse_mod(2,q))%q==(q+1)//2 for q in primes+[p])
out={'schema':'Theory412CM19AllHeightSieveBoundary-v1','literal_family':'y19=x(1-x)^18(1-lambda*x)','inherited_exact_primes':primes,'all_height_survivor_condition':'For coprime a,b, every inherited prime either has bad reduction or lambda=1/2 iff M divides a*b*(a-b)*(2*a-b). This is an exact necessary survivor criterion, not a CM characterization.','M':int(M),'infinite_good_reduction_progression':'lambda_t=(2*M*t+1)/2 for every integer t; all inherited primes are good and see1/2. For nonzero t these are not the harmonic donor.','changed_unbounded_height_donor':[int(a),int(b)],'new_prime_probe':new,'selected_donor_excluded':True,'new_sieve_still_incomplete_witness':[int(survivor_a),2],'unbounded_no_go':'Any finite collection of good-prime residue filters which retains harmonic1/2 has an infinite rational progression of nonharmonic points indistinguishable from1/2 at those primes. Adding finitely many primes can never by itself prove a global rational-donor exclusion.','CM_type_guard':'The actual harmonic donor1/2 has the completed wrong CMtype. Sharing its residue at finitely many primes does not share its characteristiczero CMtype; neither the progression nor the new survivor is asserted to have any CM factor.','remaining':'A characteristiczero geometric/type argument, certified algebraic-parameter factor construction, or a genuinely uniform arithmetic theorem beyond finite residue sieving, retaining required field/type/polarization and six mixed CH2 supports.','automatic_promotions':0,'seconds':time.time()-start}
(D/'CM19-all-height-sieve-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all-height finite-sieve boundary; new huge donor excluded at571',a,b,lam,flush=True)
