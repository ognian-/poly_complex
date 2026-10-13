from pathlib import Path
from fractions import Fraction as Q
from sage.all import *
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);exec(s[s.index('def metric('):s.index('out=[]')].replace('1e-7','1e-9').replace("'ftol':1e-12","'ftol':1e-14"),ns)
w=[Q(1)+Q(i%3,5)for i in range(324)];t=2800;a=Q(113,250)+Q(t,100000);b=(83-48*a)/131;r=ns['M']['solve'](ns['cochain'](a,b),sector_budget=2500,node_budget=600000,weights=w,allow_ppl=True);(D/'work2-primary-2800-v1.json.gz').write_bytes(gzip.compress(json.dumps(r).encode(),mtime=0));R=QQ(r['feasible_radius']);mins=[z for z in r['solved_sectors']if QQ(z['radius'])==R];print('NEW PRIMARY',r['status'],R,'mins',len(mins),'solved',len(r['solved_sectors']),flush=True)
# Find all secondary optima at the actual changed point. Numerical proposals are checked by rational KKT.
out=[]
for i,z in enumerate(mins):
 q=ns['metric']([Q(p)-j for p,j in zip(r['periods'],z['integer_periods'])],w,R,{j:Q(v)for j,v in z['primal']});q.update(integer_periods=z['integer_periods'],index=i);out.append(q);print('secondary',i,len(mins),float(QQ(q['energy'])),flush=True);(D/'work2-all2800-progress-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0))
best=min(QQ(z['energy'])for z in out);wi=[z['index']for z in out if QQ(z['energy'])==best];o=dict(schema='Theory401Work2ActualChangedSector-v1',t=t,primary_radius=str(R),all_solved_sector_count=len(r['solved_sectors']),primary_minimizer_count=len(mins),all_secondary_results=out,best_energy=str(best),winner_indices=wi,unique=len(wi)==1,automatic_promotions=0);(D/'work2-all2800-v1.json.gz').write_bytes(gzip.compress(json.dumps(o,sort_keys=True).encode(),mtime=0));print('DONE',len(mins),wi,flush=True)
