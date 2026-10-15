"""Fresh full-gradient steps at the completed416 actual NPT state."""
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory415/analytic/npt_full_gradient_v1.py').read_text();ns={'__file__':str(D/'npt_successor_gradient_v1.py')};exec(src[:src.index('E,P=evaluate(state)')],ns)
QQ,AA,R,matrix,state,evaluate,blocks=[ns[k]for k in ['QQ','AA','R','matrix','state','evaluate','blocks']]
old=json.load(open('campaign-code/theory415/analytic/npt-full-gradient-output-v1.json'))
old_dirs=[[matrix(AA,[[QQ(x)for x in row]for row in A])for A in rr]for rr in old['rational_direction']]
state=[[A+QQ(1)/10**7*H for A,H in zip(rr,hh)]for rr,hh in zip(state,old_dirs)]
ns['state']=state
code=src[src.index('E,P=evaluate(state)'):src.index('step=QQ(1)/10**8')]
steps=[]
for it in range(3):
 ns['state']=state;exec(code,ns);E,P,dirs=[ns[k]for k in ['E','P','dirs']]
 accepted=None
 for h in [QQ(1)/10**6,QQ(1)/10**7,QQ(1)/10**8,QQ(1)/10**9]:
  changed=[[A+h*H for A,H in zip(rr,hh)]for rr,hh in zip(state,dirs)]
  if not all(A.det()>0 and A.trace()>0 for row in changed for A in row):continue
  e,p=evaluate(changed);gain=P/E-p/e
  if not gain.lower()>0:continue
  Cs=[]
  for r in range(2):
   C=matrix(AA,3)
   for i in range(3):
    ix=10*i;k=next(k for k,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=changed[r][k][pos,pos]
   for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=changed[r][k][0,1]
   Cs.append(C.det())
  if not any(v<0 for v in Cs):continue
  accepted={'iteration':it+1,'step':str(h),'full_projected_derivative':str(ns['derivative']),'gain':str(gain),'quotient':str(p/e),'NPT_determinants':list(map(lambda x:str(R(x)),Cs)),'rational_direction':[[[[str(QQ(v))for v in row]for row in A.rows()]for A in rr]for rr in dirs]};state=changed;break
 assert accepted is not None;steps.append(accepted);print('PASS step',it+1,accepted['quotient'],flush=True)
oldq=R(json.load(open('campaign-code/theory416/analytic/npt-line-search-output-v1.json'))['best']['quotient_ball']);assert R(steps[-1]['quotient']).upper()<oldq.lower()
out={'schema':'Theory417NPTSuccessorFullGradient-v1','status':'PASS','receiver':'Same actual M27 directsum M27, q2/5,lambda17/10, constant original L81 field.','input416_step':'1/10000000 along415 tangent','steps':steps,'strictly_below416':True,'all1457_first_variation_coordinates_accounted':True,'new_state_not_stationary_before_each_step':True,'nonclaims':['global minimum','stationary limit','all spatial variations','M54 offdiagonal reset blocks','physical metric'],'automatic_promotions':0,'native_composable':False}
(D/'npt-successor-gradient-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
