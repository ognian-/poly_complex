"""Exact integer cellular checks independent of the quotient-lattice proof.

Run with campaign-code/theory361/run-python.sh. Smith equations are built from
actual oriented grid cells, with no use of the proposed mL criterion to solve.
"""
from pathlib import Path
from itertools import product
from functools import reduce
from math import gcd
import hashlib
import json
import time
from sage.all import ZZ, matrix, vector

R = Path(__file__).resolve().parents[3]
OUT = R / 'campaign-code/theory376/root/general-grid-cellular-controls-v1.json'
def pin(path):
    b = (R / path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def add(a, b, n):
    return tuple((x+y) % n for x, y in zip(a, b))
def generated(n, generators):
    h = {(0, 0, 0, 0)}
    for g in generators:
        h = {add(a, tuple(j*x for x in g), n) for a in h for j in range(n)}
    return frozenset(h)
def subgroups_prime(n):
    elems = list(product(range(n), repeat=4))
    zero = frozenset({(0, 0, 0, 0)})
    seen, todo = {zero}, [zero]
    while todo:
        h = todo.pop()
        for g in elems:
            if g in h:
                continue
            k = frozenset(add(a, tuple(j*x for x in g), n) for a in h for j in range(n))
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return sorted(seen, key=lambda h: (len(h), sorted(h)))
def cellular_problem(n, h):
    vertices = list(product(range(n), repeat=4))
    representative = {}
    for v in vertices:
        if v in representative:
            continue
        orb = {add(v, t, n) for t in h}
        rep = min(orb)
        for w in orb:
            representative[w] = rep
    reps = sorted(set(representative.values()))
    ri = {v: i for i, v in enumerate(reps)}
    columns = [(i, rep) for i in range(4) for rep in reps]
    ci = {c: j for j, c in enumerate(columns)}
    a = matrix(ZZ, len(reps)+4, len(columns))
    for row, v in enumerate(reps):
        for i in range(4):
            w = list(v)
            w[i] = (w[i]+1) % n
            a[row, ci[i, representative[tuple(w)]]] += (-1)**i
            a[row, ci[i, representative[v]]] -= (-1)**i
    for i in range(4):
        for v in vertices:
            if v[i] == 0:
                a[len(reps)+i, ci[i, representative[v]]] += 1
    d, u, vmat = a.smith_form()
    assert u*a*vmat == d and abs(u.det()) == 1 and abs(vmat.det()) == 1
    rank = d.rank()
    def solve(k, reconstruct=False):
        b = vector(ZZ, [0]*len(reps) + [(-1)**i*k[i] for i in range(4)])
        ub = u*b
        feasible = all(ub[i] % d[i,i] == 0 for i in range(rank)) and all(x == 0 for x in ub[rank:])
        if not feasible or not reconstruct:
            return feasible, None
        y = vector(ZZ, len(columns))
        for i in range(rank):
            y[i] = ub[i] // d[i,i]
        sol = vmat*y
        assert a*sol == b
        atom = {(i, w): int(sol[ci[i, representative[w]]]) for i in range(4) for w in vertices}
        # Check EVERY four-cell, not just the quotient representatives used to solve.
        charges = []
        for w in vertices:
            charge = 0
            for i in range(4):
                z = list(w); z[i] = (z[i]+1) % n
                charge += (-1)**i*(atom[i,tuple(z)]-atom[i,w])
            charges.append(charge)
        assert not any(charges)
        periods = [sum(atom[i,w] for w in vertices if w[i] == 0) for i in range(4)]
        assert periods == [(-1)**i*k[i] for i in range(4)]
        stabilizer = [g for g in vertices if all(atom[i,add(w,g,n)] == atom[i,w] for i,w in atom)]
        return feasible, dict(oriented_periods=periods, all_top_cell_charges_zero=True,
            exact_stabilizer=[list(g) for g in stabilizer], orbit_size=n**4//len(stabilizer),
            full_atom_nonzero=[dict(omit=i, vertex=list(w), value=x) for (i,w),x in atom.items() if x],
            smith_rank=int(rank), quotient_equations=a.nrows(), invariant_variables=a.ncols())
    return solve

started = time.monotonic()
assert not OUT.exists()
vectors = [(0,0,0,0), (1,0,0,0), (1,1,0,0), (1,-1,2,0),
    (2,2,0,0), (3,0,0,0), (3,3,0,0), (3,6,-3,0),
    (9,0,0,0), (9,9,18,0), (27,0,0,0), (27,54,-27,81),
    (4,2,0,0), (6,6,0,0), (8,8,0,0), (12,-12,24,0)]
families = []
for n, expected_count in [(2,67),(3,212)]:
    groups = subgroups_prime(n)
    assert len(groups) == expected_count
    rows = []
    maxima = {k: 0 for k in vectors}
    for h in groups:
        solve = cellular_problem(n,h)
        results = []
        m = len(h)
        for k in vectors:
            feasible, _ = solve(k)
            lattice_predicate = all((n*x) % m == 0 for x in k) and tuple(n*x//m % n for x in k) in h
            assert feasible == lattice_predicate
            if feasible:
                maxima[k] = max(maxima[k],m)
            results.append(feasible)
        rows.append(dict(subgroup=[list(x) for x in sorted(h)],order=m,cellular_feasible=results))
    summary = []
    for k in vectors:
        c = reduce(gcd,k,0)
        wanted = n*gcd(n**3,c)
        assert maxima[k] == wanted
        summary.append(dict(k=list(k),max_cellular_stabilizer=maxima[k],minimum_orbit=n**4//wanted))
    families.append(dict(N=n,subgroups=len(groups),vectors=[list(k) for k in vectors],rows=rows,sharp_profiles=summary))
    print('All exact cellular subgroup checks passed for N',n,flush=True)

pilots = []
for n, k, gens in [
    (3,(1,1,0,0),[(1,1,0,0)]),
    (3,(3,6,-3,0),[(1,2,2,0),(0,0,0,1)]),
    (4,(2,2,0,0),[(1,1,0,0),(0,0,2,0)]),
    (6,(4,2,0,0),[(2,1,0,0),(0,0,3,0)]),
]:
    h = generated(n,gens)
    c = reduce(gcd,k,0)
    assert len(h) == n*gcd(n**3,c)
    okay, atom = cellular_problem(n,h)(k,True)
    assert okay and len(atom['exact_stabilizer']) == len(h)
    pilots.append(dict(N=n,k=list(k),generators=[list(g) for g in gens],subgroup_order=len(h),atom=atom))
    print('Reconstructed exact integer cellular atom',n,k,flush=True)

payload = dict(schema='Theory376GeneralGridIndependentCellularControls-v1',status='PASS',
    code=pin(str(Path(__file__).relative_to(R))),
    proof=pin('campaign-code/theory376/root/general-grid-entropy-proof-v1.md'),
    actual_checks=279*len(vectors), complete_subgroups_for_N2_N3=True,
    coefficient='Z; exact Smith transforms, no floating point',
    finite_computations_do_not_prove_general_N=True,
    families=families, native_integer_atoms=pilots,
    elapsed_seconds=time.monotonic()-started, automatic_promotions=0,
    formal_proof_claimed=False, native_search_ports=0)
b=(json.dumps(payload,sort_keys=True,separators=(',',':'))+'\n').encode()
OUT.open('xb').write(b)
print(json.dumps(dict(status='PASS',bytes=len(b),sha256=hashlib.sha256(b).hexdigest())))
