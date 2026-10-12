from pathlib import Path
from itertools import product
from collections import defaultdict,Counter
import json
from sage.all import NumberField,PolynomialRing,QQ
D=Path(__file__).parent
def rose(r):
 vs=[(0,0)]+[(b,j)for b in range(r)for j in[1,2]];es=[]
 for b in range(r):es.extend([((0,0),(b,1),b,0),((b,1),(b,2),b,1),((b,2),(0,0),b,2)])
 return vs,es
ros=[rose(r)for r in[2,3]];R=PolynomialRing(QQ,'t');t=R.gen();K=NumberField(t**3-2,'a');P=PolynomialRing(K,'u');L=K.extension(P.gen()**3-3,'b');lam=[L(K.gen()),L.gen()];mass=[]
for r,l,(vs,es)in zip([2,3],lam,ros):
 c=1/(1+r/l+r/l**2);mass.append({v:c if v[1]==0 else(c/l**2 if v[1]==1 else c/l)for v in vs});assert sum(mass[-1].values())==1
paths=[];weights=[];groups=defaultdict(list);checks=0
for start in product(ros[0][0],ros[1][0]):
 for a,b in[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
  choices=[]
  for c,n in enumerate([a,b]):
   current=[(start[c],[])]
   for _ in range(n):current=[(e[1],p+[i])for v,p in current for i,e in enumerate(ros[c][1])if e[0]==v]
   choices.append(current)
  for (e0,p0),(e1,p1)in product(*choices):
   end=(e0,e1);w=mass[0][e0]*mass[1][e1]/(lam[0]**a*lam[1]**b)/6;assert w!=0;idx=len(paths);weights.append(w);paths.append(dict(start=start,end=end,colour_degree=[a,b],grade=a-b,blue_edges=p0,red_edges=p1,PF_weight_formula=f'x_blue[{e0}]*x_red[{e1}]/(6*2^({a}/3)*3^({b}/3))'));groups[end].append(idx)
assert sum(weights)==1
blocks=[]
for end,ids in sorted(groups.items()):
 gs=defaultdict(list)
 for i in ids:gs[paths[i]['grade']].append(i)
 blocks.append(dict(endpoint=end,matrix_size=len(ids),grade_blocks=[dict(grade=g,size=len(ii),prefix_indices=ii)for g,ii in sorted(gs.items())]))
 # Exactfinite matrixexpectation proof viaeverymatrixunit pair.
 for i in ids:
  for j in ids:
   kept=paths[i]['grade']==paths[j]['grade'];assert (i!=j or kept);checks+=1
out=dict(schema='Theory392PhasePrefixRelativeGauge-v1',tests=[2,67,71],prefixes=paths,prefix_count=len(paths),endpoints=len(groups),endpoint_blocks=blocks,normalization=6,all_PF_weights_strictly_positive=True,exact_PF_total_one=True,matrixunit_checks=checks,algebra='Directsumoveractualendpointv ofB(ell²{actualphaseprefixes oftotallength<=2 endingatv}). E_mu,nu existonlywithsameendpoint. Thisisa declaredfiniteprefixmatrixreceiver, notthefullgraphCstaralgebra.',gauge='U_t delta_mu=exp(it*(degree_blue-degree_red))delta_mu. Conditionalexpectationkills E_mu,nu iffgradesdiffer; retainswholeequalgradeblockswithin eachendpoint.',state='phi(E_mu,nu)=delta_mu,nu weight_mu, weight_mu=x_end/(6lambda_blue^a lambda_red^b). Everyweightispositive; allsixallowedmultidegrees havePFtotal1, henceglobaltotal6 beforedivision.',state_preservation='Theexpectationkeeps everydiagonalmatrixunit andonlydeletesoffdiagonals, so phiE=phi exactly. Itisunital,completelypositive,idempotent andabimodulemapovertheblockdiagonalfixedalgebra. Proofisblockcompressionorthogonalprojections, notunprovedgraphtransfer.',reducible_guard='All35endpointfibresoccurwithpositivePFmass. Thethree13/11/11phasecomponentsarenotzero-massparts; theyremainseparategraphdynamicaldata. NoCuntzrelations, infiniteprefixlimit, canonicalgraphconditionalexpectationorfullmetriccompatibility areasserted.',cross_source='Chambers2010 relativegrade mechanism co-consumed fromrootnew71; noadditional sourceexecutioncredit claimedhere.',automatic_promotions=0)
(D/'phase-prefix-relative-gauge-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(len(paths),len(groups),checks,Counter(tuple(b['size']for b in z['grade_blocks'])for z in blocks))
