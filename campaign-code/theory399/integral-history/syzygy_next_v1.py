from sage.all import *
from itertools import product,combinations
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(5);old=json.load(open('campaign-code/theory398/integral-history/sl2-full-projective-extension-v1.json'));dec=json.load(open('campaign-code/theory398/integral-history/sl2-projective-decomposition-v1.json'));G=[tuple(g)for g in dec['group']];ix={g:i for i,g in enumerate(G)};gens=[(1,2,0,1),(1,0,2,1)];acts={tuple(r['g']):matrix(F,r['kernel_action'])for r in old['all120_actions']}
def key(g):return tuple(map(int,g.list()))
def L(g):return matrix(F,120,120,{(ix[key(matrix(F,2,2,g)*matrix(F,2,2,h))],j):1 for j,h in enumerate(G)})
modules=[];maps=[]
for ri,r in enumerate(dec['rows']):
 E=matrix(F,r['basis']);pa=[E.solve_right(L(g)*E)for g in gens];dim=E.ncols();rows=[]
 for A,B in zip(pa,[acts[g]for g in gens]):
  for i in range(7):
   for j in range(dim):
    row=vector(F,7*dim)
    for k in range(dim):row[i*dim+k]+=A[k,j]
    for k in range(7):row[k*dim+j]-=B[i,k]
    rows.append(row)
 H=matrix(F,rows).right_kernel_matrix();images=[]
 for v in H.rows():
  f=matrix(F,7,dim,v);assert all(f*a==acts[g]*f for g,a in zip(gens,pa));images.append(f)
 modules.append((E,pa,images));maps+=[(ri,j,f)for j,f in enumerate(images)]
 print('P',ri,dim,'Homdimension',H.nrows(),'ranks',[f.rank()for f in images],flush=True)
# Search smallest sum of distinct frozen indecomposable source summands, allowing all Hom basis directions.
chosen=None
for count in range(1,4):
 for combo in combinations(maps,count):
  if len({ri for ri,j,f in combo})!=len(combo):continue
  T=block_matrix([[f for ri,j,f in combo]])
  if T.rank()==7 and(chosen is None or T.ncols()<chosen[0].ncols()):chosen=(T,combo)
 if chosen:break
assert chosen
q,combo=chosen;K=q.right_kernel_matrix().transpose();pa=[block_diagonal_matrix([modules[ri][1][k]for ri,j,f in combo])for k in range(2)];ka=[K.solve_right(a*K)for a in pa];assert all(K*x==a*K for a,x in zip(pa,ka));n=K.ncols();cyc=ka[0]-identity_matrix(F,n);ranks=[(cyc**k).rank()for k in range(6)];assert ranks[-1]==0
enc=lambda A:[[int(x)for x in row]for row in A.rows()]
out={'schema':'Theory399NextActualSyzygyProjectivePresentation-v1','source_module':'Actual7dimOmega(sl2_3) from the original216coordinatePF quotient','projective_presentation_dimension':q.ncols(),'next_kernel_dimension':n,'chosen_frozen_projective_summands':[[ri,j,modules[ri][0].ncols()]for ri,j,f in combo],'surjection':enc(q),'next_kernel_basis':enc(K),'projective_generator_actions':[enc(x)for x in pa],'kernel_generator_actions':[enc(x)for x in ka],'C5_nilpotent_power_ranks':ranks,'all_Hom_dimensions':[len(v[2])for v in modules],'proof':'Each source is a frozen direct summand of the literal regularF5Gmodule, hence projective. Exact generator intertwining and surjection give a genuine next projective presentation ofOmega7, and the displayed kernel is stable. This is not claimed minimal without a separate cover/radical check.','guards':['The next projective presentation is modular coefficient data; no positivePFstate/channel or characteristic0realization','Full untruncated resolution and sourceExt hypothesis remain separate','Unaugmented Fox coherence is a different receiver and is not discharged by these7/8dim matrices'],'automatic_promotions':0}
(D/'next-syzygy-projective-presentation-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('next projective',q.ncols(),'kernel',n,'C5',ranks,flush=True)
