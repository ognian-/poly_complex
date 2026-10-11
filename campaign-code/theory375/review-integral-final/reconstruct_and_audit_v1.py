"""Fresh reviewer: factorized universal-cover cells, not author imports.

The previous review-integral reconstruction is an input whose findings are
assessed in the written review. This independent program imports neither it
nor any mathematical campaign module.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from pathlib import Path
from math import gcd
import ast, datetime, gzip, hashlib, json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
A = ROOT / 'campaign-code/theory375/integral-history'
V = tuple(product(range(3), repeat=4))
AX = [tuple(combinations(range(4), k)) for k in range(5)]
VI = {v: i for i, v in enumerate(V)}
def load(p):
    b = p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix == '.gz' else b)
def digest(b): return hashlib.sha256(b).hexdigest()
def pin(p):
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=digest(b))
def reduced(a): return {k: v for k, v in a.items() if v}
def address(v, I): return VI[v]*len(AX[len(I)])+AX[len(I)].index(I)

# An axis factor is an integer lift of a vertex or oriented edge. Four-factor
# tensors use global lift coordinates, so seam/deck exponents are recovered
# only at serialization; no author boundary representation is imported.
def derivative(c):
    ans = Counter()
    for (p, I), value in c.items():
        for j, axis in enumerate(I):
            J = I[:j]+I[j+1:]
            upper = list(p); upper[axis] += 1
            ans[tuple(upper), J] += (-1)**j*value
            ans[p, J] -= (-1)**j*value
    return reduced(ans)
def dilate(c, n):
    ans = Counter()
    for (p, I), value in c.items():
        factors = [range(n*x, n*x+n) if i in I else (n*x,)
                   for i, x in enumerate(p)]
        for newp in product(*factors): ans[newp, I] += value
    return reduced(ans)
def serialize(c):
    ans = Counter()
    for (p,I), value in c.items():
        residue = tuple(x % 3 for x in p)
        deck = tuple(x // 3 for x in p)
        ans[address(residue,I), deck] += value
    return sorted([[a,list(e),v] for (a,e),v in ans.items() if v])
def downstairs(c):
    ans = Counter()
    for (p,I), value in c.items():
        ans[address(tuple(x%3 for x in p),I)] += value
    return reduced(ans)
def cell(a,k): return V[a//len(AX[k])], AX[k][a%len(AX[k])]
def lift(c,k): return {cell(a,k): value for a,value in c.items()}
def boundary(a): return downstairs(derivative({(V[a],(0,1,2,3)):1}))
def torus(I):
    return {address(v,I):1 for v in V if all(v[i]==0 for i in range(4) if i not in I)}
periods = [boundary(a) for a in range(81)]+[torus(I) for I in AX[3]]
def readout(j): return [sum(value*j.get(a,0) for a,value in c.items()) for c in periods]

author_power = load(A/'native-signed-semilinear-power-receipt-v1.json.gz')
checks = []
for row in author_power['rows']:
    n = row['n']; signed = 0; compared = 0
    for k in range(5):
        for a, actual in enumerate(row['all_degree_matrices'][k]['columns']):
            p,I = cell(a,k); c = {(p,I):1}
            assert serialize(dilate(c,n)) == actual
            if k:
                assert derivative(dilate(c,n)) == dilate(derivative(c),n)
                signed += 1
            compared += 1
    # New basis description: integer origins in [0,3n)^4. Each image is a
    # block, and distinguished lower corners define the explicit projection.
    blocks = []
    for v in V:
        supp = set(dilate({(v,(0,1,2,3)):1},n))
        assert len(supp) == n**4
        blocks.append(supp)
    assert len(set.union(*blocks)) == sum(map(len,blocks)) == 81*n**4
    assert set.union(*blocks) == {(p,(0,1,2,3)) for p in product(range(3*n), repeat=4)}
    for b,v in zip(blocks,V): assert (tuple(n*x for x in v),(0,1,2,3)) in b
    homology_checked=0
    for h in row['all84_homology_columns']:
        label=ast.literal_eval(h['label'])
        source=boundary(label[1]) if label[0]=='boundary' else torus(tuple(label[1]))
        image=downstairs(dilate(lift(source,3),n))
        assert sorted(image.items())==[tuple(z) for z in h['image']]
        expanded=Counter()
        for lab,mult in h['coordinates']:
            basis=boundary(lab[1]) if lab[0]=='boundary' else torus(tuple(lab[1]))
            for a,value in basis.items():expanded[a]+=value*mult
        assert reduced(expanded)==image
        homology_checked+=1
    assert homology_checked==84
    checks.append(dict(n=n,signed_boundary_squares=signed,serialized_columns=compared,
                       independently_expanded_H3_images=homology_checked,
                       disjoint_target_Rn_basis=81*n**4,cokernel_Rn_rank=81*(n**4-1)))
assert sum(r['signed_boundary_squares'] for r in checks) == 4860
compositions = 0
for k in range(5):
    for v in V:
        for I in AX[k]:
            c = {(v,I):1}
            assert dilate(dilate(c,2),3) == dilate(c,6)
            assert dilate(dilate(c,3),2) == dilate(c,6)
            compositions += 1

koszul = 0
for n in (1,2,3,4,5,7):
    for k in range(5):
        for I in AX[k]:
            fundamental = {cell(a,k):value for a,value in torus(I).items()}
            tiled = Counter()
            for d in product(range(n),repeat=len(I)):
                shift = dict(zip(I,d))
                for (p,J),value in fundamental.items():
                    tiled[tuple(x+3*shift.get(i,0) for i,x in enumerate(p)),J] += value
            assert dilate(fundamental,n) == reduced(tiled)
            koszul += 1
assert all(downstairs(dilate(lift(c,3),3))=={} for c in periods[:81])
assert all(downstairs(dilate(lift(c,3),3))=={a:27*v for a,v in c.items()} for c in periods[81:])

signatures = [tuple(c.get(a,0) for c in periods[:81]) for a in range(324)]
assert len(set(signatures))==324
assert all(sum(x*x for x in s)==2 and s.count(1)==s.count(-1)==1 for s in signatures)
assert any(sum(c.get(a,0)**2 for c in periods) != sum(periods[i].get(0,0)**2 for i in range(85)) for a in range(324))
for a,s in enumerate(signatures):
    plus,minus=s.index(1),s.index(-1)
    assert [b for b,t in enumerate(signatures) if t[plus]==1 and t[minus]==-1]==[a]

# Enumerate the 212 subgroups by canonical reduced-row-echelon F3 bases,
# independent of the author's span-closure subgroup algorithm.
subgroups=set()
for dim in range(5):
    for pivots in combinations(range(4),dim):
        positions=[(r,c) for r,piv in enumerate(pivots) for c in range(piv+1,4) if c not in pivots]
        for free in product(range(3),repeat=len(positions)):
            mat=[[int(c==p) for c in range(4)] for p in pivots]
            for (r,c),x in zip(positions,free): mat[r][c]=x
            H=frozenset(tuple(sum(a*row[c] for a,row in zip(weights,mat))%3 for c in range(4))
                        for weights in product(range(3),repeat=dim))
            subgroups.add(H)
assert len(subgroups)==212
T={g for g in V if g[3]==0}
for H in subgroups:
    K=H&T
    assert len(H)<=3*len(K)
    images={tuple((v[i]+g[i])%3 for i in range(4)) for v in V if v[3]==0 for g in K}
    assert len(images)==27
    assert all(len({tuple((v[i]+g[i])%3 for i in range(4)) for g in K})==len(K) for v in V if v[3]==0)
I=(0,1,2)
def attain(k):
    h=gcd(27,k); d={1:0,3:1,9:2,27:3}[h]
    return {address(v,I):k//h for v in V if all(v[i]==2 for i in range(d,3)) and k}
def translated(j,g):
    ans={}
    for a,value in j.items():
        v,J=cell(a,3)
        ans[address(tuple((v[i]+g[i])%3 for i in range(4)),J)]=value
    return ans
def orbit(j): return {tuple(sorted(translated(j,g).items())) for g in V}
for k in range(-108,109):
    j=attain(k)
    assert readout(j)==[0]*81+[k,0,0,0]
    assert len(orbit(j))==27//gcd(27,k)
unit=attain(1); unit_atoms=[dict(x) for x in orbit(unit)]
def pull(j,n):
    ans={}
    for a in range(324):
        c=downstairs(dilate({cell(a,3):1},n))
        value=sum(v*j.get(b,0) for b,v in c.items())
        if value:ans[a]=value
    return ans
choice=[]
for n in (1,2,3,4,5,6,7,9):
    outputs=[pull(j,n) for j in unit_atoms]
    unique={tuple(sorted(j.items())) for j in outputs}
    assert len(unique)==(1 if n%3==0 else 27)
    assert all(readout(j)==[0]*81+[n**3,0,0,0] for j in outputs)
    if n%3==0:assert outputs[0]=={address(v,I):(n//3)**3 for v in V}
    choice.append(dict(n=n,output_atoms=len(unique),compact_period=n**3,fibre_cardinality=27//len(unique)))

result=dict(schema='Theory375FreshIntegralFactorizedReconstruction-v1',status='PASS',
    utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),implementation='Four integer-lift axis factors; no author/prior-review imports',
    author_comparison_input=pin(A/'native-signed-semilinear-power-receipt-v1.json.gz'),
    samples=checks,composition_squares_each_order=compositions,exact_Koszul_squares=koszul,
    puncture_extreme_signatures=324,puncture_column_norm_squared=2,full85_norms_equal=False,
    independent_RREF_subgroups=212,attainer_integer_profiles=217,scalar_choice=choice,
    mathematical_authority='Finite exact reconstruction supplements the separately written all-n, all-k arguments; no automatic promotion',
    native_ports=0,automatic_promotions=0)
(OUT/'independent-mathematics-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ('status','composition_squares_each_order','exact_Koszul_squares','independent_RREF_subgroups','attainer_integer_profiles')}))
