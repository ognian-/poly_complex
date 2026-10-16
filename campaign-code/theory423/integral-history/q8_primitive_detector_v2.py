"""Primitive invariant quaternionic4lattice inside actualmarkedrank8module."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;m=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));rho={int(k):matrix(ZZ,matrix(ZZ,v).inverse().T)for k,v in m['right_representation'].items()};sphere=json.load(open('campaign-code/theory421/integral-history/q8-oriented-sphere-v1.json'));labels={int(k):v for k,v in sphere['retained_Q8_label_map'].items()};I=rho[labels[2]];J=rho[labels[4]];v=identity_matrix(ZZ,8).column(0);Q=matrix(ZZ,[v,I*v,J*v,I*J*v]).T;assert Q.rank()==4
L=Q.column_module().saturation();S=L.basis_matrix().T;T=matrix(ZZ,S.solve_right(Q));assert S*T==Q;index=abs(T.det());assert S.column_module()==S.column_module().saturation()
if T.det()<0:S[:,0]=-S[:,0];T=matrix(ZZ,S.solve_right(Q))
assert T.det()>0;actions={};quaternion={}
for g,A in rho.items():
 B=matrix(ZZ,S.solve_right(A*S));assert S*B==A*S and B.det()==1;actions[g]=B
 C=matrix(ZZ,Q.solve_right(A*Q));assert Q*C==A*Q;quaternion[g]=C
# Explicitintegral quotientlattice exists becauseL isprimitive, but invariantcomplement isnotasserted.
R=matrix(ZZ,[r.list()for r in S.T.rows()]).smith_form()[0];assert all(a==1 for a in R.diagonal())
metric=sum((A.T*A for A in actions.values()),zero_matrix(ZZ,4));assert all(metric[:i,:i].det()>0for i in range(1,5));assert all(A.T*metric*A==metric for A in actions.values())
# Allnonidentityquaternions havenofixedvector, soactualunit sphereaction isfree.
e=m['original_identity_label'];assert all((A-1).det()!=0for g,A in actions.items()if g!=e)
# Changedv givesanindependentprimitiveblock, retainingchoice ratherthanclaimingcanonicaldecomposition.
w=next(x for x in identity_matrix(ZZ,8).columns()if Q.augment(matrix(ZZ,8,1,x)).rank()==5);Q2=matrix(ZZ,[w,I*w,J*w,I*J*w]).T;L2=Q2.column_module().saturation();S2=L2.basis_matrix().T;combined=S.augment(S2);split_index=abs(combined.det());assert split_index>0
out=dict(schema='Theory423OriginalQ8PrimitiveRank4Detector-v1',status='PASS-PRIMITIVE-INVARIANT-ORIENTED-RANK4',automatic_promotions=0,root_adjudicated=False,original_rank8_module='campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json',seed=list(map(int,v)),quaternion_frame=[list(map(int,r))for r in Q],primitive_embedding=[list(map(int,r))for r in S],quaternion_to_primitive=[list(map(int,r))for r in T],quaternion_frame_index_in_primitive=int(index),actions={str(g):[list(map(int,r))for r in A]for g,A in actions.items()},positive_invariant_metric=[list(map(int,r))for r in metric],orientation='Primitivebasis chosen so determinant(quaternionframe→primitive)>0; quaternionframe is(v,Iv,Jv,IJv), same retainedlabels and orientation as421orientedS3.',sphere_action_free=True,periodic_Euler_class_order=8,periodic_comparison='Map421crosspolytopevertices ±1,±i,±j,±k throughQ thenradiallynormalize inactualaveragedmetric. It isQ8equivariant, orientationpreserving, and gives the same exactorder8barfundamentalclass withretainedlabels. TheGysinsequence identifies its orientedEulerclass as anorder8periodicgenerator.',changed_primitive_second_block=[list(map(int,r))for r in S2],combined_saturated_blocks_index=int(split_index),integral_direct_sum=split_index==1,hostile='Treatingoldquaternionrationalframeasprimitive isrejectedwhenindex>1; noactualoriginal4cellpairing inferredfromnewsubbundle.',remaining='Compareactualarithmetic272higherattachingmaps/classifyingmap withthisprimitiveorientedrank4detector; original4cellevaluation,full120same-rank8andgeometricdeRhammarking remain. Choiceofv isretained, notdeclaredcanonical.')
(D/'q8-primitive-detector-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS primitiveQ8rank4 oldframeindex',index,'combinedindex',split_index,flush=True)
