from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory419/analytic/normalized_npt_gradient_v1.py').read_text();ns={'__file__':str(D/'conditional_npt_gradient_v1.py')};exec(src[:src.index('code=src[src.index')],ns)
state,advance,directions,evaluate,q,lam,R,AA,matrix,spectral,blocks=[ns[k]for k in ['state','advance','directions','evaluate','q','lam','R','AA','matrix','spectral','blocks']]
for step in json.load(open(D/'normalized-npt-gradient-output-v1.json'))['steps']:state=advance(state,directions(step['rational_direction']),QQ(step['step']))
def cond_eval(st):
 e,p=evaluate(st);S=[A+B for A,B in zip(st[0],st[1])];sig=[[pr*matrix.diagonal(AA,A.diagonal())for A in S]for pr in [q,1-q]];floor,_=evaluate(sig);return e-floor,p,floor
E,P,floor=cond_eval(state);S=[A+B for A,B in zip(state[0],state[1])];grad=[];logs=[]
for r in range(2):logs.append([spectral(A,matrix.identity(AA,A.nrows()))[0]+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows())for A in state[r]])
for r in range(2):
 pr=q if r==0 else 1-q;row=[]
 for k,A in enumerate(state[r]):
  G=lam*(A-matrix.diagonal(AA,A.diagonal()))+A-pr*S[k];lr=logs[r][k]
  gp=lam*(lr-matrix.diagonal(R,lr.diagonal()))+(1-pr)*(lr-logs[1-r][k])+spectral(A,G)[1]
  ge=lr-matrix.diagonal(R,[R(27*z).log()for z in S[k].diagonal()])
  row.append((E*gp-P*ge)/(E*E))
 grad.append(row)
mu=sum(A.trace()for rr in grad for A in rr)/54
raw=[[A-mu*matrix.identity(R,A.nrows())for A in rr]for rr in grad]
dirs=[[matrix(AA,[[QQ((-z.center()*10**9+QQ(1)/2).floor())/10**9 for z in row]for row in A.rows()])for A in rr]for rr in raw];tr=sum(A.trace()for rr in dirs for A in rr)/54;dirs=[[A-tr*matrix.identity(AA,A.nrows())for A in rr]for rr in dirs]
derivative=sum((G*H.change_ring(R)).trace()for gr,hr in zip(grad,dirs)for G,H in zip(gr,hr));assert derivative.upper()<0
rejected=[];accepted=None
for j in range(8,17):
 h=QQ(1)/10**j;changed=advance(state,dirs,h)
 if not all(A.det()>0 and A.trace()>0 for rr in changed for A in rr):rejected.append(dict(step=str(h),reason='positivity'));continue
 e,p,f=cond_eval(changed);gain=P/E-p/e;dets=[]
 for r in range(2):
  C=matrix(AA,3)
  for i in range(3):
   ix=10*i;k=next(k for k,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=changed[r][k][pos,pos]
  for k,(i,jj)in enumerate([(0,1),(0,2),(1,2)]):C[i,jj]=C[jj,i]=changed[r][k][0,1]
  dets.append(C.det())
 if not any(v<0 for v in dets):rejected.append(dict(step=str(h),reason='NPT witness lost'));continue
 assert gain.lower()>0 and sum(A.trace()for rr in changed for A in rr)==1
 hh=QQ(1)/10**13;ep,pp,_=cond_eval(advance(state,dirs,hh));em,pm,_=cond_eval(advance(state,dirs,-hh));fd=(pp/ep-pm/em)/(2*hh);assert abs(fd.center()-derivative.center())<QQ(1)/100
 accepted=dict(step=str(h),old_conditional_quotient=str(P/E),new_conditional_quotient=str(p/e),gain=str(gain),full1457_derivative=str(derivative),symmetric_difference=str(fd),NPT_determinants=list(map(lambda z:str(R(z)),dets)),new_stationary_fixed_reference_floor=str(f),rational_direction=[[[list(map(lambda z:str(QQ(z)),row))for row in A.rows()]for A in rr]for rr in dirs]);break
assert accepted
out=dict(schema='Theory419ConditionalNPTGradient-v1',status='PASS',receiver='Actual final419 fixed-reference descent point, now with actual E_* diagonal marginal retained in conditional entropy',step=accepted,rejected_larger_steps=rejected,entropy_derivative='grad D_E,r=log(A_r)-log(p_r diag S); derivative of D(E_*rho||fixed) is retained, not treated as constant under state variation',production_derivative='Same P as fixed reference because trace G log(E_*rho)=0 for every state; resetcross derivatives retained',authority='Exact algebraic positive/NPT/trace checks and outward logarithm derivative certificates; written full1457 block argument',remaining=['Conditional quotient stationarity and globalNPT/PPT-boundary optimization','allspatial and originalgeometric metric','offdiagonalM54 and physicalclock','original fixedreference objective stays distinct'],automatic_promotions=0,native_composable=False)
(D/'conditional-npt-gradient-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual conditional gradient descent',accepted['new_conditional_quotient'],flush=True)
