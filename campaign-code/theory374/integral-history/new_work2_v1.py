"""Changed input execution of the inherited generic full84 exact certificate solver."""
from pathlib import Path
from fractions import Fraction as Q
import runpy,random,json,time,sys
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
old=runpy.run_path(str(R/'campaign-code/theory373/integral-history/work2_generic_v1.py'))
C,P,solve=old['C'],old['P'],old['solve']
rows=[]
for tag,seed,scale,sector_budget,node_budget in [('dense-new374',37401,73,32,100000),('mixed-halfwindow-new374',37402,97,8,20000)]:
    rng=random.Random(seed)
    dense={a:Q(rng.randrange(-2,3),scale)+Q((11*a+seed)%17,100003) for a in range(324)}
    harmonic=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1) for I,q in zip(C.AXIS_SETS[3],[Q(13,25),Q(4,9),Q(-3,8),Q(7,20)])])
    primitive={a:Q((29*a+seed)%43-21,31)for a in range(486)if(29*a+seed)%43!=21}
    ints={a:(a*7+seed)%17-8 for a in range(324)}
    f=C.add((dense,1),(harmonic,1),(P.arithmetic_delta(2,primitive),1),(ints,1))
    if tag.startswith('mixed'):
        duals=C.top_dual(C.DEFAULT_ROOT)
        f=C.add((f,1),*[(duals['boundary',b],q)for b,q in [(0,Q(1,2)),(7,Q(-1,2)),(23,Q(49,100)),(41,Q(-49,100)),(68,Q(1,3))]])
    start=time.monotonic();row=solve(f,sector_budget=sector_budget,node_budget=node_budget,allow_ppl=True)
    row.update(input_tag=tag,seed=seed,elapsed_seconds=time.monotonic()-start,constructor_provenance='Existing373 generic solve evaluated on genuinely changed374 rational324cochain; prior certificates not replayed.',cost_scope='DFS nodes, exact sector/cut counts, wall time only; oracle internals and rational bit complexity not counted.')
    rows.append(row)
    print(tag,row['status'],row['feasible_radius'],len(row['solved_sectors']),row['balanced_DFS_nodes'],flush=True)
    if tag.startswith('dense'):
        start=time.monotonic();cutoff=solve(f,sector_budget=1,node_budget=1,allow_ppl=True)
        cutoff.update(input_tag=tag+'.forced-node-cutoff',elapsed_seconds=time.monotonic()-start,purpose='Same changed input but strict1-node budget tests useful exact feasible output without any optimality claim.')
        assert cutoff['status']=='PARTIAL_BUDGET_OR_EXACT_ORACLE_STOP'
        rows.append(cutoff)
out=dict(schema='Theory374ChangedGenericWork2Inputs-v1',rows=rows,automatic_promotions=0,native_ports=0,full_parent_closed=False)
(O/'new-work2-receipt-v1.json').write_text(json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n')
