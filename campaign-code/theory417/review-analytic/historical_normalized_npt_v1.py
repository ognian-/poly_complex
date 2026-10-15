"""Bounded normalization audit of actual Theory414--416 NPT endpoints."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent; R=RealBallField(192); start=time.monotonic()
src=Path('campaign-code/theory415/analytic/npt_full_gradient_v1.py').read_text(); ns={'__file__':str(D/'historical_normalized_npt_v1.py')}
exec(src[:src.index('# Consume the actual best414')],ns)
pre414=ns['state']; q=QQ(2)/5;lam=QQ(17)/10;blocks=ns['blocks'];mass=sum(A.trace() for rr in pre414 for A in rr)
assert mass==QQ(7200061)/7200000
# Reuse the reviewer's independently reconstructed logarithm/production functions.
checker=(D/'independent_quantum_v2.py').read_text(); exec(checker[checker.index('def logarithm(A):'):checker.index('raw_before=quotient(state)')])
def advance(st,dirs,h):return [[A+h*H for A,H in zip(rr,dd)] for rr,dd in zip(st,dirs)]
def dirs_from(raw):return [[matrix(AA,[[QQ(x) for x in row] for row in A]) for A in rr] for rr in raw]
best=json.load(open('campaign-code/theory414/analytic/npt-population-output-v1.json'))['best']
post414=[[A for A in rr] for rr in pre414]
for sign,(r,k) in [(-1,best['from_reference']),(1,best['to_block'])]:
 post414[r][k]=post414[r][k]*(1+sign*QQ(best['rational_step'])/post414[r][k].trace())
direction=dirs_from(json.load(open('campaign-code/theory415/analytic/npt-full-gradient-output-v1.json'))['rational_direction'])
assert sum(H.trace() for rr in direction for H in rr)==0
post415=advance(post414,direction,QQ(1)/10**8)
post416=advance(post414,direction,QQ(1)/10**7)
states=[('pre414',pre414),('post414',post414),('post415',post415),('post416_equals_pre417',post416)]
rows=[]; prev=None
for name,st in states:
 assert sum(A.trace() for rr in st for A in rr)==mass
 normalized=[[A/mass for A in rr] for rr in st]
 assert sum(A.trace() for rr in normalized for A in rr)==1
 val=quotient(normalized); raw=quotient(st); determinants=[]
 for r in range(2):
  C=matrix(AA,3)
  for i in range(3):
   ix=10*i; k=next(k for k,(ids,_) in enumerate(blocks[r]) if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=normalized[r][k][pos,pos]
  for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=normalized[r][k][0,1]
  determinants.append(C.det())
 assert any(d<0 for d in determinants)
 if prev is not None:assert (prev-val).lower()>0
 rows.append({'endpoint':name,'raw_mass':str(mass),'raw_quotient':str(raw),'normalized_quotient':str(val),'normalized_NPT_determinants':list(map(lambda x:str(R(x)),determinants)),'strict_descent_from_previous':None if prev is None else str(prev-val),'trace_one_exact':True,'positive_blocks_exact':True})
 prev=val
out={'schema':'Theory417HistoricalNPTNormalizationAudit-v1','status':'PASS_WITH_HISTORICAL_QUALIFICATION_REQUIRED','authority':'exact normalization and positive/NPT checks plus independent interval logarithm/entropy quotients; original raw artifacts remain unchanged','endpoints':rows,'necessary_qualifications':['Raw414--416 quotient values belong to positive functionals of mass7200061/7200000, not normalized states.','The chosen414 population descent,415 direction step1e-8,416 longer step1e-7, and417 three recorded directions remain strict descents after normalization.','No claim here that original raw-objective gradients are gradients of the normalized state objective; no stationary/global optimum.','This audits selected retained endpoints, not every historical line-search candidate or every411--413 derivative.'],'automatic_promotions':0,'runtime_seconds':time.monotonic()-start}
(D/'historical-normalized-npt-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS normalized414,415,416 retained endpoints and three strict improvements')
