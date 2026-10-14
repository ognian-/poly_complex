from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=GF(3);T=matrix(K,[[1,1,0],[0,1,1],[0,0,1]]);I3=identity_matrix(K,3);assert T**3==I3;N=T-I3;norm=I3+T+T*T;assert N**3==0 and N**2!=0 and norm==N*N and norm.rank()==1
F0=matrix(QQ,[[0,-3],[1,0]]);F1=matrix(QQ,[[0,-3],[1,-3]]);R=F1+1;assert R*R+R+1==0
rows=[]
for row in json.load(open('campaign-code/theory409/integral-history/as3-gluing-v1.json'))['rows']:
 A=matrix(ZZ,row['antiisometry_mod3']);B=identity_matrix(QQ,6);B[:2,:2]=identity_matrix(QQ,2)/3;B[2:4,:2]=A/3;I=matrix(QQ,row['q0_pull_model']);P=matrix(QQ,row['q0_push_model']);tests=[]
 for sign in [1,-1]:
  tau=block_diagonal_matrix([identity_matrix(QQ,2),R**sign,R**sign]);tt=B.inverse()*tau*B;assert tt**3==1 and 1+tt+tt*tt==I*P;den=lcm(v.denominator()for v in tt.list());assert den==3
  tests.append({'primitive_root_orientation':sign,'required_operator_denominator':int(den),'nonintegral_entries':[[i,j,str(tt[i,j])]for i in range(6)for j in range(6)if tt[i,j].denominator()!=1]})
 rows.append({'antiisometry_mod3':row['antiisometry_mod3'],'scalar_Frobenius_algebra_deck_candidates':tests})
out={'schema':'Theory411AS3ActualDeckHodgeProbe-v1','actual_curve':'v³−v=y⁴−y² overF3','actual_q0_deck':'tau0:(y,v)↦(y+1,v+y)','holomorphic_basis':['dy','y dy','v dy'],'actual_pullback_matrix':[list(map(int,r))for r in T.rows()],'actual_norm_matrix':[list(map(int,r))for r in norm.rows()],'new_actual_constraint':'On original Hodge differentials tau0 is a single unipotent Jordan block of size3; its norm has rank1 and sends vdy to dy, agreeing with the actual q0 pull-push. A crystalline lift must preserve the original integral lattice, commute with F,V, have order3 and norm=q0* q0_* while restricting to this Hodge action.','six_model_tests':rows,'new_obstruction':'Both scalar primitive cube-root actions in the rational Frobenius algebra on the rank4 complement have denominator3 on every inherited gluing lattice, despite satisfying rational order3 and norm identities. They cannot be the actual integral deck action. This does not reject the six models: a nonscalar action in the larger repeated-F1 centralizer may exist.','remaining':'Construct actual nonscalar integral tau0 in the marked crystalline basis and use its Hodge restriction to select q0 gluing; original characteristic-zero/family comparison remains.','automatic_promotions':0};(D/'as3-deck-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualHodgeJ3 normrank1; all12scalarcrystalline deckcandidates nonintegral')
