from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip,time
R=Path.cwd();O=Path(__file__).resolve().parent
old=runpy.run_path(str(R/'campaign-code/theory373/integral-history/work2_generic_v1.py'));C,P,solve=old['C'],old['P'],old['solve']
before=json.loads(gzip.decompress((O/'work2-changed-receipt-v1.json.gz').read_bytes()))
f={a:Q(q)for a,q in before['rows'][0]['input_f']};rows=[]
for t in [Q(1,27),Q(4,27),Q(1,6)]:
 g=C.add((f,1),(old['sections']['boundary',7],t),(old['sections']['boundary',29],-t));start=time.monotonic();r=solve(g,sector_budget=24,node_budget=10000,allow_ppl=True);r.update(t=str(t),elapsed_seconds=time.monotonic()-start);rows.append(r);print(t,r['status'],r['feasible_radius'],len(r['solved_sectors']),flush=True)
(O/'work2-phase-receipt-v1.json.gz').write_bytes(gzip.compress((json.dumps(dict(schema='Theory377Work2PerturbationPhase-v1',rows=rows,parameter_axis='t*(boundarydual7-boundarydual29)',automatic_promotions=0),sort_keys=True)+'\n').encode(),mtime=0))
