"""Actual M27+M27 source-chain-rule defect certificate; bounded standalone checker."""
from sage.all import *
from pathlib import Path
import json,sys,re
D=Path(__file__).parent

def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d

def load_state():
 src=Path('campaign-code/theory419/analytic/normalized_npt_gradient_v1.py').read_text();ns={'__file__':str(D/'conditional_entropy_certificate_v1.py')};exec(src[:src.index('code=src[src.index')],ns)
 for step in json.load(open('campaign-code/theory419/analytic/normalized-npt-gradient-output-v1.json'))['steps']:ns['state']=ns['advance'](ns['state'],ns['directions'](step['rational_direction']),QQ(step['step']))
 st=json.load(open('campaign-code/theory419/analytic/conditional-npt-gradient-output-v1.json'))['step'];ns['state']=ns['advance'](ns['state'],ns['directions'](st['rational_direction']),QQ(st['step']))
 return ns

def certificate(req):
 if not isinstance(req,dict)or set(req)!={'schema','receiver','mix','source_factor'}or req['schema']!='Theory420ConditionalEntropyRequest-v1'or req['receiver']!='actual54-current419-conditional-NPT':raise ValueError('exact request schema and receiver required')
 if req['source_factor']!='1/2':raise ValueError('source15902 convention requires1/2')
 if not isinstance(req['mix'],str)or not re.fullmatch(r'(0|[1-9][0-9]*)(/[1-9][0-9]*)?',req['mix']):raise ValueError('canonical nonnegative rational mix required')
 eps=QQ(req['mix'])
 if str(eps)!=req['mix']or not 0<eps<=QQ(1)/10**6:raise ValueError('changed mixing input0<mix<=1e-6')
 ns=load_state();state,q,lam,R,spectral,blocks=[ns[k]for k in ['state','q','lam','R','spectral','blocks']]
 def diag(st):return [[matrix.diagonal(AA,A.diagonal())for A in rr]for rr in st]
 def reset(st):return [[pr*(A+B)for A,B in zip(*st)]for pr in [q,1-q]]
 sig=diag(reset(state));state=[[(1-eps)*A+eps*S for A,S in zip(rr,ss)]for rr,ss in zip(state,sig)]
 assert sum(A.trace()for rr in state for A in rr)==1 and all(A.det()>0 and A.trace()>0 for rr in state for A in rr)
 def logs(st):return [[spectral(A,matrix.identity(AA,A.nrows()))[0]for A in rr]for rr in st]
 def rel(st,tt):
  l=logs(st);m=logs(tt);return sum((A.change_ring(R)*(L-M)).trace()for ar,lr,mr in zip(st,l,m)for A,L,M in zip(ar,lr,mr))
 d=diag(state);r=reset(state);e=diag(r)
 assert reset(d)==e and diag(r)==e and e==sig
 Dd,Dr,De=rel(state,d),rel(state,r),rel(state,e)
 revd,revr=rel(d,state),rel(r,state)
 contraction_slack=Dd-rel(r,e)
 production=lam*(Dd+revd)+Dr+revr
 defect=production-De
 decomposition=(lam-1)*Dd+lam*revd+revr+contraction_slack
 assert all(x.lower()>0 for x in [Dd,Dr,De,revd,revr,contraction_slack,defect])
 assert (defect-decomposition).contains_zero()
 minors=[]
 for rr in range(2):
  M=matrix(AA,3)
  for i in range(3):
   ix=10*i;k=next(k for k,(ids,_)in enumerate(blocks[rr])if ix in ids);pos=blocks[rr][k][0].index(ix);M[i,i]=state[rr][k][pos,pos]
  for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]):M[i,j]=M[j,i]=state[rr][k][0,1]
  minors.append(M.det())
 if not any(z<0 for z in minors):raise ValueError('changed state not certified NPT')
 return dict(schema='Theory420ConditionalEntropyCertificate-v1',status='PASS',request=req,fixed_algebra='p_r diag(A0+A1)',entropy=str(De),production=str(production),quotient_P_over_D=str(production/De),source_quotient_P_over_2D=str(production/(2*De)),universal_conditional_MLSI_lower_bound='1/2',lower_bound_scope='all faithful states in M27 directsum M27 for lambda17/10, reset rate1; not an optimal or NPT-minimum assertion',nonnegative_terms=dict(pinching_entropy=str(Dd),reset_entropy=str(Dr),reverse_pinching=str(revd),reverse_reset=str(revr),data_processing_slack=str(contraction_slack)),exact_defect_identity='P-D_E=(lambda-1)D(rho||D rho)+lambda D(D rho||rho)+D(R rho||rho)+D(rho||D rho)-D(R rho||E rho)',defect=str(defect),identity_residual=str(defect-decomposition),NPT_minors=[str(R(z))for z in minors],automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one JSON request file required')
  p=Path(sys.argv[1]);
  if p.stat().st_size>4096:raise ValueError('oversize request')
  print(json.dumps(certificate(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
 except(ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
