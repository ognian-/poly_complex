"""Successive full-tangent BKM steps on the actual normalized425 NPT state."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;p=Path('campaign-code/theory425/analytic/npt_full_gradient_v1.py');prefix=p.read_text().split('S=[A+B')[0];ns={'__file__':str(D/'npt_successive_v1.py')};exec(compile(prefix,str(p),'exec'),ns)
state,cond,spectral,npt,q,lam,R=[ns[k]for k in ['state','cond','spectral','npt','q','lam','R']]
old=json.load(open('campaign-code/theory425/analytic/npt-full-gradient-output-v1.json'));direction=[[matrix(AA,[[QQ(z)for z in row]for row in A])for A in rr]for rr in old['rational_direction']];hh=QQ(old['step']['step']);state=[[A+hh*H for A,H in zip(rr,hr)]for rr,hr in zip(state,direction)]
E,P=cond(state);assert(P/E-R(old['step']['quotient'])).contains_zero()
def gradient(state):
 E,P=cond(state);S=[A+B for A,B in zip(state[0],state[1])];logs=[[spectral(A,matrix.identity(AA,A.nrows()))[0]+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows())for A in state[r]]for r in range(2)];gr=[]
 for r in range(2):
  pr=q if r==0 else 1-q;row=[]
  for k,A in enumerate(state[r]):
   G=lam*(A-matrix.diagonal(AA,A.diagonal()))+A-pr*S[k];lr=logs[r][k]
   gp=lam*(lr-matrix.diagonal(R,lr.diagonal()))+(1-pr)*(lr-logs[1-r][k])+spectral(A,G)[1]
   ge=lr-R(QQ(27)/pr).log()*matrix.identity(R,A.nrows())-matrix.diagonal(R,[R(pr*z).log()for z in S[k].diagonal()])
   row.append((E*gp-P*ge)/(E*E))
  gr.append(row)
 mu=sum(A.trace()for row in gr for A in row)/54;gr=[[A-mu*matrix.identity(R,A.nrows())for A in row]for row in gr]
 dr=[[matrix(AA,[[-QQ((x.center()*10**9).round())/10**9 for x in row]for row in A.rows()])for A in rr]for rr in gr];tr=sum(A.trace()for rr in dr for A in rr)/54;dr=[[A-tr*matrix.identity(AA,A.nrows())for A in rr]for rr in dr]
 der=sum((G*H.change_ring(R)).trace()for rr,hr in zip(gr,dr)for G,H in zip(rr,hr));assert der.upper()<0
 return E,P,dr,der
rows=[]
for step in range(8):
 E,P,dr,der=gradient(state);accepted=None;refusals=[]
 for power in range(5,15):
  h=QQ(1)/10**power;new=[[A+h*H for A,H in zip(rr,hr)]for rr,hr in zip(state,dr)]
  if not all(A.det()>0 and A.trace()>0 for rr in new for A in rr):refusals.append(dict(step=str(h),guard='positive'));continue
  minors=npt(new)
  if not any(x<0 for x in minors):refusals.append(dict(step=str(h),guard='NPT'));continue
  e,p1=cond(new);gain=P/E-p1/e
  if gain.lower()<=0:refusals.append(dict(step=str(h),guard='decrease'));continue
  assert sum(A.trace()for rr in new for A in rr)==1
  accepted=dict(iteration=step+1,step=str(h),quotient=str(p1/e),gain=str(gain),directional_derivative=str(der),negative_PT_minors=list(map(lambda x:str(R(x)),[x for x in minors if x<0])),refusals=refusals,rational_direction=[[[list(map(lambda x:str(QQ(x)),row))for row in A.rows()]for A in rr]for rr in dr]);state=new;break
 assert accepted;rows.append(accepted);print(step+1,accepted['quotient'],flush=True)
out=dict(schema='Theory426SuccessiveConditionalNPT-v1',status='PASS-EIGHT-RECOMPUTED-FULL-TANGENT-DESCENTS',receiver=old['receiver'],input_quotient=old['step']['quotient'],rows=rows,final_state_enclosures=[[[list(map(lambda x:str(R(x)),row))for row in A.rows()]for A in rr]for rr in state],exact_reconstruction='Pinned425 normalized algebraic state plus the8retained rational directions times their exact rational steps',source='2609.15902 conditional production and BKM Frechet derivative; actual two-corner reset terms retained',full_tangent_dimension=1457,guards='Exact trace1, exact positive block determinants, actual partial-transpose negative minor, and certified quotient decrease at every changed state. Each tangent is recomputed; no stationary/global assertion.',source_normalization='EP>=2 alpha D_E, so final quotient/2 is only an upper bound on a valid complete MLSI constant.',remaining='Stationarity/global NPT minimum, PPT boundary, spatial variations, fullM54 extension and original geometric/clock comparisons remain.',input_pin=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),automatic_promotions=0,native_composable=False)
(D/'npt-successive-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
