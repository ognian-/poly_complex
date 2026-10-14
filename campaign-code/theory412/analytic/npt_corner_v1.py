"""Independent corner rotations at the improved411 population state."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
src=Path('campaign-code/theory411/analytic/npt_population_v1.py').read_text();ns={'__file__':str(D/'npt_corner_v1.py')};exec(src[:src.index('e,p,g=')],ns)
QQ,AA,R,matrix,base,spectral,q,lam=[ns[k]for k in ['QQ','AA','R','matrix','base','spectral','q','lam']]
old=json.load(open('campaign-code/theory411/analytic/npt-population-output-v1.json'));delta=QQ(old['chosen_delta']);scales=[1+delta/q,1-delta/(1-q)];seed=[[scales[r]*A for A in base[r]]for r in range(2)]
def evaluate(arr):
 e=R(0);p=R(0)
 for r in range(2):
  for k,A in enumerate(arr[r]):
   sigr=q if r==0 else 1-q;B=A.change_ring(R);I=matrix.identity(R,A.nrows());log=spectral(A,matrix.identity(AA,A.nrows()))[0]+R(QQ(27)/sigr).log()*I
   G=lam*(B-matrix.diagonal(R,B.diagonal()))+B-R(sigr)*(arr[0][k]+arr[1][k]).change_ring(R)
   e+=(B*log).trace();p+=(G*log).trace()
 return e,p
E,P=evaluate(seed);rows=[];best=None
for r in range(2):
 for k in range(3):
  for sign in [-1,1]:
   t=QQ(sign)/100000;U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t)
   arr=[[A for A in row]for row in seed];arr[r][k]=U*arr[r][k]*U.T
   e,p=evaluate(arr);gain=P/E-p/e
   assert abs(e-E).contains_zero()
   # Actual3x3 partialtranspose corner from original block index convention.
   Cs=[];blocks=ns.get('blocks')
   # blocks is in earlier ns of boundary; reconstruct inherited stableindex mapping.
   init=Path('campaign-code/theory409/analytic/npt_independent_v1.py').read_text();bb={'__file__':str(D/'npt_corner_v1.py')};exec(init[:init.index('center=')],bb);blocks=bb['blocks']
   for rr in range(2):
    C=matrix(AA,3)
    for i in range(3):
     ix=10*i;kk=next(kk for kk,(ids,_)in enumerate(blocks[rr])if ix in ids);pos=blocks[rr][kk][0].index(ix);C[i,i]=arr[rr][kk][pos,pos]
    for kk,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=arr[rr][kk][0,1]
    Cs.append(C)
   npt=any(C.det()<0 for C in Cs);assert npt
   row=dict(corner=r,block=k,cayley_parameter=str(t),quotient=str(p/e),improvement=str(gain),NPT_exact=True,PT_determinants=[str(R(C.det()))for C in Cs]);rows.append(row)
   if gain.lower()>0 and(best is None or gain.lower()>best[0]):best=(gain.lower(),row)
assert best is not None
out=dict(schema='Theory412NPTIndependentCornerRotation-v1',status='PASS',automatic_promotions=0,receiver='Actual54state improved411populationstate, fixedq2/5 lambda17/10, constantonoriginalL81.',input_population_delta=str(delta),old_quotient=str(P/E),checks=rows,best=best[1],proof='Single2x2Cayleyrotation preserves eachblock spectrum, strictpositivity, trace and totalentropy. Fullreset/pinching production is recomputed, and actualpartialtranspose determinants certifyNPT. One strictimprovement rejects stationarity in this independentangle direction.',remaining='All54state constrainedstationarity/globaloptimum and geometric smoothangular/physicalclock identification; bounded12directions are not a globalclassification.',native_composable=False)
(D/'npt-corner-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS newindependentcornerimprovement',best[1]['improvement'])
