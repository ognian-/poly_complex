from pathlib import Path
from fractions import Fraction as Q
from sage.all import QQ
import gzip,json,time
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);exec(s[s.index('def metric('):s.index('out=[]')].replace('1e-7','1e-9').replace("'ftol':1e-12","'ftol':1e-14"),ns)
r=json.load(gzip.open('campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz','rt'));R=QQ(r['feasible_radius']);w=[Q(1)+Q(i%3,5)for i in range(324)];mins=[z for z in r['solved_sectors']if QQ(z['radius'])==R];out=[]
for i,z in enumerate(mins):
 q=ns['metric']([Q(p)-j for p,j in zip(r['periods'],z['integer_periods'])],w,R,{j:Q(v)for j,v in z['primal']});q.update(integer_periods=z['integer_periods'],index=i);out.append(q)
 print(i,len(mins),q['energy'],flush=True)
 (D/'work2-all1170-progress-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0))
best=min(QQ(z['energy'])for z in out);win=[z for z in out if QQ(z['energy'])==best]
o=dict(schema='Theory395All1170Secondary-v1',t=1170,primary_radius=str(R),all_solved_sector_count=len(r['solved_sectors']),primary_minimizer_count=len(mins),all_secondary_results=out,best_energy=str(best),winner_indices=[z['index']for z in win],unique=len(win)==1,automatic_promotions=0)
(D/'work2-all1170-v1.json.gz').write_bytes(gzip.compress(json.dumps(o,sort_keys=True).encode(),mtime=0));print('DONE',len(mins),best,o['winner_indices'])
