"""Successive full-tangent BKM steps on the actual normalized425 NPT state."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;p=Path('campaign-code/theory425/analytic/npt_full_gradient_v1.py');prefix=p.read_text().split('S=[A+B')[0];ns={'__file__':str(D/'npt_stationarity_v1.py')};exec(compile(prefix,str(p),'exec'),ns)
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
old426=json.load(open('campaign-code/theory426/analytic/npt-successive-output-v1.json'))
for row in old426['rows']:
 h=QQ(row['step']);dr=[[matrix(AA,[[QQ(x)for x in rr]for rr in A])for A in ar]for ar in row['rational_direction']];state=[[A+h*H for A,H in zip(ar,hr)]for ar,hr in zip(state,dr)]
E,P,dr,der=gradient(state);assert(P/E-R(old426['rows'][-1]['quotient'])).contains_zero()
min_eigen=min(min(A.eigenvalues())for ar in state for A in ar)
minors=npt(state);min_minor=min(minors);assert min_eigen>0 and min_minor<0
norm2=sum((H*H).trace()for ar in dr for H in ar);hnorm=R(norm2).sqrt();grad_norm_lower=-der/hnorm
assert grad_norm_lower.lower()>0
rows=[]
for h in [QQ(1)/10**13,QQ(1)/10**14]:
 changed=[[A+h*H for A,H in zip(ar,hr)]for ar,hr in zip(state,dr)]
 assert all(min(A.eigenvalues())>0 for ar in changed for A in ar)
 assert min(npt(changed))<0
 ee,pp=cond(changed);assert(P/E-pp/ee).lower()>0
 rows.append(dict(step=str(h),quotient=str(pp/ee),gain=str(P/E-pp/ee)))
# Two-sided feasibility at the smaller step proves the witness is interior, not a boundary KKT candidate.
h=QQ(1)/10**14;minus=[[A-h*H for A,H in zip(ar,hr)]for ar,hr in zip(state,dr)];assert all(min(A.eigenvalues())>0 for ar in minus for A in ar)and min(npt(minus))<0
out=dict(schema='Theory427NPTStationarity-v1',status='PASS-CERTIFIED-NONSTATIONARITY',receiver=old426['receiver'],full_tangent_dimension=1457,final426_quotient=str(P/E),minimum_eigenvalue=str(R(min_eigen)),negative_PT_minor=str(R(min_minor)),directional_derivative=str(der),direction_HS_norm=str(hnorm),projected_gradient_norm_lower=str(grad_norm_lower),both_signs_feasible_step=str(h),changed_steps=rows,rational_direction=[[[list(map(lambda x:str(QQ(x)),rr))for rr in A.rows()]for A in ar]for ar in dr],conclusion='The exact final426 NPT state is strictly interior and fails the full1457-dimensional stationary equations. A positive lower bound on the projected gradient norm and both-sign feasible tracezero perturbations exclude stationarity and a boundary-KKT interpretation at this state.',remaining='No other stationary point, global NPT optimum, PPT boundary optimum, spatial/fullM54/Floer or physical clock identification is established.',automatic_promotions=0,native_composable=False)
(D/'npt-stationarity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full1457 nonstationarity',out['projected_gradient_norm_lower'])
