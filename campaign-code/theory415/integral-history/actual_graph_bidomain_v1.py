from sage.all import *
from pathlib import Path
import sys,json
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent;p=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'));PD=matrix(QQ,324)
for i,j,x in p['PD_signed_permutation']:PD[i,j]=x
bd=matrix(QQ,81,324)
for j in range(324):
 for i,x in C.boundary(1,{j:1}).items():bd[i,j]=x
conduct=PD*diagonal_matrix(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)])*PD.T
Li=bd*conduct*bd.T;Le=bd*bd.T;ones=matrix(QQ,81,81,[1]*6561)/81;T=Li+Le;pinv=(T+ones).inverse()-ones
B=Li*pinv*Le;assert B==B.T and B*vector(QQ,[1]*81)==0 and B==Li-Li*pinv*Li
assert Li.rank()==Le.rank()==B.rank()==80
positive=[(i,j,B[i,j])for i in range(81)for j in range(i+1,81)if B[i,j]>0]
comm=Li*Le-Le*Li
out={'schema':'Theory415ActualWork2GraphBidomainSourceExecution-v1','status':'PASS','automatic_promotions':0,'source':'2609.18351v1, main.tex lines285-347, actual graph bidomain Schur complement.','actual_receiver':'Original81 vertices/324 dual edges, Li from transported original Work2 conductances w_j²; Le from uniform conductance on the same graph.','bidomain_matrix':[[str(x)for x in r]for r in B.rows()],'rank':80,'symmetric':True,'constant_kernel':True,'source_formula':'B=Li*(Li+Le)|_1perp^-1*Le = Li-Li*(Li+Le)^dagger*Li','noncommuting_Li_Le':bool(comm),'positive_offdiagonal_count':len(positive),'positive_offdiagonal_witness':None if not positive else [positive[0][0],positive[0][1],str(positive[0][2])],'energy_proof':'x^T B x=min_y [(x-y)^T Li(x-y)+y^T Le y]. Both connected Laplacians are positive on mean-zero, so B is positive there and kerB=constants.','Markov_guard':'A positive offdiagonal B_ij makes (-B)_ij negative and exp(-tB)_ij<0 for sufficiently small positive t, so the bidomain contraction is not a Markov semigroup on the original coordinate-positive cone.'if positive else'No positive offdiagonal was found on this exact receiver; positivity is not inferred abstractly for changed weights.','remaining':'Identify a permissible positive state/receiver for this nonlocal energy, or constrain the inverse conductances to retain the original Markov cone and Work2 optimality. This scalar graph construction supplies no cable operator-domain or original PF/noncommutative identification.'}
(D/'actual-graph-bidomain-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual81vertex bidomain; commutator',bool(comm),'positive offdiagonals',len(positive),flush=True)
