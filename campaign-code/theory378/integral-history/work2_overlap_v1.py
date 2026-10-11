from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip,time
O=Path(__file__).resolve().parent;old=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P,solve=old['C'],old['P'],old['solve'];sec=old['sections']
rows=[]
for a,b in [(Q(3,10),Q(1,4)),(Q(2,7),Q(1,3)),(Q(7,20),Q(1,5)),(Q(1,4),Q(1,4)),(Q(1,3),Q(1,3))]:
 harmonic=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])]);h={i:Q((i*17+378)%41-20,43)for i in range(486)if(i*17+378)%41!=20};j={i:(i*7+378)%13-6 for i in range(324)}
 f=C.add((harmonic,1),(P.arithmetic_delta(2,h),1),(j,1),(sec['boundary',0],a),(sec['boundary',1],b),(sec['boundary',40],-a),(sec['boundary',41],-b))
 start=time.monotonic();r=solve(f,sector_budget=64,node_budget=200000,allow_ppl=True);r.update(a=str(a),b=str(b),elapsed_seconds=time.monotonic()-start);rows.append(r);print(a,b,r['status'],r['feasible_radius'],len(r['solved_sectors']),r['balanced_DFS_nodes'],flush=True)
(O/'work2-overlap-receipt-v1.json.gz').write_bytes(gzip.compress((json.dumps(dict(schema='Theory378UnequalOverlappingWork2-v1',rows=rows,receiver='original X3 unweighted',all84_retained=True,automatic_promotions=0),sort_keys=True)+'\n').encode(),mtime=0))
