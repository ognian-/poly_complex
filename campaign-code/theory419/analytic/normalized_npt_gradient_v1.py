"""Full constrained derivative after exact normalization of the final417 state."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent; started=time.monotonic()
src=Path('campaign-code/theory415/analytic/npt_full_gradient_v1.py').read_text();ns={'__file__':str(D/'normalized_npt_gradient_v1.py')};exec(src[:src.index('E,P=evaluate(state)')],ns)
QQ,AA,R,matrix,spectral,q,lam,evaluate,blocks,state=[ns[k]for k in ['QQ','AA','R','matrix','spectral','q','lam','evaluate','blocks','state']]
def directions(raw):return [[matrix(AA,[[QQ(x)for x in row]for row in A])for A in rr]for rr in raw]
def advance(st,ds,h):return [[A+h*H for A,H in zip(rr,hh)]for rr,hh in zip(st,ds)]
old=directions(json.load(open('campaign-code/theory415/analytic/npt-full-gradient-output-v1.json'))['rational_direction']);state=advance(state,old,QQ(1)/10**7)
for step in json.load(open('campaign-code/theory417/analytic/npt-successor-gradient-output-v1.json'))['steps']:state=advance(state,directions(step['rational_direction']),QQ(step['step']))
mass=sum(A.trace()for rr in state for A in rr);assert mass==QQ(7200061)/7200000
state=[[A/mass for A in rr]for rr in state];assert sum(A.trace()for rr in state for A in rr)==1
for step in json.load(open('campaign-code/theory418/analytic/normalized-npt-gradient-output-v1.json'))['steps']:state=advance(state,directions(step['rational_direction']),QQ(step['step']))
assert sum(A.trace()for rr in state for A in rr)==1
code=src[src.index('E,P=evaluate(state)'):src.index('step=QQ(1)/10**8')]
steps=[]
for it in range(3):
 ns['state']=state;exec(code,ns);E,P,dirs,grad,derivative=[ns[k]for k in ['E','P','dirs','grad','derivative']]
 accepted=None
 for h in [QQ(1)/10**j for j in range(5,15)]:
  changed=advance(state,dirs,h)
  if not all(A.det()>0 and A.trace()>0 for rr in changed for A in rr):continue
  e,p=evaluate(changed);gain=P/E-p/e
  if not gain.lower()>0:print('rejected gain',it,h,gain,flush=True);continue
  dets=[]
  for r in range(2):
   C=matrix(AA,3)
   for i in range(3):
    ix=10*i;k=next(k for k,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=changed[r][k][pos,pos]
   for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=changed[r][k][0,1]
   dets.append(C.det())
  if not any(v<0 for v in dets):print('rejected NPT',it,h,list(map(str,dets)),flush=True);continue
  assert sum(A.trace()for rr in changed for A in rr)==1
  # Independent symmetric difference tests the derivative of THIS normalized objective.
  hh=QQ(1)/10**10;ep,pp=evaluate(advance(state,dirs,hh));em,pm=evaluate(advance(state,dirs,-hh));fd=(pp/ep-pm/em)/(2*hh)
  assert abs(fd.center()-derivative.center())<QQ(1)/1000
  accepted={'iteration':it+1,'step':str(h),'old_quotient':str(P/E),'new_quotient':str(p/e),'gain':str(gain),'normalized_trace_exact':'1','full1457_derivative':str(derivative),'symmetric_difference_diagnostic':str(fd),'NPT_determinants':[str(R(x))for x in dets],'rational_direction':[[[[str(QQ(x))for x in row]for row in A.rows()]for A in rr]for rr in dirs],'gradient_blocks':[[[[str(x)for x in row]for row in A.rows()]for A in rr]for rr in grad]};state=changed;break
 assert accepted is not None;steps.append(accepted);print('PASS normalized step',it+1,accepted['new_quotient'],flush=True)
out={'schema':'Theory419NormalizedFullNPTGradient-v1','status':'PASS','inherited_raw_mass':str(mass),'inherited_normalization_checked_before_derivative':True,'actual_receiver':'M27 directsum M27, q2/5 lambda17/10; actual final418 exactly normalized state; constant originalL81 field','real_tangent_dimension':1457,'steps':steps,'full_gradient_reason':'Every state, logarithm, generator and Frechet derivative is real block diagonal in the same three2x2+21singleton decomposition percorner. All remaining offblock and imaginary coordinates pair to zero. Trace projection removes exactly one scalar direction.','final_state':[[[[str(x)for x in row]for row in A.rows()]for A in rr]for rr in state],'source_mechanism':'2609.15902v1 BKM/Frechet logarithm; elementary differential reconstructed on actual nonstationary normalized receiver','nonclaims':['stationarity','global optimum','all spatial variations','M54 reset-offdiagonal extension','physical clock'],'automatic_promotions':0,'native_composable':False,'runtime_seconds':time.monotonic()-started}
(D/'normalized-npt-gradient-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
