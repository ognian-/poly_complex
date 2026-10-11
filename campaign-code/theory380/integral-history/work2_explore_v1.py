from pathlib import Path
from fractions import Fraction as Q
import runpy,json,time
D=Path(__file__).resolve().parent;M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P=M['C'],M['P'];s=M['sections'];rows=[]
# Exact original harmonic floor remains 1/243 as in Theory379.
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])])
for aa,bb in [(3,1),(4,1),(5,1),(5,2),(5,3),(5,4),(5,5),(6,4),(6,5),(6,6),(7,5),(8,3),(7,-3),(3,-3)]:
 a,b=Q(aa,10),Q(bb,10);f=C.add((harm,1),(s['boundary',0],a),(s['boundary',1],b),(s['boundary',40],-a),(s['boundary',41],-b));t=time.monotonic();r=M['solve'](f,sector_budget=128,node_budget=200000);print(str(a),str(b),r['feasible_radius'],r['status'],len(r['solved_sectors']),round(time.monotonic()-t,2),flush=True);rows.append(dict(a=str(a),b=str(b),result=r))
(D/'work2-adjacent-exploration-v1.json').write_text(json.dumps(dict(rows=rows),sort_keys=True)+'\n')
