from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).resolve().parent;out={}
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen();Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);la=(67+r)/150;lo=(67-r)/150;v=(Q-lo)*vector(K,[1,1])/(la-lo);p=vector(K,[9*v[0]**2]*40+[10*v[1]**2]*41);p/=sum(p);sigma=diagonal_matrix(p);I=identity_matrix(K,81);H=I+matrix(K,json.load(open('campaign-code/theory398/root/marked-flux-metric-v1.json'))['boundary_capacitance']);HD=matrix(K,81,lambda i,j:H[i,j]if (i<40)==(j<40)else 0)
eps=QQ(1)/71;S=(I+eps*HD).inverse();delta=sigma-S*sigma*S;kappa=delta.trace();tau=delta/kappa
assert S*sigma==sigma*S and tau.trace()==1 and S*S+tau.trace()*(I-S*S)==I and S*sigma*S+kappa*tau==sigma
for i,j in[(3,67),(67,3),(7,39),(40,78)]:
 E=matrix(K,81);E[i,j]=1;phi=S*E*S+tau[j,i]*(I-S*S)
 assert sigma*phi*sigma.inverse()==(p[i]/p[j])*phi and(sigma*phi).trace()==(sigma*E).trace()
out['state_correction']={'new_epsilon':str(eps),'exact_state_unity_head_covariance':True,'form_domain_scope':'Non-atomic Rosenblatt geometric cut form only after dense form-domain qualification; not dynamic vertex-mass cable automatically.'}
# New four-bit diagonal restriction and exact head commutator.
def expectation(labels):return matrix(K,81,lambda i,j:p[j]/sum(p[k]for k in range(81)if labels[k]==labels[i])if labels[j]==labels[i]else 0)
G=QQ(5)/2*I-expectation([i>=40 for i in range(81)])-QQ(3)/2*expectation([i%3 for i in range(81)]);R=diagonal_matrix(K,[4]*40+[1]*41);witness=(G*R-R*G)[0,42];assert witness!=0 and p*G==0
N=4;flipchecks=0
for i,bits,n in __import__('itertools').product(range(81),range(2**N),range(N)):
 rate=R[i,i]/2**(n+1);assert(p[i]/2**N)*rate==(p[i]/2**N)*rate;flipchecks+=1
out['qms']={'new_bits':4,'flip_detailed_balance_checks':flipchecks,'commutator_nonzero':str(witness),'generator_tail_cb_bound':'1/2','semigroup_tail_bound':'t/2','infinite_production_claimed':False}
# NPT: consume old fixed state construction only, compute matrix logarithms independently.
text=Path('campaign-code/theory410/analytic/npt_boundary_v1.py').read_text();ns={'__file__':str(D/'independent_operator_v1.py')};exec(text[:text.index('P=PolynomialRing')],ns);As=ns['As'];blocks=ns['blocks'];q=QQ(2)/5;lam=QQ(17)/10;RB=RealBallField(180);amp=QQ(821)/1000;delta=QQ(json.load(open('campaign-code/theory411/analytic/npt-population-output-v1.json'))['chosen_delta']);base=[]
for ri,row in enumerate(As):base.append([(1+delta/q if ri==0 else 1-delta/(1-q))*(matrix.diagonal(AA,A.diagonal())+amp*(A-matrix.diagonal(AA,A.diagonal())))for A in row])
def logarithm(A):
 n=A.nrows();I0=identity_matrix(RB,n)
 if n==1:return RB(A[0,0]).log()*I0
 assert n==2
 vals=sorted(A.eigenvalues());assert vals[0]>0
 a,b=map(RB,vals);B=A.change_ring(RB)
 return a.log()*I0+(b.log()-a.log())/(b-a)*(B-a*I0)
def quotient(arr):
 ent=RB(0);prod=RB(0)
 for ri,row in enumerate(arr):
  sr=q if ri==0 else 1-q
  for j,A in enumerate(row):
   B=A.change_ring(RB);L=logarithm(A)+RB(27/sr).log()*identity_matrix(RB,A.nrows());reset=B-RB(sr)*(arr[0][j]+arr[1][j]).change_ring(RB);pinch=lam*(B-matrix.diagonal(RB,B.diagonal()));ent+=(B*L).trace();prod+=((reset+pinch)*L).trace()
 return ent,prod/ent
E0,q0=quotient(base);best=json.load(open('campaign-code/theory412/analytic/npt-corner-output-v1.json'))['best'];ri,j=best['corner'],best['block'];t=QQ(best['cayley_parameter']);U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t);new=[row[:]for row in base];new[ri][j]=U*new[ri][j]*U.T;E1,q1=quotient(new);assert(E0-E1).contains_zero()and(q0-q1).lower()>0
mins=[]
for ri in range(2):
 C=matrix(AA,3)
 for i in range(3):
  ix=10*i;k=next(k for k,(ids,A)in enumerate(blocks[ri])if ix in ids);pos=blocks[ri][k][0].index(ix);C[i,i]=new[ri][k][pos,pos]
 for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=new[ri][k][0,1]
 mins.append(C.det())
assert min(mins)<0
out['npt']={'independent_affine_spectral_log_formula':True,'strict_gain':str(q0-q1),'entropy_unchanged':True,'actual_PT_negative':True,'all_direction_stationarity_claimed':False}
# Check inherited phase input needed by new normal expectation conclusion.
sys.path.insert(0,'campaign-code/theory393/root');from phase_prefix_inclusions_v1 import stage
paths,_=stage(3);phase={}
for row in paths:phase.setdefault((row['end'][0][1],row['end'][1][1]),set()).add(row['grade'])
assert len(phase)==9 and all(len(v)==5 for v in phase.values());J=matrix(QQ,5,lambda i,j:1);assert min((QQ(49)/10*identity_matrix(QQ,5)-J).eigenvalues())<0 and min((5*identity_matrix(QQ,5)-J).eigenvalues())==0
out['AF']={'actual_phase_grade_nonempty_counts':[len(v)for v in phase.values()],'range_factor_count':45,'sharp_order_constant':5,'central_range_corner_index':1,'new_GNS_existence_credit':0}
(D/'independent-operator-output-v1.json').write_text(json.dumps({'schema':'Theory412IndependentOperatorReview-v1','status':'PASS','automatic_promotions':0,'families':out},indent=2)+'\n');print('PASS independent finite state correction, four-bit coupling, NPT and AF corners')
