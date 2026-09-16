#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 167's finite core."""
from __future__ import annotations

from fractions import Fraction as Q
from itertools import product
import json


def compose(left, right):
    return tuple(None if value is None or left[value] is None else left[value]
                 for value in right)


def generated_monoid(size, generators):
    identity = tuple(range(size)); seen = {identity}; frontier = [identity]
    while frontier:
        value = frontier.pop()
        for generator in generators:
            for candidate in (compose(generator, value), compose(value, generator)):
                if candidate not in seen:
                    seen.add(candidate); frontier.append(candidate)
    return seen


def occurrence_monoid(k):
    size = 1 << k; generators = []
    for bit in range(k):
        add, remove = [], []
        for state in range(size):
            add.append(None if state >> bit & 1 else state | 1 << bit)
            remove.append(state & ~(1 << bit) if state >> bit & 1 else None)
        generators.extend((tuple(add), tuple(remove)))
    monoid = generated_monoid(size, generators)
    ranks = {}
    for value in monoid:
        rank = len({x for x in value if x is not None}); ranks[rank] = ranks.get(rank, 0) + 1
    return {"size": len(monoid),
            "idempotents": sum(compose(value, value) == value for value in monoid),
            "ranks": ranks}


def interval_monoid(e):
    size = e + 1
    up = tuple(i + 1 if i < e else None for i in range(size))
    down = tuple(i - 1 if i else None for i in range(size))
    return len(generated_monoid(size, (up, down)))


