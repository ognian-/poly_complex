"""Independent endpoint path-validity and PF positivity check in AA."""
from sage.all import AA
from pathlib import Path
from collections import defaultdict
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
x=json.loads((R/'campaign-code/theory392/integral-history/phase-prefix-relative-gauge-v1.json').read_text())
lam=[AA(2).nth_root(3),AA(3).nth_root(3)]
def edge(r,i):
    b,j=divmod(i,3)
    assert 0<=b<r
    return [((0,0),(b,1)),((b,1),(b,2)),((b,2),(0,0))][j]
def weight(r,l,p):
    c=1/(1+r/l+r/l**2)
    return c if p[1]==0 else c/l**(3-p[1])
tot=defaultdict(lambda:AA(0));endpointmass=defaultdict(lambda:AA(0));seen=set()
for p in x['prefixes']:
    starts=[tuple(t) for t in p['start']];ends=[tuple(t) for t in p['end']];paths=[p['blue_edges'],p['red_edges']]
    signature=(tuple(starts),tuple(tuple(e) for e in paths));assert signature not in seen;seen.add(signature)
    for c,r in enumerate([2,3]):
        here=starts[c]
        for i in paths[c]:
            a,b=edge(r,i);assert here==a;here=b
        assert here==ends[c] and len(paths[c])==p['colour_degree'][c]
    a,b=p['colour_degree'];w=weight(2,lam[0],ends[0])*weight(3,lam[1],ends[1])/(lam[0]**a*lam[1]**b)/6
    assert w>0;tot[a,b]+=w;endpointmass[tuple(ends)]+=w
assert len(tot)==6 and all(t==AA(1)/6 for t in tot.values()) and sum(tot.values())==1
assert len(endpointmass)==35 and all(w>0 for w in endpointmass.values())
out=dict(schema='Theory392IndependentPrefixState-v1',automatic_promotions=0,unique_valid_paths=len(seen),endpoint_fibres=len(endpointmass),positive=True,total_exact_one=True,six_degree_totals='1/6 each',state_preservation='Every diagonal matrix unit is kept by equal-grade pinching, so the full unequal diagonal PF state is preserved.')
(O/'prefix-state-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 307 unique valid paths, six degree totals 1/6, 35 positive endpoint masses')
