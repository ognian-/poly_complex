"""Certified new segment search along the actual full-gradient tangent."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
src=Path('campaign-code/theory415/analytic/npt_full_gradient_v1.py').read_text();ns={'__file__':str(D/'npt_line_search_v1.py')};exec(src[:src.index('step=QQ(1)/10**8')],ns)
QQ,AA,R,matrix,state,dirs,evaluate,blocks,E,P=[ns[k]for k in ['QQ','AA','R','matrix','state','dirs','evaluate','blocks','E','P']]
#415's step1e-8 is the input; test genuinely new larger displacement on the same verified tangent.
rows=[];best=None
for step in [QQ(1)/10**7,QQ(1)/10**6,QQ(1)/10**5,QQ(1)/10**4,QQ(1)/10**3]:
 changed=[[A+step*H for A,H in zip(rr,hh)]for rr,hh in zip(state,dirs)]
 positive=all(A.det()>0 and A.trace()>0 for row in changed for A in row)
 if not positive:rows.append({'step':str(step),'positive':False});continue
 e,p=evaluate(changed);gain=P/E-p/e
 cs=[]
 for r in range(2):
  C=matrix(AA,3)
  for i in range(3):
   ix=10*i;k=next(k for k,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=changed[r][k][pos,pos]
  for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=changed[r][k][0,1]
  cs.append(C.det())
 row={'step':str(step),'positive':True,'gain_ball':str(gain),'quotient_ball':str(p/e),'NPT':any(v<0 for v in cs),'partial_transpose_determinants':list(map(lambda x:str(R(x)),cs))};rows.append(row)
 if gain.lower()>0 and row['NPT'] and(best is None or (p/e).upper()<best[0]):best=((p/e).upper(),row)
assert best is not None
old=R(json.load(open('campaign-code/theory415/analytic/npt-full-gradient-output-v1.json'))['new_quotient_ball']);assert best[0]<old.lower()
out={'schema':'Theory416ActualNPTLineSearch-v1','status':'PASS','input':'Full exact rational tangent at actual415 pre-step state;415 step1e-8 completed operand.','tests':rows,'best':best[1],'strictly_below415':True,'remaining':'Segment search gives no stationary classification/global optimum; all-spatial/native physical metrics remain.','automatic_promotions':0}
(D/'npt-line-search-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS improved actual NPT state',best[1])