def rank(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    if not a: return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None: continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][c]; a[r] = [x / p for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                q = a[i][c]; a[i] = [x - q*y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def mm(a, b):
    return [[sum((Q(a[i][k]) * Q(b[k][j]) for k in range(len(b))), Q(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[Q(x)+Q(y) for x, y in zip(rx, ry)] for rx, ry in zip(a, b)]


def transpose(a): return [list(row) for row in zip(*a)]


def hodge_fixture():
    basis = ("1", "z", "x", "c", "e", "b", "w")
    degree = {"1":0, "z":1, "x":2, "c":2, "e":2, "b":3, "w":4}
    table = {("x","x"):{"w":Q(1)}, ("c","c"):{"w":Q(2)},
             ("c","e"):{"w":Q(1)}, ("e","c"):{"w":Q(1)},
             ("z","b"):{"w":Q(1)}, ("b","z"):{"w":Q(-1)}}
    d = {"z":{"e":Q(1)}, "c":{"b":Q(1)}}
    def mul_atom(a,b):
        if a == "1": return {b:Q(1)}
        if b == "1": return {a:Q(1)}
        return table.get((a,b),{})
    def differential(v):
        out={}
        for a,ca in v.items():
            for x,cx in d.get(a,{}).items(): out[x]=out.get(x,Q(0))+ca*cx
        return {x:c for x,c in out.items() if c}
    def mul(v,w):
        out={}
        for a,ca in v.items():
            for b,cb in w.items():
                for x,cx in mul_atom(a,b).items(): out[x]=out.get(x,Q(0))+ca*cb*cx
        return {x:c for x,c in out.items() if c}
    atoms={a:{a:Q(1)} for a in basis}; leibniz=True; associative=True
    for a,b,c in product(basis, repeat=3):
        associative &= mul(mul(atoms[a],atoms[b]),atoms[c]) == mul(atoms[a],mul(atoms[b],atoms[c]))
        lhs=differential(mul(atoms[a],atoms[b])); rhs=mul(differential(atoms[a]),atoms[b])
        second=mul(atoms[a],differential(atoms[b]))
        for x,v in second.items(): rhs[x]=rhs.get(x,Q(0))+((-1)**degree[a])*v
        rhs={x:v for x,v in rhs.items() if v}; leibniz &= lhs==rhs
    pairing=[[mul(atoms[a],atoms[b]).get("w",Q(0)) for b in basis] for a in basis]
    graph={"c":Q(1),"e":Q(-1)}
    return {"associative":associative,"leibniz":leibniz,"pairing_rank":rank(pairing),
            "middle_defect":mul(atoms["c"],atoms["c"]).get("w"),
            "twisted_square":mul(graph,graph).get("w",Q(0))}


def semistable_fixture():
    zero=[[Q(0)]*4 for _ in range(4)]; nl=[row[:] for row in zero]; nr=[row[:] for row in zero]
    nl[0][1]=1; nr[2][3]=1; n=add(nl,nr)
    j=[row[:] for row in zero]
    for a,b in ((0,1),(2,3)): j[a][b]=1; j[b][a]=-1
    return {"NlNr_zero":mm(nl,nr)==zero and mm(nr,nl)==zero,
            "Nl_square":mm(nl,nl)==zero,"Nr_square":mm(nr,nr)==zero,
            "N_square":mm(n,n)==zero,"N_rank":rank(n),
            "infinitesimal_symplectic":add(mm(transpose(n),j),mm(j,n))==zero}


def det_mod2(matrix):
    a=[list(row) for row in matrix]; r=0
    for c in range(3):
        pivot=next((i for i in range(r,3) if a[i][c]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]
        for i in range(3):
            if i!=r and a[i][c]: a[i]=[(x^y) for x,y in zip(a[i],a[r])]
        r+=1
    return r==3


def affine_fixture():
    points=tuple(v for v in product((0,1),repeat=3) if any(v)); lines=points
    incidence={(p,l) for p in points for l in lines if sum(x*y for x,y in zip(p,l))%2==0}
    matrices=[]
    for entries in product((0,1),repeat=9):
        m=[entries[0:3],entries[3:6],entries[6:9]]
        if det_mod2(m): matrices.append(m)
    return {"points":len(points),"lines":len(lines),"flags":len(incidence),
            "point_degrees":sorted({sum((p,l) in incidence for l in lines) for p in points}),
            "GL3":len(matrices)}


def arithmetic_relations(bound=80):
    moduli=(2,3,5,7); multipliers=(1,2,3,5,6); checks=0; failures=0
    for m in multipliers:
        for n in range(1,bound+1):
            checks+=3; failures += (m*n)//m != n
            failures += ((n//m if n%m==0 else None) is not None) != (n%m==0)
            failures += m*n < 1
            for a in multipliers:
                checks+=1; failures += a*(m*n)!=(a*m)*n
            for q in moduli:
                for r in range(q):
                    checks+=2
                    failures += (r*m*n)%q != ((r*m)*n)%q
                    failures += (r*m*n)%q != ((r*m)%q*n)%q
    return {"checks":checks,"failures":failures}


def trees(n):
    if n==1:return ("x",)
    out=[]
    for left in range(1,n):
        for a in trees(left):
            for b in trees(n-left):out.append((a,b))
    return tuple(out)


def rotations(tree):
    out=set()
    if tree=="x":return out
    left,right=tree
    if isinstance(left,tuple):
        a,b=left;out.add((a,(b,right)))
    if isinstance(right,tuple):
        b,c=right;out.add(((left,b),c))
    for x in rotations(left):out.add((x,right))
    for x in rotations(right):out.add((left,x))
    return out


def tree_fixture():
    rows={}
    for n in range(2,6):
        ts=trees(n); edges={frozenset((t,u)) for t in ts for u in rotations(t)}
        rows[n]={"trees":len(ts),"rotation_edges":len(edges)}
    return rows


def compute():
    occurrence={k:occurrence_monoid(k) for k in range(1,6)}
    intervals={e:interval_monoid(e) for e in range(1,6)}
    hodge=hodge_fixture(); semistable=semistable_fixture(); affine=affine_fixture()
    arithmetic=arithmetic_relations(); tree=tree_fixture()
    checks={
        "occurrence_sizes":[occurrence[k]["size"] for k in occurrence]==[6,26,126,626,3126],
        "occurrence_idempotents":[occurrence[k]["idempotents"] for k in occurrence]==[4,10,28,82,244],
        "interval_sizes":[intervals[e] for e in intervals]==[6,15,31,56,92],
        "hodge_CDGA":hodge["associative"] and hodge["leibniz"] and hodge["pairing_rank"]==7,
        "hodge_twist":hodge["middle_defect"]==2 and hodge["twisted_square"]==0,
        "two_node_monodromy":all(semistable.values()),
        "affine_residue":affine=={"points":7,"lines":7,"flags":21,"point_degrees":[3],"GL3":168},
        "arithmetic_relations":arithmetic["checks"]==16800 and arithmetic["failures"]==0,
        "Catalan_rotations":tree=={2:{"trees":1,"rotation_edges":0},3:{"trees":2,"rotation_edges":1},
                                    4:{"trees":5,"rotation_edges":5},5:{"trees":14,"rotation_edges":21}},
    }
    return {"checks":checks,"passed":sum(checks.values()),"failures":[k for k,v in checks.items() if not v],
            "occurrence":occurrence,"intervals":intervals,"hodge":hodge,
            "semistable":semistable,"affine":affine,"arithmetic":arithmetic,"trees":tree,
            "file_reads":0,"project_imports":[],"automatic_promotions":0}


if __name__ == "__main__":
    result=compute();print(json.dumps(result,sort_keys=True,indent=2,default=str))
    raise SystemExit(bool(result["failures"]))
