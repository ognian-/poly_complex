"""New finite constrained line from current414 NPT witness, not a global optimum."""
from pathlib import Path
import json,datetime
D=Path(__file__).resolve().parent
(D/'npt-prospective-v1.json').write_text(json.dumps(dict(question='Can a larger admissible population displacement improve the current414NPTstate while preserving exact positivity and a negative partial-transpose minor?',probe='Powers-of-two rational displacements on each of five trace-preserving population directions; reject PSD or NPT loss; independently evaluate source production ratio.',frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),selected_constructor=False,automatic_promotions=0),indent=2)+'\n')
src=Path('campaign-code/theory413/analytic/npt_tangent_v1.py').read_text();ns={'__file__':str(D/'npt_population_line_v1.py')};exec(src[:src.index('out=dict')],ns)
QQ,AA,R,matrix,evaluate,blocks=[ns[k]for k in ['QQ','AA','R','matrix','evaluate','blocks']];state=ns['arr']
# Exact reconstruction of the admitted414 best state is a necessary input, not new execution credit.
old=json.load(open('campaign-code/theory414/analytic/npt-population-output-v1.json'))['best'];ref=tuple(old['from_reference']);target=tuple(old['to_block']);step=QQ(old['rational_step'])
directions={}
for r in range(2):
 for k in range(3):
  if(r,k)==ref:continue
  ds=[[matrix.zero(AA,A.nrows())for A in row]for row in state];ds[r][k]=state[r][k]/state[r][k].trace();ds[ref[0]][ref[1]]=-state[ref[0]][ref[1]]/state[ref[0]][ref[1]].trace();directions[r,k]=ds
initial=[[state[r][k]+step*directions[target][r][k]for k in range(len(state[r]))]for r in range(2)];E,P=evaluate(initial);rows=[];rejects=[]
for target,ds in directions.items():
 for h in [QQ(-1)/10000,QQ(1)/10000,QQ(-1)/1000,QQ(1)/1000]:
  arr=[[initial[r][k]+h*ds[r][k]for k in range(len(initial[r]))]for r in range(2)]
  if not all(A.det()>0 and A.trace()>0 for row in arr for A in row):rejects.append(dict(target=target,step=str(h),reason='positivity'));continue
  cs=[]
  for rr in range(2):
   C=matrix(AA,3)
   for i in range(3):
    ix=10*i;kk=next(k for k,(ids,_)in enumerate(blocks[rr])if ix in ids);pos=blocks[rr][kk][0].index(ix);C[i,i]=arr[rr][kk][pos,pos]
   for kk,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=arr[rr][kk][0,1]
   cs.append(C.det())
  if not any(x<0 for x in cs):rejects.append(dict(target=target,step=str(h),reason='NPT minor certificate lost'));continue
  ee,pp=evaluate(arr);rows.append(dict(target=target,step=str(h),entropy=str(ee),production=str(pp),ratio=str(pp/ee),gain_over_current414=str(P/E-pp/ee),NPT_minors=[str(R(x))for x in cs]))
best=min(rows,key=lambda x:R(x['ratio']).upper())
out=dict(schema='Theory422NPTPopulationLine-v1',status='PASS',receiver='Actual414best NPT54state, q2/5 lambda17/10; original fixedalgebra and source production retained',input_ratio=str(P/E),changed_rows=rows,rejected=rejects,best=best,improvement_found=bool(R(best['gain_over_current414']).lower()>0),source_factor='Displayed ratio is EP/D, so source alpha upper is half this ratio. No misnormalized MLSI claim.',remaining='Full constrained54stationarity and global NPT minimum, all offblock/spatial variations, sharp conditionalCMLSI and originalsmooth/Floer metric remain. This bounded20pointline search preserves exact originalstate but does not close those questions.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'npt-population-line-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS boundedNPTlinebestgain',best['gain_over_current414'])
