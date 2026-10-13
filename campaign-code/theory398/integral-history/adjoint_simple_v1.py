from sage.all import GF,Matrix,vector
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent
A=[Matrix(GF(5),x['target_action'])for x in json.load(open(D/'sl2-full-projective-extension-v1.json'))['all120_actions']]
ranks=[]
for v in product(range(5),repeat=3):
 if not any(v):continue
 r=Matrix(GF(5),[a*vector(GF(5),v)for a in A]).rank();assert r==3;ranks.append(int(r))
(D/'adjoint-simplicity-v1.json').write_text(json.dumps(dict(schema='Theory398ActualAdjointSimplicity-v1',nonzero_vectors=len(ranks),all_orbit_span_ranks=sorted(set(ranks)),conclusion='Every nonzero invariant submodule contains a vector whose full actual group orbit spans the three-dimensional target; hence the target is simple.',automatic_promotions=0),indent=2)+'\n')
print('124 exact orbit span checks: target simple')
