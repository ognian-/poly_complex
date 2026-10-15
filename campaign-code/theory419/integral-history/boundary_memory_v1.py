from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;src=Path('campaign-code/theory417/analytic/projective_forward_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('checks=[]')],ns);G=ns['G'];K=G.base_ring()
def kernel(a,b):return G**(b-a)if b>=a else(G**(a-b)).T
rows=[]
for n in [1,2,3,5]:
 inds=list(range(-n,n+1));M=block_matrix(K,[[kernel(i,j)for j in inds]for i in inds]);assert M==M.T
 # Hermitian kernel positivity followsactualrho orbitGram; exactLDL checksnonnegativepivotsafter symmetricpermutation.
 ev=M.charpoly().roots(AA,multiplicities=True);assert all(x>=0 for x,m in ev);rank=M.rank();assert rank==7+6*n
 rows.append(dict(window=[-n,n],raw_dimension=M.nrows(),quotient_dimension=rank,nullity=M.nrows()-rank,exact_positive_semidefinite=True))
# Changedmixedpositive/negative cyclicword nevercompressbetweenletters; comparefalseMarkovreplacement.
words=[[1,-1],[1,1,-1],[-1,-1,1,1],[1,-1,1,-1,1]];wr=[]
for word in words:
 n=sum(word);exact=kernel(0,n);naive=identity_matrix(K,7)
 for s in word:naive=naive*(G if s==1 else G.T)
 wr.append(dict(word=word,net_exponent=n,false_compress_each_step_defect_rank=(exact-naive).rank()))
assert wr[0]['false_compress_each_step_defect_rank']==3
out=dict(schema='Theory419ActualBoundaryCyclicMemory-v1',status='PASS-EXACT',automatic_promotions=0,receiver='Closureofspan{rho(g)^n v:n∈Z,v∈actual7cylindercorner}insideactualQ2boundaryHilbertspace.',construction='Finiteformalorbitwords e_(n,i) withGram <e_(n,i),e_(m,j)>=(G^(m-n))ij form>=n, adjointotherwise; quotientnullvectorsandcomplete. Shift n->n+1 isunitary. Map e_(n,i)->rho(g)^n ei preservesGram andisontoactualcyclicsubspace.',rows=rows,cyclic_words=wr,uniform_dimension_formula='span_{-N<=n<=N} hasdimension7+6N; computedN1,2,3,5 only, generalformula iscandidate untilminimaldefectorthogonalityproof.',no_finite_closure=True,not_full_group='Shear/mixedactualsourcewordsrequirecrossGramkernel <rho(g)^n ei,rho(h)rho(g)^m ej>; forwardG alone doesnotdefineh. Originalrank3buildingcoefficientmap remainsabsent.',remaining='Actualshear crossGram and invariantfullgroupcompletion; markoriginalrank3buildingcoefficients andstate/clock separately.')
(D/'boundary-memory-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualcyclicmemory',rows,flush=True)
