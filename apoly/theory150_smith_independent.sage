#!/usr/bin/env sage
"""Read-free exact Smith reconstruction for the Fermat matching packet."""
import itertools
import json
from collections import Counter

p=7
labels=list(itertools.product(range(p),repeat=3))
seen=set();directions=[]
for row in itertools.product(range(1,p),repeat=3):
    representative=min(tuple((u*x)%p for x in row) for u in range(1,p))
    if representative not in seen:
        seen.add(representative);directions.append(representative)

matrix_full=matrix(ZZ,[[6 if sum(k[i]*I[i] for i in range(3))%p==r else -1
                        for k in directions for r in range(6)] for I in labels])
smith=matrix_full.smith_form()[0]
invariants=[abs(ZZ(smith[i,i])) for i in range(matrix_full.ncols())]
one=matrix(ZZ,[[6 if sum(directions[0][i]*I[i] for i in range(3))%p==r else -1
                for r in range(6)] for I in labels])
one_smith=one.smith_form()[0]
one_invariants=[abs(ZZ(one_smith[i,i])) for i in range(6)]
counts=Counter(map(int,invariants))
payload={
    "directions":len(directions),"labels":len(labels),"shape":list(matrix_full.dimensions()),
    "rank":int(matrix_full.rank()),"mod7_rank":int(matrix_full.change_ring(GF(7)).rank()),
    "invariants":{str(k):v for k,v in sorted(counts.items())},
    "valuation_sum":sum(int(x.valuation(7)) for x in invariants),
    "exponent":int(max(invariants)),"one_direction":list(map(int,one_invariants)),
}
checks={"shape":payload["shape"]==[343,216],"rank":payload["rank"]==216,
        "mod7_rank":payload["mod7_rank"]==1,
        "distribution":payload["invariants"]=={"1":1,"7":80,"49":125,"343":10},
        "valuation_sum":payload["valuation_sum"]==360,"exponent":payload["exponent"]==343,
        "one_direction":payload["one_direction"]==[1,7,7,7,7,7]}
print(json.dumps({"payload":payload,"checks":checks,"passed":sum(checks.values()),
                  "failures":sum(not x for x in checks.values())},sort_keys=True))
assert all(checks.values())
