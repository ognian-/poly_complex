from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
s=(D/'original_q8_map_v1.py').read_text();ns={'__file__':str(D/'original_q8_map_v1.py')};exec(s[:s.index('\nif len(sys.argv)==2:')],ns);P,data,ext,rho=[ns[k]for k in ['P','data','ext','rho']]
p=json.load(open(R/'campaign-code/theory402/integral-history/marked-residue-extension-v1.json'));F=matrix(ZZ,p['full_H3_homology_action']);C=matrix(ZZ,p['compact_H3_action']);M=identity_matrix(ZZ,4);M[0,2]=M[1,3]=3;axes=list(combinations(range(4),3));J=matrix.zero(ZZ,4)
for i in range(4):J[axes.index(tuple(j for j in range(4)if j!=i)),i]=(-1)**i
assert ext(M,3)*J==J*C
S=[vector(QQ,x)for x in product([QQ(1)/6,QQ(1)/2,QQ(5)/6],repeat=4)];center=vector(QQ,[QQ(1)/6]*4)
def tor(x):return tuple(v-floor(v)for v in x)
assert all(tor(center+M*(x-center))==tor(x)for x in S)
rows=[]
for c in [-3,0,2,7]:
 E,W,H=data(c);T=E*M*P+identity_matrix(ZZ,8)-E*P;assert T*E==E*M and T.det()==1;B=(ext(E,3)*J).augment(matrix.zero(ZZ,56,80));assert B*F==ext(T,3)*B
 puncture_actions=[]
 for r,A in enumerate(rho):
  Q=P*A*E;count=sum(tor(Q*x)in set(map(tor,S))for x in S);affcount=sum(tor(center+Q*(x-center))in set(map(tor,S))for x in S);assert affcount==81
  assert A*E==E*Q
  puncture_actions.append(dict(action=r,preserved=count,all81_preserved=count==81,affine_centered_at_original_T_preserved=affcount,affine_target_center=list(map(str,E*center))))
 fixedmetric=T.T*H*T==H
 rows.append(dict(choice=c,actual_target_linear_map=[list(map(int,r))for r in T],actual_target_center=list(map(str,E*center)),full84_homology_square=True,compact_rank=int(B.rank()),residue_kernel_dimension=80,original_residue_extension_nonzeros=sum(v!=0 for v in F[4:,:4].list()),same_retained_metric_preserved=fixedmetric,compact_Q8_actions_preserve_original_punctures=puncture_actions))
 assert not fixedmetric
out=dict(schema='Theory427Original84Q8AffineSquare-v1',status='PASS',receiver='actual U=T4 minus{1/6,1/2,5/6}^4; original based shear f(x)=T+M(x-T)',target_map='f8(y)=E_c T+(E_c M P+I-E_c P)(y-E_c T)',marking='Original H_i=coordinatehyperplane orientedPDdx_i,80positivelinking spheres; convertH_i to increasingaxisbasis byJ.',rows=rows,full_original84_action_retained=True,puncture_information_not_recovered=True,new_affine_Q8_action='g.x=T+Q_g(x-T) on actualU, targetg.y=E_cT+rho_g(y-E_cT); givesactualfullQ8equivariantmap afterdeclaringcenters. Thisisatransportednewaction, not anidentificationoftheoriginalarithmeticgroupaction.',remaining='Map kills80independentpuncturesandpi3; cannot identify originalfullmarking or firstk. Fullsame-metric isometryfails; transportedmetric is a differentretainedchoice. Arithmetic4cells,V175tethers,C49correspondence pending.',automatic_promotions=0)
(D/'original84-q8-square-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS4full84squares, nonzeroresidueblocksretained, fixedmetricfails')
