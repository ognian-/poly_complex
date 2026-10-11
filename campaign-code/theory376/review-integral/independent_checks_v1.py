"""Fresh review checks. No imports from author/root constructors or old campaigns."""
from pathlib import Path
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as Q
from math import prod, gcd
import hashlib, json, gzip

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
V = list(product(range(3), repeat=4))
AX = [I for d in range(5) for I in combinations(range(4), d)]

def pin(p):
    p = Path(p); p = p if p.is_absolute() else ROOT/p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),
                bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def read(p):
    b=(ROOT/p).read_bytes()
    return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)

def clean(c):
    return {k:v for k,v in c.items() if v}

def shift(v,i,t=1):
    z=list(v);z[i]+=t;return tuple(z)

def bd_cell(cell):
    v,I=cell;c=Counter()
    for q,i in enumerate(I):
        J=I[:q]+I[q+1:]
        c[(shift(v,i),J)]+=(-1)**q;c[(v,J)]-=(-1)**q
    return clean(c)

def linear(chain,fn):
    c=Counter()
    for x,a in chain.items():
        for y,b in fn(x).items():c[y]+=a*b
    return clean(c)

def affine(spec,x):
    m,s,b=spec;y=list(b)
    for i in range(4):y[s[i]]+=m[i]*x[i]
    return tuple(y)

def map_cell(spec,cell,hostile=None):
    # Work on the infinite grid, so no Laurent seam/floor code is copied.
    v,I=cell;m,s,b=spec;y=affine(spec,v);J=tuple(sorted(s[i] for i in I))
    parity=sum(s[i]>s[j] for i,j in combinations(I,2))
    sign=(-1)**parity*prod(1 if m[i]>0 else -1 for i in I)
    if hostile=='permutation':sign=prod(1 if m[i]>0 else -1 for i in I)
    ranges=[]
    for j in range(4):
        if j not in J:ranges.append([y[j]]);continue
        i=s.index(j)
        low=y[j]+min(0,m[i]) if hostile!='shift' else y[j]
        ranges.append(range(low,low+abs(m[i])))
    return {(w,J):sign for w in product(*ranges)}

def compose(a,b):
    ma,sa,ba=a;mb,sb,bb=b
    return (tuple(ma[i]*mb[sa[i]] for i in range(4)),
            tuple(sb[sa[i]] for i in range(4)),affine(b,ba))

specs=[((-2,1,-3,2),(3,1,0,2),(-5,4,8,-2)),
       ((1,-2,1,3),(2,0,3,1),(7,-4,2,-1)),
       ((-1,1,2,1),(1,0,2,3),(0,0,0,0))]
native=[]
for spec in specs:
    tested=0
    for v in V:
        for I in AX[1:]:
            x=(v,I)
            assert linear(map_cell(spec,x),bd_cell)==linear(bd_cell(x),lambda c:map_cell(spec,c))
            tested+=1
    m,s,b=spec;D=prod(map(abs,m));period=[0]*4
    for i in range(4):period[s[i]]=3*abs(m[i])
    block_positions=[]
    for v in V:
        image=map_cell(spec,(v,(0,1,2,3)))
        positions={tuple(w[i]%period[i] for i in range(4)) for w,J in image}
        assert len(positions)==D
        block_positions.append(positions)
    assert len(set.union(*block_positions))==81*D
    assert sum(map(len,block_positions))==81*D
    coeffs={a for v in V for a in map_cell(spec,(v,(0,1,2,3))).values()}
    assert len(coeffs)==1 and coeffs.issubset({-1,1})
    # Exact deck substitution after decoding the infinite-grid result.
    semilinear=0
    u=(2,-1,0,3);Au=affine((m,s,(0,0,0,0)),u)
    for I in AX:
        x=V[34]
        lhs=map_cell(spec,(tuple(x[i]+3*u[i] for i in range(4)),I))
        rhs={(tuple(w[i]+3*Au[i] for i in range(4)),J):a for (w,J),a in map_cell(spec,(x,I)).items()}
        assert lhs==rhs;semilinear+=1
    native.append(dict(spec=spec,boundary_squares=tested,deck_substitution_squares=semilinear,
        source_blocks=81,positions_per_block=D,disjoint_target_positions=81*D,
        signed_extension_coefficient=next(iter(coeffs)),primitive_extension=True,
        split_cokernel_rank=81*(D-1)))

composition=0
for v in V:
    for I in AX:
        x=(v,I)
        assert linear(map_cell(specs[0],x),lambda c:map_cell(specs[1],c))==map_cell(compose(specs[0],specs[1]),x)
        composition+=1
hostiles=[]
for bad in ['shift','permutation']:
    witness=None
    for v in V:
        for I in AX[1:]:
            x=(v,I)
            if linear(map_cell(specs[0],x,bad),bd_cell)!=linear(bd_cell(x),lambda c:map_cell(specs[0],c,bad)):
                witness=dict(vertex=v,axes=I);break
        if witness:break
    assert witness;hostiles.append(dict(omission=bad,witness=witness))

translation_checks=0
for i in range(4):
    b=tuple(int(j==i) for j in range(4));spec=((1,)*4,tuple(range(4)),b)
    for v in V:
        for I in AX:
            c={(v,I):1}
            for _ in range(3):c=linear(c,lambda x:map_cell(spec,x))
            assert c=={(shift(v,i,3),I):1};translation_checks+=1

