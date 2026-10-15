from sage.all import *
from pathlib import Path
from itertools import product
from random import Random
import json
D=Path(__file__).parent
src=Path(Path('campaign-code/theory417/integral/heisenberg_coherence_v1.py')).read_text();ns={};exec(src[src.index('def mul('):src.index('P=PolynomialRing')],ns);mul,alpha,delta= [ns[k]for k in ['mul','alpha','delta']]
def compositions(n):return [k for k in product(range(n+1),repeat=n)if sum(k)==n and all(sum(k[:j])<=j for j in range(1,n))]
def bc(x,n):return prod(x-j for j in range(n))/factorial(n)
def T(n,g):
 assert len(g)==2*n+1
 ys=[g[2*i][1]+g[2*i+1][1]for i in range(1,n)]+[g[2*n][1]]
 return-prod(alpha(g[2*i],g[2*i+1])for i in range(n))*sum(prod(bc(y,k)for y,k in zip(ys,m))for m in compositions(n))
rows=[];rng=Random(4172)
for n in [5,6]:
 P=PolynomialRing(QQ,3*(2*n+2),'v');v=P.gens();g=tuple(tuple(v[3*i+j]for j in range(3))for i in range(2*n+2));lhs=delta(lambda *a:T(n,a),g);rhs=sum(T(j,g[:2*j+1])*T(n-j,g[2*j+1:])for j in range(1,n));assert lhs==rhs
 rows.append({'n':n,'degree':2*n+1,'Catalan_composition_count':len(compositions(n)),'compositions':compositions(n),'symbolic_variables':len(v),'identity_terms':len(lhs.monomials()),'universal_polynomial_identity':True})
 for _ in range(100):
  a=tuple(tuple(ZZ(rng.randrange(-5,6))for _ in range(3))for i in range(2*n+2));assert T(n,a[:-1])in ZZ;assert delta(lambda *b:T(n,b),a)==sum(T(j,a[:2*j+1])*T(n-j,a[2*j+1:])for j in range(1,n))
 print('PASS',n,len(lhs.monomials()),flush=True)
# Fifth arity is a changed exact test only; no universal theorem from samples.
for _ in range(150):
 n=5;a=tuple(tuple(ZZ(rng.randrange(-3,4))for _ in range(3))for i in range(2*n+2));assert T(n,a[:-1])in ZZ;assert delta(lambda *b:T(n,b),a)==sum(T(j,a[:2*j+1])*T(n-j,a[2*j+1:])for j in range(1,n))
out={'schema':'Theory418HeisenbergCatalanHigherCoherence-v1','status':'PASS-SCOPED','automatic_promotions':0,'formula':'T_n(g1,...,g_(2n+1))=-product_(i=0..n-1) alpha(g_(2i+1),g_(2i+2)) * sum_(k in Catalan_n) product_j binom(Y_j,k_j), Y=(y3+y4,...,y_(2n-1)+y_(2n),y_(2n+1)); sum k=n and sum first j k <=j for1<=j<n.','proved_identity':'delta T_n=sum_(i=1..n-1) T_i cup T_(n-i) for n=5,6, by universal polynomial expansion overQQ; all values integral by binomial formula.','rows':rows,'n5_changed_integer_checks':150,'n5_compositions':len(compositions(5)),'all_arity_authority':'Allarity remains CONJECTURE; n5 andn6 now have universalpolynomialproofs. Sampledcontrols provide noallarityproof.','remaining':'Find a universal Catalan identity proof or independent cellular contraction, and transport actual higher corrections through prescribed original geometric chain maps.'}
(D/'heisenberg-catalan-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
