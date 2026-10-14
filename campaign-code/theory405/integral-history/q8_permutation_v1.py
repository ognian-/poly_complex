from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory404/integral-history/q8-h2-v1.json'));acts={int(g):matrix(ZZ,v)for g,v in p['Q8_actions'].items()};G=sorted(acts);I=identity_matrix(ZZ,9);inv=matrix(ZZ,p['invariant_basis']);e=next(g for g,A in acts.items()if A==I);orbits=[]
for vals in list(I.rows())+[vector(ZZ,v)for v in product([-1,0,1],repeat=9)if sum(abs(x)for x in v)==2]:
 orb=[]
 for g in G:
  w=acts[g]*vals
  if w not in orb:orb.append(w)
 if len(orb)==4:
  B=matrix(ZZ,orb).T
  if B.rank()==4 and abs(B.column_module().saturation().index_in(B.column_module()))==1:orbits.append(B)
print('candidate permutation orbits',len(orbits),flush=True)
found=None;best=0
for B,C in combinations(orbits,2):
 U=B.augment(C)
 if U.rank()!=8:continue
 # determinant linear functional on invariant lattice; gcd1 gives unimodular completion.
 ds=vector(ZZ,[U.augment(v.column()).det()for v in inv.rows()]);gg=gcd(ds)
 if gg==1:
  z=list(ds);g=ZZ(0);co=vector(ZZ,3)
  for i,a in enumerate(z):
   gg,u,v=xgcd(g,a);co*=u;co[i]+=v;g=gg
  w=co*inv;P=U.augment(w.column());assert abs(P.det())==1;found=P;break
if found is None:
 out={'schema':'Theory405Q8PermutationModuleProbe-v1','status':'BOUNDED-NO-UNIMODULAR-DECOMPOSITION','candidate_orbits':len(orbits),'search_bound':'originalunitvectors and integralcoefficientL1norm2, pairs of4orbits plusoneinvariantvector','remaining':'No unrestricted permutation-decomposition exclusion; broaden vectors or compute integral module class.'}
else:
 Pi=found.inverse();changed={str(g):Pi*A*found for g,A in acts.items()};assert all(A in MatrixSpace(ZZ,9)and all(a in[0,1]for a in A.list())and all(sum(r)==1 for r in A.rows())and all(sum(c)==1 for c in A.columns())for A in changed.values())
 central=next(g for g,A in acts.items()if A==I and g!=e) if sum(A==I for A in acts.values())>1 else None
 out={'schema':'Theory405Q8IntegralPermutationDecomposition-v1','status':'PASS','integral_change_basis':[[int(a)for a in r]for r in found.rows()],'determinant':int(found.det()),'actions_in_new_basis':{g:[[int(a)for a in r]for r in A.rows()]for g,A in changed.items()},'module':'Z[Q8/C2] ⊕ Z[Q8/C2] ⊕ Z','proof':'Both firstfour-columnandsecondfour-columnorbits have pointstabilizerC2(thecentralinvolution), lastcolumnfixed; thechangebasisdeterminant±1 provesactualintegralmoduledecomposition.','cohomology_by_Shapiro':{'H1':'0','H2':'(Z/2)^4','H3':'0','H4':'Z/2⊕Z/2⊕Z/8'},'LHS_guard':'TheseareactualE2coefficients fororiginalH2(N,Z), notvaluesofLHStransgressions. Periodicstandardcoefficientgeneratorsstillneedmatchingtooriginalsectionhomotopies.','automatic_promotions':0}
(D/'q8-permutation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'])
