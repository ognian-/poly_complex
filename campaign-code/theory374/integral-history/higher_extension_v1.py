"""Actual Laurent subdivision comparison and native equivariant cochain witness."""
from pathlib import Path
from itertools import product, combinations
from collections import defaultdict
from fractions import Fraction as Q
import sys,json,hashlib,datetime
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
import theory348_integral as C, theory349_integral as P
Z=(0,0,0,0)
def clean(d): return {a:n for a,n in d.items() if n}
def add(*xs):
    d=defaultdict(int)
    for x,scale in xs:
        for k,v in x.items(): d[k]+=v*scale
    return clean(d)
def shift(e,f): return tuple(a+b for a,b in zip(e,f))
def dc(k,address):
    v,I=C.decode_cell(k,address,C.COMPLETED); d=defaultdict(int)
    for j,a in enumerate(I):
        J=I[:j]+I[j+1:];w=tuple((x+int(b==a))%3 for b,x in enumerate(v));e=tuple(int(b==a and v[a]==2) for b in range(4))
        d[C.cell_address(w,J,C.COMPLETED),e]+=(-1)**j
        d[C.cell_address(v,J,C.COMPLETED),Z]-=(-1)**j
    return clean(d)
def differential(k,x):
    d=defaultdict(int)
    for (a,e),n in x.items():
        for (b,f),m in dc(k,a).items(): d[b,shift(e,f)]+=n*m
    return clean(d)
def dk(I):
    d=defaultdict(int)
    for j,a in enumerate(I):
        J=I[:j]+I[j+1:];e=tuple(int(b==a) for b in range(4));d[J,e]+=(-1)**j;d[J,Z]-=(-1)**j
    return clean(d)
def subdivision(I):
    return {(C.cell_address(tuple(dict(zip(I,vs)).get(i,0) for i in range(4)),I,C.COMPLETED),Z):1 for vs in product(range(3),repeat=len(I))}
def qmap(x):
    d=defaultdict(int)
    for (I,e),n in x.items():
        for (a,f),m in subdivision(I).items(): d[a,shift(e,f)]+=n*m
    return clean(d)
def pmap(k,x):
    d=defaultdict(int)
    for (a,e),n in x.items():
        v,I=C.decode_cell(k,a,C.COMPLETED)
        if all(v[i]==2 for i in I):d[I,e]+=n
    return clean(d)
def kdiff(x):
    d=defaultdict(int)
    for (I,e),n in x.items():
        for (J,f),m in dk(I).items():d[J,shift(e,f)]+=n*m
    return clean(d)
def enc(x): return [[a,list(e),int(n)] for (a,e),n in sorted(x.items())]
qrows=[]; qchecks=0; pchecks=0; pqs=0
for k in range(5):
    for I in C.AXIS_SETS[k]:
        q=subdivision(I)
        assert pmap(k,q)=={(I,Z):1};pqs+=1
        if k:assert differential(k,q)==qmap(dk(I));qchecks+=1
        qrows.append(dict(degree=k,axes=I,terms=enc(q),full_basepoint=(0,0,0,0),whisker_convention='For an origin v, traverse v0 then v1 then v2 then v3 positive grid edges from the lifted origin; no fundamental-domain wrap. Full translated cubes use explicit deck exponent. Increasing axes orient every cube.'))
    if k:
        for a in range(C.CELL_COUNTS[k]):
            assert pmap(k-1,dc(k,a))==kdiff(pmap(k,{(a,Z):1}));pchecks+=1
allones=subdivision((0,1,2,3));assert len(allones)==81
seams=differential(4,allones);aug=defaultdict(int)
for (a,e),n in seams.items():aug[a]+=n
assert not clean(aug) and len(seams)==216
I=C.AXIS_SETS[3][0]
f={C.cell_address(v,I):Q(1,27) for v in C.VERTICES}
J={C.cell_address(v,I):1 for v in C.VERTICES if all(v[i]==2 for i in I)}
cycles=[C.boundary(4,{a:1},C.COMPLETED)for a in range(81)]+[C.coordinate_inclusion(3,{K:1})for K in C.AXIS_SETS[3]]
expected=[0]*81+[1,0,0,0]
assert [C.evaluate(f,c)for c in cycles]==expected
assert [C.evaluate(J,c)for c in cycles]==expected
h=P.arithmetic_dual_contraction(3,C.add((f,1),(J,-1)))
assert P.arithmetic_delta(2,h)==C.add((f,1),(J,-1))
def translate(k,c,g):
    d={}
    for a,n in c.items():
        v,I=C.decode_cell(k,a);w=tuple((v[i]+g[i])%3 for i in range(4));d[C.cell_address(w,I)]=n
    return d
orbit=[];mean=defaultdict(Q)
for g in C.VERTICES:
    jg=translate(3,J,g);hg=translate(2,h,g)
    assert translate(3,f,g)==f
    assert P.arithmetic_delta(2,hg)==C.add((f,1),(jg,-1))
    assert [C.evaluate(jg,c)for c in cycles]==expected
    for a,n in jg.items():mean[a]+=Q(n,81)
    orbit.append(dict(translation=g,integral_J=C.encode(jg),primitive=C.encode(hg)))
assert clean(mean)==f
out=dict(schema='Theory374SignedLaurentFirstExtensionAndIntegralCochain-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',q0_through_q4=qrows,q_chain_squares=qchecks,p_chain_squares=pchecks,pq_identity_squares=pqs,ambient_C4_is_resolution_only=True,retained_C4_attached=False,extension=dict(module='M=Z[Z4]^81 identified with im d4 by the inherited injective full deck boundary',sequence='0 -> M -> C3 -> C2 -> C1 -> C0 -> Z -> 0',representative_C4=enc(allones),Ext4='M / ((t0-1)M+(t1-1)M+(t2-1)M+(t3-1)M) = Z^81',coinvariant_representative=[1]*81,nonzero=True,primitive=True,orientation='Increasing0,1,2,3; Yoneda comparison cocycle convention d4 q4=q3 dK4',first_Postnikov_identification='Written obstruction-theory comparison required separately; chain extension is independently checked.'),allones_zero_downstairs_periods_nonzero_Laurent_seams=enc(seams),cochain=dict(axis_family=I,invariant_rational_f=C.encode(f),all85_periods=expected,integral_J=C.encode(J),full486_primitive=C.encode(h),all324_equations_verified=True,orbit=orbit,orbit_count=81,distinct_J_count=len({json.dumps(x['integral_J']) for x in orbit}),average_equals_f=True,cochain_denominator=27,homology_projector_denominator=3,exact_optimal_radius=0,obstruction_scope='No deterministic G81-equivariant period-preserving integer cochain section on this invariant f. Therefore no such exact optimal-radius0 selector. Arbitrary bounded residual selectors are not excluded.',invariant_integer_compact_image='27Z^4',randomized_scope='Uniform translated orbit at this input only; preserves all native periods atomwise and f in expectation; no original state/CP/native service claimed.'),automatic_promotions=0,native_ports=0,full_parent_closed=False)
p=O/'higher-extension-and-integral-selector-receipt-v1.json';p.write_text(json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps(dict(status='PASS',q_squares=qchecks,p_squares=pchecks,pq=pqs,Ext4_vector='all81ones',Laurent_seams=len(seams),f_periods=expected[-4:],J_faces=len(J),primitive_faces=len(h),orbit=81,distinct_J=out['cochain']['distinct_J_count'],radius=0)))
