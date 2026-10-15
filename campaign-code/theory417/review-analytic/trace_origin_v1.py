from pathlib import Path
from sage.all import *
import json
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory411/analytic/npt_population_v1.py').read_text();ns={'__file__':str(D/'trace_origin_v1.py')};exec(s[:s.index('e,p,g=')],ns)
base=ns['base'];q=ns['q'];m=[sum(A.trace() for A in rr) for rr in base];delta=QQ(json.load(open('campaign-code/theory411/analytic/npt-population-output-v1.json'))['chosen_delta'])
scales=[1+delta/q,1-delta/(1-q)];after=sum(m[i]*scales[i] for i in range(2))
out={'schema':'Theory417NPTNormalizationOrigin-v1','before411_corner_masses':list(map(str,m)),'before411_total_mass':str(sum(m)),'reference_corner_masses':[str(q),str(1-q)],'411_chosen_delta':str(delta),'411_scaling_factors':list(map(str,scales)),'after411_total_mass':str(after),'cause':'Population scaling1+delta/q and1-delta/(1-q) preserves trace only if the actual corner masses have ratioq:(1-q); these actual corner masses do not. Later trace-zero directions preserve the inherited excess.','automatic_promotions':0}
assert sum(m)==1 and after==QQ(7200061)/7200000
(D/'trace-origin-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
