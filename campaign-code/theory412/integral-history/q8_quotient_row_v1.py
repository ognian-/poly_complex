from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;p=json.load(open('campaign-code/theory405/integral-history/q8-permutation-v1.json'));a=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));m=a['quotient_multiplication'];G=sorted(map(int,p['actions_in_new_basis']));e=next(g for g in G if all(m[g][h]==h for h in G));inv={g:next(h for h in G if m[g][h]==e)for g in G};N=[g for g in G if g!=e];A={g:matrix(ZZ,p['actions_in_new_basis'][str(g)])for g in G};P=matrix(ZZ,p['integral_change_basis']);dual=P.inverse().T;rows=[]
for orbit in [list(range(4)),list(range(4,8))]:
 x0=orbit[0];perm={g:{x:next(i for i in orbit if A[g][i,x])for x in orbit}for g in G};H=[g for g in G if perm[g][x0]==x0];assert len(H)==2;z=next(g for g in H if g!=e);reps={x:next(g for g in G if perm[g][x0]==x)for x in orbit}
 def hs(gs,x):
  out=[]
  for g in gs:
   y=perm[inv[g]][x];h=m[m[inv[reps[x]]][g]][reps[y]];assert h in H;out.append(int(h==z));x=y
  return out
 def f(gs):
  v=[0]*9
  for x in orbit:
   w=hs(gs,x);v[x]=w[0]*w[1]*w[2]*w[3]
  return vector(ZZ,v)
 def b(gs):
  v=[0]*9
  for x in orbit:
   w=hs(gs,x);v[x]=w[0]*w[1]*w[2]
  return vector(ZZ,v)
 F={t:f(t)for t in product(G,repeat=4)};B={t:b(t)for t in product(G,repeat=3)}
 def delta(fun,t):
  val=A[t[0]]*fun[t[1:]]
  for j in range(len(t)-1):val+=(-1)**(j+1)*fun[t[:j]+(m[t[j]][t[j+1]],)+t[j+2:]]
  return val+(-1)**len(t)*fun[t[:-1]]
 for t in product(N,repeat=5):assert delta(F,t)==0
 for t in product(N,repeat=4):assert delta(B,t)==2*F[t]
 assert F[z,z,z,z][x0]==1
 rows.append({'orbit':orbit,'stabilizer':H,'coset_representatives':reps,'normalized_degree4_dual_original9':[[*t,list(map(int,dual*v))]for t,v in F.items()if e not in t and v],'normalized_degree3_double_filler_original9':[[*t,list(map(int,dual*v))]for t,v in B.items()if e not in t and v],'nonzero_C2_restriction_value_at_zzzz':1,'all7pow5_cocycle_checks':7**5,'all7pow4_double_checks':7**4})
out={'schema':'Theory412ActualQ8QuotientRowCocycles-v1','status':'PASS','automatic_promotions':0,'receiver':'E2^(4,2) quotientrow on actualdual H2(N,Z) marking, with explicitpositive-degree UCTadapter; notyet cochainsontotalarithmeticextension','rows':rows,'authority':'Explicitnormalizedintegralbarrepresentatives for bothC2summands ofE2^(4,2), withliteral doubledfillers, afterthe actualunimodulardual permutationbasis. CentralC2restriction provesorder2.','source_mechanism':'Shapiro cochainmap using retainedcosetrepresentatives and coefficient1barfaces; coinducedcoordinates useg^-1 variance.','new_filtration_probe':'Insert each displayeddegree4 row2cochain in the actual extensiontotalcomplex. The next required correction lies in bar-degree5/verticaldegree1 and is obtained only after lifting dualH2classes to the original31relationcochains. Existingouteractions are strictonly up to savedrelationdisk homotopies, so row2 doubledfillers cannot determine totalH6kernel-valued doubles. This narrowsmissingproducer to those explicitlower-row corrections onthese twoactualinputs.','hostile':'Reporting2b=delta as a totalH6splitting substitutesE2representatives for totalfilteredlifts and is rejected. CovariantH2vectors withoutdualP^-T wouldbe wrongcohomologyvariance.','remaining':'Actual31celllower-row corrections/sectionhigherhomotopies for these supplied2quotientcocycles, theirtotaldoubles, and orientedc2comparison.'}
(D/'q8-quotient-row-v1.json.gz').write_bytes(gzip.compress((json.dumps(out)+'\n').encode(),mtime=0));print('PASS bothactualquotientC2E2cocycles anddoublefillers')
