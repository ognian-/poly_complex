"""All54populationcoordinates with the actual conditional denominator."""
from pathlib import Path
import json
D=Path(__file__).parent
src=Path('campaign-code/theory422/analytic/npt_population_line_v1.py').read_text();ns={'__file__':str(D/'npt_full_population_v1.py'),'Path':Path,'json':json,'D':D};exec(src[src.index("src=Path('campaign-code/theory413"):src.index(';rows=[];rejects=[]')],ns)
QQ,AA,R,matrix,initial,blocks,evaluate=[ns[k]for k in ['QQ','AA','R','matrix','initial','blocks','evaluate']]
def cond(arr):
 ee,pp=evaluate(arr);fixed=R(0)
 for k in range(len(arr[0])):
  for j in range(arr[0][k].nrows()):
   z=R(arr[0][k][j,j]+arr[1][k][j,j]);fixed+=z*(27*z).log()
 return ee-fixed,pp
E,P=cond(initial);ratio=P/E;coords=[(r,k,j)for r in range(2)for k in range(len(initial[r]))for j in range(initial[r][k].nrows())];assert len(coords)==54;ref=coords[-1];rows=[];rejects=[]
def npt(arr):
 cs=[]
 for rr in range(2):
  C=matrix(AA,3)
  for i in range(3):
   ix=10*i;kk=next(k for k,(ids,_)in enumerate(blocks[rr])if ix in ids);pos=blocks[rr][kk][0].index(ix);C[i,i]=arr[rr][kk][pos,pos]
  for kk,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=arr[rr][kk][0,1]
  cs.append(C.det())
 return cs
for ix,target in enumerate(coords[:-1]):
 for h in [QQ(-1)/10000,QQ(1)/10000,QQ(-1)/100000,QQ(1)/100000]:
  arr=[[matrix(A)for A in row]for row in initial];r,k,j=target;arr[r][k][j,j]+=h;r,k,j=ref;arr[r][k][j,j]-=h
  if not all(A.det()>0 and A.trace()>0 for row in arr for A in row):rejects.append(dict(target=target,h=str(h),reason='PSD'));continue
  minors=npt(arr)
  if not any(x<0 for x in minors):rejects.append(dict(target=target,h=str(h),reason='NPT'));continue
  ee,pp=cond(arr);rr=pp/ee;gain=ratio-rr
  rows.append(dict(target=target,reference=ref,h=str(h),conditional_entropy=str(ee),production=str(pp),ratio=str(rr),gain=str(gain),gain_lower=float(gain.lower()),NPT_minors=[str(R(x))for x in minors]))
best=max(rows,key=lambda x:x['gain_lower']);assert best['gain_lower']>0
out=dict(schema='Theory424Full54PopulationProbe-v1',status='PASS-CERTIFIED-IMPROVEMENT-ON-ACTUAL-STATE',base_conditional_ratio=str(ratio),coordinates=54,independent_trace_preserving_directions=53,rows=rows,rejected=rejects,best=best,source_convention='EP>=2alpha D_E; displayedquotientmustbehalvedforanMLSIupperbound.',hostile='Usingfullreferenceentropyignoresvaryingfixedalgebramarginal; exactconditionaltermissubtractedafreshforeveryinput.',remaining='Fullcoupled54statestationarity, existingblock/offblockcouplings, boundary/globaloptimizationandsharpconditionalCMLSIremain. Finiteimprovementisnotcertifiedglobalminimum.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'npt-full-population-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS54population',len(rows),best)
