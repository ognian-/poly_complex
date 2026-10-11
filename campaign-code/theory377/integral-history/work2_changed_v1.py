from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip,time,datetime
R=Path.cwd();O=Path(__file__).resolve().parent
question=dict(created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question='For a new nonuniform original324cochain with two independent compact halfinteger ties, do all feasible nearest sectors survive exact full85period and324/486equation checks? How does a new signed pair of puncture phases change the radius?',prior_solver='campaign-code/theory373/integral-history/work2_generic_v1.py',before_search='before-search-03-v1.json',full_parent_closed=False,automatic_promotions=0)
(O/'work2-changed-question-v1.json').write_text(json.dumps(question,indent=2)+'\n')
old=runpy.run_path(str(R/'campaign-code/theory373/integral-history/work2_generic_v1.py'));C,P,solve=old['C'],old['P'],old['solve']
phases=[Q(1,2),Q(-1,2),Q(1,3),Q(-2,5)]
harmonic=C.add(*[({C.cell_address(v,I):p/27 for v in C.VERTICES},1)for I,p in zip(C.AXIS_SETS[3],phases)])
primitive={a:Q((31*a+377)%47-23,37)for a in range(486)if (31*a+377)%47!=23}
integer={a:(13*a+377)%19-9 for a in range(324)}
f=C.add((harmonic,1),(P.arithmetic_delta(2,primitive),1),(integer,1));rows=[]
for name,g in [('two-compact-ties',f),('signed-puncture-perturbation',C.add((f,1),(old['sections']['boundary',7],Q(1,7)),(old['sections']['boundary',29],Q(-1,7))))]:
 t=time.monotonic();r=solve(g,sector_budget=16,node_budget=10000,allow_ppl=True);r.update(input_name=name,elapsed_seconds=time.monotonic()-t,new_input=True);rows.append(r)
 print(name,r['status'],r['feasible_radius'],len(r['solved_sectors']),r['balanced_DFS_nodes'],flush=True)
 if name=='two-compact-ties':
  assert r['status']=='EXACT_GLOBAL_OPTIMUM' and Q(r['feasible_radius'])==Q(1,54)
  tie_sectors=[s for s in r['solved_sectors']if Q(s['radius'])==Q(1,54)]
  assert len(tie_sectors)==4
out=dict(schema='Theory377ChangedOriginalWork2-v1',rows=rows,full84_parent_closed=False,source_engine_not_replayed_input=True,weights='all324weights1: original norm retained',nearest_tie_family='all4 compactperiod tie sectors exactly retained',automatic_promotions=0)
(O/'work2-changed-receipt-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0))
