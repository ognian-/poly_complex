from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);B=M[:,:81];W=diagonal_matrix(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)]);L=B.T*W*B;K=L.tensor_product(identity_matrix(QQ,2));assert K.nrows()==162
def phi(X):return X.tensor_product(identity_matrix(QQ,27))
def recover(Y):return matrix(QQ,6,6,lambda i,j:sum(Y[27*i+k,27*j+k]for k in range(27))/27)
def E(Y):return phi(recover(Y))
h=matrix.zero(QQ,6);h[0,1]=h[1,0]=1;X=phi(h);comm=K*X-X*K;defect=comm-E(comm);assert E(X)==X and defect!=0
# A genuine compatible changed generator is Phi(h); any commutator then staysinrange.
g=matrix.zero(QQ,6);g[1,2]=g[2,1]=1;assert E(phi(g)*X-X*phi(g))==phi(g)*X-X*phi(g)
# Conditional variance and trace remainfaithful inroot minimalancilla; thesealgebraic identities do not cureclock.
assert recover(X*X)==h*h
out={'schema':'Theory403ActualWork2MinimalAncillaClockProbe-v1','receiver':'RootM162=M81⊗M2 withPhi(M6)=M6⊗I27 underretainedshuffle','actual_Work2_operator':'K=(Btranspose diag((1+jmod3/5)^2) B)⊗I2, original81punctureLretained','probe_source_h':'E01+E10inthedeclaredM6;notidentifiedwithoriginalPFobservable','adK_range_invariance_defect_nonzero':True,'defect_squared_HilbertSchmidt_norm':str(sum(x*x for x in defect.list())),'defect_nonzero_entries':[[int(i),int(j),str(defect[i,j])]for i,j in defect.nonzero_positions()],'conditional_variance_recovery_for_embedded_probe':True,'compatible_changed_generator':'Phi(E12+E21)preservestheimage;thischangesactualWork2Kandisnotusedtoclaimtheoldclock.','conclusion':'Minimalstate-preservingancillarepairsfinitealgebraandtracebuttheliteraloriginalWork2commutatorgeneratorstillleavestheembeddedalgebra.Thisretainsanexactdynamicsadapterobstructiononthenewsame162receiver.','remaining':'OriginalPF/sourceHgraphCstarobservable,sourcepolynomialreturnandcommonclosedcoreareseparate;noinfiniteAF/forceclockclaim.','automatic_promotions':0}
(D/'state-work2-generator-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASSnewM162state/actualWork2clockdefect',out['defect_squared_HilbertSchmidt_norm'])
