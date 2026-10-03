"""PhaseEY bounded rational controls; no imported theorem certification."""
import itertools
import json
from fractions import Fraction as F

cases = 0
for m in range(1,4):
    for n in range(1,4):
        pairs = list(itertools.product(range(m),range(n)))
        for mask in range(1 << len(pairs)):
            r,s = [F(1,m)]*m,[F(1,n)]*n
            plan = [[F(0) for _ in range(n)] for _ in range(m)]
            original = {pairs[k] for k in range(len(pairs)) if (mask >> k)&1}
            added = []
            def assign(i,j):
                delta = min(r[i],s[j])
                plan[i][j] += delta
                r[i] -= delta
                s[j] -= delta
                assert all(x>=0 for x in r+s) and sum(r)==sum(s)
            for i,j in pairs:
                if (i,j) in original: assign(i,j)
            while sum(r):
                i = next(i for i,x in enumerate(r) if x>0)
                j = next(j for j,x in enumerate(s) if x>0)
                assert (i,j) not in original
                added.append((i,j))
                assign(i,j)
            assert len(added)<=m+n-1
            assert all(sum(row)==F(1,m) for row in plan)
            assert all(sum(plan[i][j] for i in range(m))==F(1,n) for j in range(n))
            cases+=1

rows = [v for v in itertools.product((0,1),repeat=4) if sum(v)==2]
def gram(rows):
    return [[sum(a*b for a,b in zip(x,y)) for y in rows] for x in rows]
switched = [tuple(1-x for x in v) for v in rows]
assert gram(rows)==gram(switched)
assert [sum(row[j] for row in rows) for j in range(4)]==[3]*4
assert [sum(row[j] for row in switched) for j in range(4)]==[3]*4
hostile = [(1,0,0,0)]+rows[1:]
assert gram(hostile)!=gram([tuple(1-x for x in v) for v in hostile])
print(json.dumps({"schema":"SeptemberFiniteControl-v1","phase":"PhaseEY",
 "sparse_support_masks_checked":cases,"sizes":"1<=M,N<=3",
 "balanced_half_rows":len(rows),"concurrence_unchanged":True,
 "unbalanced_hostile_rejected":True,
 "scope":"Finite rational residual-mass completion and local row-complement algebra only; not full transport optimality, Sinkhorn convergence or design classification.",
 "automatic_promotions":0,"native_checker_calls":0},indent=2))
