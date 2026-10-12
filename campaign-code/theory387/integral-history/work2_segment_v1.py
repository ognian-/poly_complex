from pathlib import Path
from fractions import Fraction as Q
import json,gzip,time,sys
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns)
M,C,cycles,cochain,metric=[ns[k]for k in('M','C','cycles','cochain','metric')]
a=Q(113,250);bw=(83-48*a)/131;w=[Q(1)+Q(i%3,5)for i in range(324)];out=[]
for t in (-1,0,1):
 b=bw+Q(t,10000);r=M['solve'](cochain(a,b),sector_budget=1600,node_budget=400000,weights=w,allow_ppl=True);R=Q(r['feasible_radius']);mins=[x for x in r['solved_sectors']if Q(x['radius'])==R]
 print('point',t,a,b,R,r['status'],'sectors',len(mins),flush=True);mm=[]
 for k,x in enumerate(mins):
  rhs=[Q(p)-n for p,n in zip(r['periods'],x['integer_periods'])];z=metric(rhs,w,R,{i:Q(q)for i,q in x['primal']});z['integer_periods']=x['integer_periods'];mm.append(z)
  if k%10==0:print('metric',t,k,flush=True)
 out.append(dict(t=t,a=str(a),b=str(b),radius=r,sector_metrics=mm,best_indices=[k for k,z in enumerate(mm)if Q(z['energy'])==min(Q(j['energy'])for j in mm)]))
 (D/'work2-segment-samples-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(schema='Theory387Work2SegmentSamples-v1',segment={'a':str(a),'b':str(bw)+'+t/10000','t':['-1','1']},points=out,automatic_promotions=0)).encode(),mtime=0))
