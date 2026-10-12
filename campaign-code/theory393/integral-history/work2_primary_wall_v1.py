from pathlib import Path
from fractions import Fraction as Q
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);M,cochain=ns['M'],ns['cochain'];w=[Q(1)+Q(i%3,5)for i in range(324)]
for t in [Q(355),Q(3200,9),Q(356)]:
 a=Q(113,250)+t/100000;b=(83-48*a)/131;r=M['solve'](cochain(a,b),sector_budget=2500,node_budget=600000,weights=w,allow_ppl=True);name=str(t).replace('/','_');(D/f'work2-primary-wall-{name}-v1.json.gz').write_bytes(gzip.compress(json.dumps(r).encode(),mtime=0));print('wall',t,r['status'],r['feasible_radius'],len([z for z in r['solved_sectors']if Q(z['radius'])==Q(r['feasible_radius'])]),flush=True)
