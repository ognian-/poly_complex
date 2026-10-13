from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'root'))
from gasket_perturbation_service_v1 import execute
from common_v1 import *
from sage.all import QQ,matrix,vector
rows=[]
for aa,bb in [('0','0'),('2/3','0'),('0','-3/5'),('2/3','-3/5')]:
 z=execute(dict(schema='Theory394GasketPerturbationInput-v1',alpha=aa,beta=bb,receiver='declared-rational-perturbation-of-six-cell-gasket'))
 B=matrix(QQ,z['actual_original_boundary']);P=matrix(QQ,z['oblique_chain_projector']);Hsplit=matrix(QQ,z['positive_split_metric'])
 Es=[]
 for i in range(6):
  for j in range(i,6):
   E=matrix(QQ,6);E[i,j]=1;E[j,i]=1;Es.append(E)
 columns=[(E*B-B*E).list()+(E*B.transpose()-B.transpose()*E).list()+(E*P-P.transpose()*E).list()for E in Es]
 L=matrix(QQ,columns).transpose();V=L.right_kernel().basis_matrix();Hs=[sum((v[i]*Es[i]for i in range(21)),matrix(QQ,6))for v in V]
 h0=vector(QQ,[1,1,1,0,0,0]);h1=vector(QQ,[0,0,0,1,-1,1]);v1=vector(QQ,[0,0,0,1,1,0]);v2=vector(QQ,[0,0,0,1,-1,-2]);u1=B*v1;u2=B*v2
 tested=[('harmonic1',h1),('first-edge-pair',v1),('first-vertex-pair',u1),('second-edge-pair',v2),('second-vertex-pair',u2)]
 isotropic=[dict(name=n,vector=list(map(str,v)),all_basis_quadratic_values=[str(v*H*v)for H in Hs])for n,v in tested if all(v*H*v==0 for H in Hs)]
 positive_possible=aa=='0'and bb=='0'
 assert bool(isotropic)==(not positive_possible)
 assert Hsplit*P==P.transpose()*Hsplit
 rows.append(dict(alpha=aa,beta=bb,linear_constraint_rank=int(L.rank()),symmetric_solution_dimension=int(V.nrows()),constraint_nullspace_basis=[list(map(str,v))for v in V],forced_isotropic_vectors=isotropic,positive_solution=positive_possible,positive_control='I6'if positive_possible else None,split_metric_original_B_commutator_rank=int((Hsplit*B-B*Hsplit).rank()),split_metric_original_Bt_commutator_rank=int((Hsplit*B.transpose()-B.transpose()*Hsplit).rank()),service_witness=z))
save('crossline-metric-probe-v1.json',dict(schema='Theory394CrosslineMetricProbe-v1',question_freeze=pin(OUT/'crossline-question-freeze-v1.json'),rows=rows,conclusion='All three changed nonzero controls force a nonzero vector to have H-norm zero for every symmetric solution of the original B/Bt and current HPL adjoint equations. Thus no positive metric satisfies all guards there. The supplied split metric is valid only after changing the original metric/adjoint constraints.',independent_original_receiver_experiments=4,full_parent_closed=False,native_composable=False,automatic_promotions=0,script=pin(OUT/'crossline_metric_probe_v1.py')))
print([(r['alpha'],r['beta'],r['symmetric_solution_dimension'],[v['name']for v in r['forced_isotropic_vectors']])for r in rows])
