from sage.all import *
from pathlib import Path
import sys,json
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent;src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns);A=ns['A'];bd=matrix(ZZ,81,324);PD=matrix(ZZ,324,324)
# Dual graph vertices are cube centers; translate its labels back to the native grid.
for j in range(324):
 for i,x in C.boundary(1,{j:1}).items():bd[i,j]=x
for j in range(324):
 v,axes=C.decode_cell(3,j);a=next(i for i in range(4)if i not in axes);w=list(v);w[a]=(w[a]-1)%3;k={(tuple(C.decode_cell(1,k)[0]),tuple(C.decode_cell(1,k)[1])):k for k in range(324)}[(tuple(w),(a,))];PD[k,j]=(-1)**(a+1)
assert PD.T*PD==1
Q=bd*PD
matches=[]
for row in A[:81].rows():
 opts=[(i,sg)for i in range(81)for sg in [-1,1]if row==sg*Q.row(i)];assert len(opts)==1;matches.append(opts[0])
J=matrix(ZZ,4,324)
for j in range(324):
 v,axes=C.decode_cell(1,j);a=axes[0];J[a,j]=int(v[a]==2)
Z=Q.right_kernel_matrix().T;compact=A[81:,:]*Z;dual=J*PD*Z;T=compact.solve_left(dual);assert T*compact==dual and abs(T.det())==1
# Use ACTUAL Work2 cell weights pushed through PD, not old graphindex weights.
W=diagonal_matrix(QQ,[1/(1+QQ(j%3)/5)**2 for j in range(324)]);AA=A.matrix_from_rows(list(A.T.pivots()));rhs=matrix(QQ,AA.nrows(),4)
rows=list(A.T.pivots())
for i,ri in enumerate(rows):
 if ri>=81:rhs[i,ri-81]=1
Wi=~W;lift=Wi*AA.T*(AA*Wi*AA.T).inverse()*rhs;G=lift.T*W*lift
assert A*lift==block_matrix([[matrix.zero(QQ,81,4)],[identity_matrix(QQ,4)]])
assert bd*PD*lift==0 and J*PD*lift==T
Wdual=PD*W*PD.T
assert (PD*lift).T*Wdual*(PD*lift)==G
old=matrix(QQ,json.load(open('campaign-code/theory412/integral-history/metric-jacobian-v1.json'))['compact_quotient_energy_metric'])
assert G==T.T*old*T
assert Wdual!=W
witness=next(j for j in range(324)if Wdual[j,j]!=W[j,j])
out={'schema':'Theory413ActualWork2DiscretePoincareMetric-v1','status':'PASS','automatic_promotions':0,'PD_signed_permutation':[[i,j,int(PD[i,j])]for i,j in PD.nonzero_positions()],'actual81_boundary_row_matching':matches,'compact_period_to_dual_seam_matrix':[list(map(int,r))for r in T.rows()],'actual_Work2_compact_variational_metric':[[str(x)for x in r]for r in G.rows()],'dual_weights_by_edge':[str(Wdual[i,i])for i in range(324)],'metric_identity':'G_Work2=Ttranspose G_oldgraph T for this actual weightfamily, checked exactly; thecellwiseweights stilldiffer.', 'single_cell_wrong_weight_hostile':{'dual_edge':witness,'transported_weight':str(Wdual[witness,witness]),'old_edge_weight':str(W[witness,witness])},'old_graph_metric':[[str(x)for x in r]for r in old.rows()],'checks':['PDtPD=I','actual81punctureperiods=orienteddualgraphboundary','oncloseddualchains seam=T actual4compactperiods withdetT=±1','actual85period minimumlift satisfies originalA','PD transportedactualWork2energy equalsdualgraphenergy'],'scope':'Exact discrete degree3cochain-to-dual1chain map on the original marked cubical3torus grid. Compactperiodsector means all81punctureperiods zero. Dualmetric uses transported original3cellweights, not a relabeled old graphmetric.','hostile':'On the saved singleedge, replacing the transportedweight changes energy. The minimizedcompactmetric happens to agree under T for this actualfamily; thisdoesnotjustify pointwiseweight identification.','remaining':'Puncture80/residue Hodge40, actual complex differential/current/deRham/cup identification and geometric metric; no continuous physical operator identification.'}
(D/'work2-poincare-metric-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS originalWork2PD compactmetric',G,'seam',T)