def torus(v):return tuple(x%3 for x in v)
def coboundary(atom,v,I):
    return sum(a*atom.get((torus(w),J),0) for (w,J),a in bd_cell((v,I)).items())

anisotropic=[]
for m in [(-4,6,1,2),(9,-2,1,-1),(27,1,-4,2),(-3,3,1,1),(2,-2,2,1)]:
    spec=(m,tuple(range(4)),(-4,2,5,-1));outputs=[]
    for label in product(range(3),repeat=3):
        atom={}
        for v in V:
            for I in combinations(range(4),3):
                atom[(v,I)]=sum(a for (w,J),a in map_cell(spec,(v,I)).items()
                    if J==(0,1,2) and tuple(t%3 for t in w[:3])==label)
        assert not any(coboundary(atom,v,(0,1,2,3)) for v in V)
        periods=[sum(atom[(v,I)] for v in V if all(v[j]==0 for j in range(4) if j not in I))
                 for I in combinations(range(4),3)]
        assert periods==[prod(m[:3]),0,0,0]
        outputs.append(tuple(atom.values()))
    counts=Counter(outputs);r=sum(x%3!=0 for x in m[:3])
    assert len(counts)==3**r and set(counts.values())=={3**(3-r)}
    # Source translations permute the actual output set (all 324 coefficients).
    keys=list(atom)
    for out in counts:
        a=dict(zip(keys,out))
        for j in range(4):
            translated=tuple(a[(torus(shift(v,j)),I)] for v,I in keys)
            assert translated in counts
    anisotropic.append(dict(m=m,atoms=27,coefficients_per_atom=324,puncture_checks=27*81,
        period_checks=27*4,outputs=len(counts),labels_per_output=3**(3-r),
        output_period=prod(m[:3]),ray_minimum_orbit=27//gcd(27,prod(m[:3]))))

degree2=[]
for support in [[(0,1)],[(0,1),(2,3)]]:
    atom={(v,I):int(I in support and all(v[j]==0 for j in I))
          for v in V for I in combinations(range(4),2)}
    assert len(atom)==486
    charges=[coboundary(atom,v,I) for v in V for I in combinations(range(4),3)]
    assert len(charges)==324 and not any(charges)
    periods=[sum(a for (v,J),a in atom.items() if J==I and all(v[j]==0 for j in range(4) if j not in I))
             for I in combinations(range(4),2)]
    stabilizer=[u for u in V if all(a==atom[(tuple((v[i]+u[i])%3 for i in range(4)),I)] for (v,I),a in atom.items())]
    degree2.append(dict(support=support,periods=periods,coefficient_count=486,
        coboundaries_checked=324,stabilizer=stabilizer,orbit=81//len(stabilizer)))
assert [r['orbit'] for r in degree2]==[9,81]

radial=[]
for rank in range(4):
    rows=[([2,1,-1,3] if rank>0 else [0]*4),
          ([1,3,2,-2] if rank>1 else [0]*4),
          ([-1,0,1,2] if rank>2 else [0]*4)]
    A=rows+[[rows[0][j]+2*rows[1][j]-3*rows[2][j] for j in range(4)]]
    k=(-1,-2,3,1);alpha=Q(sum(k)+1,6);c=(alpha/k[0],Q(0),Q(0),Q(0))
    assert all(sum(k[i]*A[i][j] for i in range(4))==0 for j in range(4))
    separations=[(sum(k[i]*c[i] for i in range(4))-sum(Q(k[i]*(2*v[i]+1),6) for i in range(4)))%1 for v in V]
    assert all(separations)
    tested=0
    for x in product([Q(0),Q(2,7),Q(4,9)],repeat=4):
        y=tuple((sum(A[i][j]*x[j] for j in range(4))+c[i])%1 for i in range(4))
        p=tuple(Q((3*z).__floor__(),3)+Q(1,6) for z in y)
        delta=tuple(y[i]-p[i] for i in range(4));norm=max(map(abs,delta));assert norm
        image=tuple(p[i]+delta[i]/(6*norm) for i in range(4))
        assert any((3*z).denominator==1 for z in image)
        for t in [Q(0),Q(1,3),Q(1)]:
            hom=tuple(p[i]+(1-t+t/(6*norm))*delta[i] for i in range(4))
            assert Q(0)<max(abs(hom[i]-p[i]) for i in range(4))<=Q(1,6)
        tested+=1
    radial.append(dict(rank=rank,A=A,k=k,c=list(map(str,c)),punctures_checked=81,
        rational_points=tested,homotopy_times_per_point=3))

payload=dict(schema='Theory376IndependentIntegralReviewExactChecks-v1',status='PASS',
    code=pin(__file__),native=native,composition_squares=composition,hostiles=hostiles,
    translation_cubes=translation_checks,anisotropic=anisotropic,degree_two=degree2,
    prescribed_matrix_radial=radial,automatic_promotions=0,formal_proof_claimed=False,
    bounded_checks_do_not_replace_general_proofs=True)
(OUT/'independent-checks-v1.json').write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps(dict(status='PASS',boundary_squares=sum(r['boundary_squares'] for r in native),
    composition_squares=composition,translation_cubes=translation_checks,
    anisotropic_atoms=27*len(anisotropic),degree_two_orbits=[9,81],radial_samples=324)))
