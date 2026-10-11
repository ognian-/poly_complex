from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip
M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P,s,cycles=(M[k]for k in('C','P','sections','cycles'));D=Path(__file__).resolve().parent
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])]);rows=[]
for a,b in [(Q(-1,50),Q(1,50)),(Q(-1,10),Q(1,10)),(Q(-1,2),Q(1,2)),(Q(-1,100),Q(-1,100)),(Q(-1,20),Q(-1,20)),(Q(-1,2),Q(-1,2)),(Q(-1,5),Q(-1,20)),(Q(-1,20),Q(-1,5))]:
 f=C.add((harm,1),(s['boundary',0],a),(s['boundary',1],b),(s['boundary',40],-a),(s['boundary',41],-b));rhs=[Q(C.evaluate(f,z))for z in cycles];r=M['exact_sector'](rhs,[Q(1)]*324,True);print(a,b,r['radius'],[(i,str(x))for i,x in enumerate(r['dual'])if x],flush=True);rows.append(dict(a=str(a),b=str(b),radius=str(r['radius']),dual=[str(x)for x in r['dual']]))
(D/'work2-explore-v1.json').write_text(json.dumps(rows,indent=2))
