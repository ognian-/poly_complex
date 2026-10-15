"""Five independent block-population tangent directions at the actual413 state."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
src=Path('campaign-code/theory413/analytic/npt_tangent_v1.py').read_text();ns={'__file__':str(D/'npt_population_v1.py')};exec(src[:src.index('out=dict')],ns)
QQ,AA,R,matrix,spectral,q,lam,evaluate,blocks=[ns[k]for k in ['QQ','AA','R','matrix','spectral','q','lam','evaluate','blocks']]
state=ns['arr'];E,P=evaluate(state);directions=[];ref=(1,2)
for rr in range(2):
 for kk in range(3):
  if(rr,kk)==ref:continue
  deriv=[[matrix.zero(AA,A.nrows())for A in row]for row in state]
  deriv[rr][kk]=state[rr][kk]/state[rr][kk].trace();r,k=ref;deriv[r][k]=-state[r][k]/state[r][k].trace()
  de=R(0);dp=R(0)
  for r in range(2):
   for k in range(len(state[r])):
    A=state[r][k];B=A.change_ring(R);Ap=deriv[r][k].change_ring(R);I=matrix.identity(R,A.nrows());pr=q if r==0 else 1-q
    log=spectral(A,matrix.identity(AA,A.nrows()))[0]+R(QQ(27)/pr).log()*I
    G=lam*(B-matrix.diagonal(R,B.diagonal()))+B-R(pr)*(state[0][k]+state[1][k]).change_ring(R)
    Gp=lam*(Ap-matrix.diagonal(R,Ap.diagonal()))+Ap-R(pr)*(deriv[0][k]+deriv[1][k]).change_ring(R)
    coefficient=R(deriv[r][k].trace()/A.trace());de+=(Ap*(log+I)).trace();dp+=(Gp*log).trace()+coefficient*G.trace()
  dq=(dp*E-P*de)/(E*E);assert not dq.contains_zero();step=-QQ(1)/10**7 if dq.lower()>0 else QQ(1)/10**7
  changed=[[state[r][k]+step*deriv[r][k]for k in range(len(state[r]))]for r in range(2)]
  assert all(A.det()>0 and A.trace()>0 for row in changed for A in row)
  assert sum(A.trace()for row in changed for A in row)==sum(A.trace()for row in state for A in row)
  e,p=evaluate(changed);gain=P/E-p/e;assert gain.lower()>0
  Cs=[]
  for r in range(2):
   C=matrix(AA,3)
   for i in range(3):
    ix=10*i;k=next(k for k,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=changed[r][k][pos,pos]
   for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=changed[r][k][0,1]
   Cs.append(C.det())
  assert any(x<0 for x in Cs)
  directions.append(dict(from_reference=list(ref),to_block=[rr,kk],derivative_ball=str(dq),rational_step=str(step),improvement_ball=str(gain),new_quotient_ball=str(p/e),PT_determinants=list(map(lambda x:str(R(x)),Cs)),positive_and_trace_exact=True,NPT_exact=True))
best=min(directions,key=lambda x:R(x['new_quotient_ball']).upper())
out=dict(schema='Theory414NPTIndependentPopulationDirections-v1',status='PASS',receiver='Actual413 simultaneous sixangle descended54state; fixed referenceq2/5 lambda17/10.',directions=directions,best=best,original_quotient_ball=str(P/E),actual_derivative='dP includes both reset-coupled blockstates and the logarithmic derivative dlogA=(dm/m)I; quotient derivative(dP E-P dE)/E². Five independent relative blockmass directions preserve trace.',remaining='No constrained full54stationarity or globaloptimum. Geometric/Floer/physicalmetric map remains separate.',automatic_promotions=0,native_composable=False)
(D/'npt-population-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS five independent population directions',best['improvement_ball'])
