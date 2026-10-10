"""Independently build actual coefficient-changing power columns and top ranks."""
from pathlib import Path
from hashlib import sha256
from itertools import product,combinations
from collections import Counter
from fractions import Fraction
import json

O=Path(__file__).resolve().parent;R=O.parents[3]
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def clean(x):return {k:v for k,v in x.items() if v}
def cells(d):return [(v,I) for v in product(range(3),repeat=4) for I in combinations(range(4),d)]
def boundary(c,sign):
    v,I=c; out=Counter()
    for j,a in enumerate(I):
        J=I[:j]+I[j+1:];w=list(v);w[a]=(w[a]+1)%3
        seam=sign if a==0 and v[a]==2 else 1
        out[(tuple(w),J)]+=(-1)**j*seam
        out[(v,J)]-=(-1)**j
    return clean(out)
def linear(F,x):
    out=Counter()
    for c,n in x.items():
        for b,k in F(c).items():out[b]+=n*k
    return clean(out)
def column(m,c):
    v,I=c;out=Counter()
    for k in product(range(m),repeat=len(I)):
        offset=dict(zip(I,k));u=tuple(m*v[a]+offset.get(a,0) for a in range(4))
        w=tuple(x%3 for x in u)
        out[(w,I)]+=(-1)**(u[0]//3)
    return clean(out)
def coordinate(I):
    out={}
    for k in product(range(3),repeat=len(I)):
        a=dict(zip(I,k));out[(tuple(a.get(j,0) for j in range(4)),I)]=1
    return out
def rank(columns):
    pivots={}
    for x in columns:
        x={k:Fraction(v) for k,v in x.items() if v}
        while x:
            k=min(x)
            if k not in pivots:
                a=x[k];pivots[k]={j:v/a for j,v in x.items()};break
            a=x[k]
            for j,b in pivots[k].items():
                z=x.get(j,0)-a*b
                if z:x[j]=z
                else:x.pop(j,None)
    return len(pivots)
def det3(A):
    return A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])-A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])+A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0])
def Sm(m):
    A=[[0]*3 for _ in range(3)]
    for v in range(3):
        for k in range(m):
            u=m*v+k;A[u%3][v]+=(-1)**(u//3)
    return A
assert json.loads((O/'signed-power-rank-goals-v1.json').read_text())['before_code']
rows=[];squares=0
for m in [1,2,3,4,5,6]:
    sign=(-1)**m
    F=lambda c:column(m,c)
    for d in range(4):
        for c in cells(d):
            assert linear(lambda x:boundary(x,-1),F(c))==linear(F,boundary(c,sign))
            squares+=1
    # The signed full-torus d4 is injective rationally; its boundaries span
    # H3(X;rho) with index2. Ordinary boundaries omit root79 and add4 tori.
    ambient=[boundary(c,sign) for c in cells(4)]
    assert all(linear(lambda c:boundary(c,sign),b)=={} for b in ambient)
    source_cycles=ambient if m%2 else [b for j,b in enumerate(ambient) if j!=79]+[coordinate(I) for I in combinations(range(4),3)]
    images=[linear(F,x) for x in source_cycles]
    assert all(linear(lambda c:boundary(c,-1),b)=={} for b in images)
    ambient_rank=rank([linear(F,x) for x in ambient])
    actual_rank=rank(images)
    expected=(81 if m%2 else 55) if m%3 else 1
    assert actual_rank==expected
    if not m%2:
        coordinate_images=[linear(F,coordinate(I)) for I in combinations(range(4),3)]
        assert all(not x for I,x in zip(combinations(range(4),3),coordinate_images) if 0 in I)
        assert ambient_rank==(0 if m%3==0 else 54)
        assert actual_rank==ambient_rank+1
    rows.append(dict(power=m,domain_character_axis0=sign,target_character_axis0=-1,
        actual_chain_squares=1215,actual_top_source_cycle_count=len(source_cycles),
        ambient_boundary_image_rank=ambient_rank,top_homology_map_rational_rank=actual_rank,
        reversed_top_cohomology_pullback_rational_rank=actual_rank,
        signed_interval_matrix=Sm(m),signed_interval_determinant=det3(Sm(m)),
        all_full_top_image_columns=[dict(source_cycle_index=j,terms=[dict(vertex=list(c[0]),axes=list(c[1]),coefficient=n) for c,n in sorted(x.items())]) for j,x in enumerate(images)]))
    print('power',m,'rank',actual_rank,'ambient',ambient_rank,flush=True)
for m in range(1,31):assert Sm(m+6)==Sm(m)
for residue in [2,4]:
    A=Sm(residue);assert all(sum(A[i][j] for j in range(3))==0 for i in range(3))
    ell=[1,-1,1];assert all(sum(ell[i]*A[i][j] for i in range(3))==0 for j in range(3))
    assert sum(ell)==1
r=dict(schema='Theory368ActualSignedPowerRank-v1',status='PASS',automatic_promotions=0,
    code=pin(Path(__file__)),goal=pin(O/'signed-power-rank-goals-v1.json'),
    actual_chain_squares=squares,rows=rows,
    authority='Exact rational rank of full actual integer original-cell images for m1..6; written argument separately establishes all-m rank and integral determinant where claimed.',
    original_four_cells_attached=False,native_checker_calls=0,broader_parent_closed=False)
with (O/'signed-power-rank-receipt-v1.json').open('x') as f:json.dump(r,f,indent=2,sort_keys=True);f.write('\n')
print('PASS',squares,'actual signed coefficient-changing chain squares')
