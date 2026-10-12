from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
read=lambda p:json.loads(Path(p).read_text());rows=[]
for row in read('campaign-code/theory393/root/experiments/section-objective-correction-v1.json')['rows']:
 name=row['name'];j=read(f'campaign-code/theory391/root/experiments/positive-{name}-input-v1.json');p=matrix(QQ,j['projection']);G=matrix(QQ,j['metric']);T=matrix(QQ,j['feasible_section']);B=matrix(QQ,j['boundary']);b=matrix(QQ,j['small_boundary']);n,m=T.dimensions();R=p*G.inverse()*p.transpose();vars=[(i,k)for i in range(n)for k in range(m)if j['degrees'][i]==j['small_degrees'][k]and(j['degrees'][i]!=0 or p[k,i]==1)];Es=[];C=[]
 for i,k in vars:
  E=zero_matrix(QQ,n,m);E[i,k]=1;Es.append(E);C.append((p*E).list()+(B*E-E*b).list())
 H=matrix(QQ,C).transpose().right_kernel().basis_matrix();assert H.nrows()==row['tangent_dimension'];checks=[];sections=[]
 for obj in row['objectives']:
  S=matrix(QQ,obj['section']);sections.append(S);weight=R if obj['objective']=='quotient-weighted' else identity_matrix(QQ,m)
  # Inspect supplied objective labels before choosing their mathematical weight.
  assert obj['objective']in['quotient-weighted','unweighted']
  assert p*S==1 and B*S==S*b and all(S[i,k]>=0 for i in range(n)for k in range(m)if j['degrees'][i]==j['small_degrees'][k]==0)
  gradient=vector(QQ,[(weight*S.transpose()*G*E).trace()for E in Es]);assert H*gradient==0
  assert(weight*S.transpose()*G*S).trace()==QQ(obj['energy'])
  checks.append({'objective':obj['objective'],'complete_stationarity':True,'positive':True,'energy':obj['energy']})
 assert(sections[0]-sections[1]).rank()==row['weighted_unweighted_difference_rank']
 old=next(z for z in read('campaign-code/theory393/root/experiments/competing-sections-v1.json')['rows']if z['name']==name);S=matrix(QQ,old['original_metric_minimizer']);ugrad=H*vector(QQ,[(S.transpose()*G*E).trace()for E in Es]);wgrad=H*vector(QQ,[(R*S.transpose()*G*E).trace()for E in Es]);assert wgrad==0
 rows.append({'name':name,'tangent_dimension':H.nrows(),'checks':checks,'weighted_unweighted_difference_rank':(sections[0]-sections[1]).rank(),'original_unweighted_nonzero_gradient':list(map(str,[x for x in ugrad if x])),'original_weighted_gradient_zero':True})
out={'schema':'Theory393IndependentObjectiveCorrectionReview-v1','automatic_promotions':0,'test':56,'rows':rows,'correction_accepted':True,'required_fixed_weights':'E(H,R)(X)=tr(R X^t H X), R=pG^-1p^t for original solver; both H,R fixed within one minimum claim'};D.joinpath('independent-objectives-receipt-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(out,flush=True)
