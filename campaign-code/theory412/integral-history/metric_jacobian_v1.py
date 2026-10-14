from sage.all import *
from pathlib import Path
import sys,json
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent;bd=matrix(ZZ,81,324)
for j in range(324):
 for i,v in C.boundary(1,{j:1}).items():bd[i,j]=v
Z=bd.right_kernel_matrix().T;assert Z.ncols()==244
W=diagonal_matrix(QQ,[1/(1+QQ(j%3)/5)**2 for j in range(324)]);G=Z.T*W*Z
J=matrix(ZZ,4,324)
for j in range(324):
 v,axes=C.decode_cell(1,j);a=axes[0];J[a,j]=int(v[a]==2)
M=J*Z;assert list(M.smith_form()[0].diagonal())==[1]*4
# Solve energy-constrained lift on original closed1chains; explicit Schurmetric.
GiMt=G.solve_right(M.T);Q=(M*GiMt).inverse();lift=Z*GiMt*Q;assert bd*lift==0 and J*lift==1 and lift.T*W*lift==Q
B2=matrix(ZZ,324,486)
for j in range(486):
 for i,v in C.boundary(2,{j:1}).items():B2[i,j]=v
assert bd*B2==0 and J*B2==0 and B2.rank()==240
# Check stationarity onallactualattachingboundaries; shortestlift isorthogonalto theirspan.
assert B2.T*W*lift==0
idx=next(j for j in range(486)if B2.column(j));b=B2.column(idx);assert b*W*b>0
out={'schema':'Theory412ActualMetricGraphJacobianQuotient-v1','status':'PASS','automatic_promotions':0,'actual1skeleton_cycle_rank':244,'actual2cell_attachment_rank':240,'compact_H1_rank':4,'edge_lengths':'ell_j=(1+(jmod3)/5)^−2; actual324cablelengths','compact_quotient_energy_metric':[[str(x)for x in r]for r in Q.rows()],'actual_minimum_energy_cycle_lift':[[str(x)for x in r]for r in lift.rows()],'checks':['boundary lift=0','fourintegerseamperiods lift=I4','all486attachingboundaries W-orthogonaltolift','lifttransposeWlift=Q','Smithcompactperiods=1,1,1,1'],'source_of_geometric_object':'The metricgraph/tropicalJacobian hasrealcyclelattice rank244. Fillingtheactual486twofaces producescompacttorusH1 rank4. The displayedSchurquotientmetric isconstructedby minimizingtheactualedgeenergy ineach4periodclass.','hostile_metric_descent':{'actual_face':idx,'boundary_positive_energy':str(b*W*b),'reason':'A metricform descendingunchangedtohomology wouldvanishonboundaries; thisactualpositiveenergydoesnot. TheSchurmetricisavariationalquotient, notliteralidentityofchainmetricwithcup.'},'remaining':'ComparisonwithoriginalWork2degree3markedenergy/cupandgeometricJacobianperiods; rank4positiveenergydoesnotidentifyindefinitecup, Hodge40,residue80orcomplexpolarization.'}
(D/'metric-jacobian-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual244cycle metricgraph→rank4 variationalquotient',Q)
