from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip,sys,os
os.chdir('/home/ogi-agent/github/poly_complex');D=Path('campaign-code/theory400/review-integral-root');out=json.load(open(D/'independent-geometric-results-v1.json'))
def load(p):return json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
def record(k,v):
 out[k]=v;(D/'independent-geometric-results-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=str)+'\n');print(k,v,flush=True)
# New AS local geometry through an independent projective formal chart at infinity.
R3=PowerSeriesRing(GF(3),'t',default_prec=16);tt=R3.gen().add_bigoh(16);uu=R3(0).add_bigoh(16)
for k in range(16):uu=tt**4+uu**3-tt**2*uu**2
assert(uu-uu**3-tt**4+tt**2*uu**2).valuation()>=16
traces={};ints={}
for a,b in product(range(3),repeat=2):
 if a==b==0:traces[(a,b)]=6;continue
 cc=GF(3)(a)+GF(3)(b*(b-1))/GF(3)(2);tp=(tt+b*uu)/(1+b*tt+cc*uu);mult=int((tp-tt).valuation());assert mult==(5 if b==0 else 2);ints[str((a,b))]=mult;traces[(a,b)]=2-mult
K=CyclotomicField(3);z=K.gen();multiplicities={str((r,s)):sum(traces[a,b]*z**(-r*a-s*b)for a,b in product(range(3),repeat=2))/9 for r,s in product(range(3),repeat=2)};assert all(v==(0 if r==0 else 1)for (r,s),v in[(eval(k),v)for k,v in multiplicities.items()])
record('AS',dict(projective_chart='u-u^3=t^4-t^2*u^2, t=Y/V, u=Z/V',formal_precision=16,local_intersections=ints,character_multiplicities=multiplicities,genus='smooth plane quartic, genus3',marked_char0_obstruction='faithful finite point stabilizer in characteristic0 is cyclic; full C3xC3 action is excluded',abstract_normalform_not_geometric_primitive_basis=True))
