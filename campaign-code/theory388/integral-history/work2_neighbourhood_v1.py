from pathlib import Path
from fractions import Fraction as Q
import json,gzip,time
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns)
M,C,cycles,cochain,metric=[ns[k]for k in('M','C','cycles','cochain','metric')];w=[Q(1)+Q(i%3,5)for i in range(324)];out=[]
for da in [Q(-1,100000),Q(1,100000)]:
 for eta in [Q(-1,10000),Q(0),Q(1,10000)]:
  a=Q(113,250)+da;b=(83-48*a)/131+eta;r=M['solve'](cochain(a,b),sector_budget=2000,node_budget=500000,weights=w,allow_ppl=True);R=Q(r['feasible_radius']);mins=[x for x in r['solved_sectors']if Q(x['radius'])==R];print('point',da,eta,R,len(mins),flush=True);mm=[]
  for k,x in enumerate(mins):
   z=metric([Q(p)-n for p,n in zip(r['periods'],x['integer_periods'])],w,R,{i:Q(v)for i,v in x['primal']});z['integer_periods']=x['integer_periods'];mm.append(z)
  out.append({'da':str(da),'eta':str(eta),'a':str(a),'b':str(b),'radius':r,'sector_metrics':mm,'best_indices':[k for k,z in enumerate(mm)if Q(z['energy'])==min(Q(y['energy'])for y in mm)]})
  (D/'work2-neighbourhood-samples-v1.json.gz').write_bytes(gzip.compress(json.dumps({'schema':'Theory388Work2NeighbourhoodSamples-v1','points':out,'automatic_promotions':0}).encode(),mtime=0))
