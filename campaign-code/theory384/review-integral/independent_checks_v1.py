"""Independent receiver calculations; writes only this review directory."""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from collections import Counter
from math import gcd, ceil, floor
import sys, json, gzip, hashlib, runpy, time
from sage.all import matrix, vector, ZZ, QQ

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
SRC = OUT.parent / 'integral-history'
sys.path.insert(0, 'apoly')
import theory348_integral as C
import theory349_integral as D

def load(path):
    p = Path(path)
    return json.loads(gzip.open(p, 'rt').read() if p.suffix == '.gz' else p.read_text())

def dec_sparse(z):
    return {int(i): F(q) for i, q in z if F(q)}

def save(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, default=str) + '\n')

def pin(path):
    p = Path(path); b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

start = time.monotonic()
seal = load(SRC / 'primary-seal-v1.json')
for ref in seal['artifacts']:
    assert pin(ref['path']) == ref, ref['path']
print('seal', len(seal['artifacts']), flush=True)

# All stored Work2 vertices, using the literal original boundary cycles.
cycles = [C.boundary(4, {j: 1}, C.COMPLETED) for j in range(81)]
cycles += [C.coordinate_inclusion(3, {I: 1}) for I in C.AXIS_SETS[3]]
sections = C.top_dual(C.DEFAULT_ROOT)
harm = C.add(*[({C.cell_address(v, I): q / 27 for v in C.VERTICES}, 1)
    for I, q in zip(C.AXIS_SETS[3], [F(1,9), F(-1,10), F(1,11), F(-1,12)])])

def cochain(a,b):
    return C.add((harm,1), (sections['boundary',0],-a),
        (sections['boundary',1],-b), (sections['boundary',40],a),
        (sections['boundary',41],b))

off = load(SRC / 'work2-offdiagonal-v1.json.gz')
ch = load(SRC / 'work2-chambers-v1.json.gz')
anis = [F(1) + F(j % 3, 4) for j in range(324)]
wr = []
for r in off['offdiagonal']:
    wr.append((r, F(r['a']), F(r['b']), [F(1)]*324))
for r in off['weighted_vertices'] + load(SRC / 'work2-weighted-newsector-v1.json.gz'):
    wr.append((r, F(r['t']), F(r['t']), anis))
for r in ch['rows']:
    wr.append((r, F(r['a']), F(r['b']), anis if r['weights']=='anisotropic' else [F(1)]*324))

for r,a,b,w in wr:
    f = cochain(a,b); n = r['integer_periods']; z = dec_sparse(r['residual'])
    assert len(n)==85 and sum(n[:81])==0
    rhs = [F(C.evaluate(f,c))-v for c,v in zip(cycles,n)]
    assert [C.evaluate(z,c) for c in cycles] == rhs
    radius = max(abs(z.get(j,0))/w[j] for j in range(324))
    assert radius == F(r['radius'])
    y = list(map(F, r['dual']))
    dualchain = C.add(*[(c,v) for c,v in zip(cycles,y) if v])
    assert sum(abs(v)*w[j] for j,v in dualchain.items()) <= 1
    assert sum(u*v for u,v in zip(y,rhs)) == radius
    if 'J' in r:
        j,h = dec_sparse(r['J']), dec_sparse(r['primitive'])
        assert all(v.denominator==1 for v in j.values())
        assert [C.evaluate(j,c) for c in cycles] == n
        assert D.arithmetic_delta(2,h) == C.add((f,1),(j,-1),(z,-1))
assert {sum(abs(v) for v in c.values()) for c in cycles[:81]} == {8}
assert sum(abs(v) for v in C.add((cycles[0],1),(cycles[1],1)).values()) == 14
starweights = [sum(abs(v)*anis[j] for j,v in c.items()) for c in cycles[:81]]
adj = sum(abs(v)*anis[j] for j,v in C.add((cycles[40],1),(cycles[41],1)).items())
assert max(starweights)==F(41,4) and adj==F(69,4)
assert F(8,69)*F(69,151)==F(4,41)*(1-F(69,151))==F(8,151)
for name, sign in [('zero_triangle',-1),('changed_sector_triangle',1)]:
    for aa,bb in ch[name]:
        a,b=F(aa),F(bb)
        assert 0<=b<=a<=F(1,2) and sign*(11*a+4*b-7)>=0
# New interior rational points obtained from independent affine interpolation.
interiors=[]
for name, sector in [('zero_triangle',[0]*85),('changed_sector_triangle',[(-1 if j==0 else 1 if j==40 else -1 if j>=81 else 0) for j in range(85)])]:
    picked=[]
    for aa,bb in ch[name]:
        a,b=F(aa),F(bb)
        picked.append(next(r for r,x,y,w in wr if x==a and y==b and r['integer_periods']==sector and w==[F(1)]*324))
    bary=[F(1,7),F(2,7),F(4,7)]
    a=sum(t*F(r['a']) for t,r in zip(bary,picked)); b=sum(t*F(r['b']) for t,r in zip(bary,picked))
    z=C.add(*[(dec_sparse(r['residual']),t) for t,r in zip(bary,picked)])
    radius=(a+b)/14 if name=='zero_triangle' else (1-a)/8
    assert max(abs(v) for v in z.values())==radius
    assert [C.evaluate(z,c) for c in cycles]==[C.evaluate(cochain(a,b),c)-v for c,v in zip(cycles,sector)]
    assert radius==min((a+b)/14,(1-a)/8)
    interiors.append(dict(a=str(a), b=str(b), radius=str(radius), sector=sector))
save('work2-independent-v1.json',dict(status='PASS',exact_vertices=len(wr),period_equations=len(wr)*85,
    original_top_coordinates=324,primitive_coordinates=486,independent_interior_points=interiors,
    weighted_star_max=str(max(starweights)),weighted_adjacent_norm=str(adj),wall='69/151',
    all_negative_square=False,all_tie_minimizers=False))
print('Work2', len(wr), flush=True)

# Reconstruct powers from the cubical subdivision definition, not the new power function.
def power_chain(k,a,m):
    ambient=C.COMPLETED if k==4 else C.RETAINED
    v,I=C.decode_cell(k,a,ambient)
    out=Counter()
    for shift in product(range(m),repeat=k):
        vv=[(m*t)%3 for t in v]
        for axis,s in zip(I,shift): vv[axis]=(vv[axis]+s)%3
        out[C.cell_address(tuple(vv),I,ambient)]+=1
    return dict(out)

def apply_power(k,z,m):
    return C.add(*[(power_chain(k,a,m),v) for a,v in z.items()])

powerchecks=0; proof_rows=[]
B=matrix(ZZ,324,81,{(i,j):v for j in range(81) for i,v in cycles[j].items()})
for r in load(SRC/'x3-relative-power-v1.json')['rows']:
    m=r['power']; P=matrix(ZZ,r['relative_matrix']); H=matrix(ZZ,r['H3_matrix'])
    actualP=matrix(ZZ,81,81,{(i,j):v for j in range(81) for i,v in power_chain(4,j,m).items()})
    assert P==actualP
    F3=matrix(ZZ,324,324,{(i,j):v for j in range(324) for i,v in power_chain(3,j,m).items()})
    assert B*P==F3*B and P*vector(ZZ,[1]*81)==vector(ZZ,[m**4]*81)
    labels=C.top_labels()
    actualH=matrix(ZZ,84,84,{(labels.index(l),j):v for j,label in enumerate(labels)
        for l,v in C.projection(3,apply_power(3,C.inclusion(3,{label:1}),m)).items()})
    assert H==actualH
    p=[j for j,l in enumerate(labels) if l[0]=='boundary']; s=[j for j,l in enumerate(labels) if l[0]!='boundary']
    assert H.matrix_from_rows_and_columns(p,p).rank()==80
    assert H.matrix_from_rows_and_columns(s,p)==0
    assert H.matrix_from_rows_and_columns(s,s)==m**3*matrix.identity(ZZ,4)
    for k in range(1,5):
        ambient=C.COMPLETED if k==4 else C.RETAINED
        for j in range([81,324,486,324,81][k]):
            assert C.boundary(k,power_chain(k,j,m),ambient)==apply_power(k-1,C.boundary(k,{j:1},ambient),m)
            powerchecks+=1
    proof_rows.append(dict(power=m,puncture_rank=80,compact_scalar=m**3,relative_scalar=m**4))
save('power-independent-v1.json',dict(status='PASS',all_cell_boundary_checks=powerchecks,rows=proof_rows,
    coefficient_character_minus_one_boundary=-2,twisted_ordinary_projection_rejected=True))
print('X3',powerchecks,flush=True)

# Exact complete minimizer fibres from the original delta, independently enumerated.
def reflect(k,z):
    out=Counter()
    for a,q in z.items():
        v,I=C.decode_cell(k,a); w=list(v)
        for axis in [0,1]:w[axis]=(1-w[axis]-int(axis in I))%3
        out[C.cell_address(tuple(w),I)]+=q*((-1)**sum(axis in I for axis in [0,1]))
    return {a:q for a,q in out.items() if q}

fibres=[]
for r in load(SRC/'cellular-loss-v1.json')['rows']:
    f=dec_sparse(r['input']); radius=F(r['radius']); support=sorted(f)
    choices=[range(ceil(f[j]-radius),floor(f[j]+radius)+1) for j in support]
    actual=[]
    for vv in product(*choices):
        z={j:v for j,v in zip(support,vv) if v}
        if not C.delta(2,z): actual.append(z)
    expected=[dec_sparse(z) for z in r['minimizers']]
    assert len(actual)==len(expected) and all(z in expected for z in actual)
    assert all(C.evaluate(z,C.coordinate_inclusion(2,{I:1}))==0 for z in actual for I in C.AXIS_SETS[2])
    fibres.append(dict(s=r['s'],t=r['t'],radius=str(radius),minimizers=len(actual)))
    if r['s']==r['t']=='1/2':
        assert len(actual)==2 and reflect(2,f)==f
        assert all(reflect(2,z) in actual and reflect(2,z)!=z for z in actual)
        assert max(abs(v) for v in f.values())==1
        assert all(v.denominator in (1,2) for v in f.values())
save('filling-independent-v1.json',dict(status='PASS',fibres=fibres,sharp_factor=2,
    all_radius_half_to_one_argument='Each coordinate admissible integer set is constant for 1/2 <= R < 1; zero support remains zero. Fixed zero first enters at R=1.',universal_selector=False))
print('filling',flush=True)

# Full matrices and primitive order-two witness. Smith computation is new.
raw=load(SRC/'lie-weight10-integral-v1.json.gz'); sat=load(SRC/'lie-weight10-saturation-v1.json.gz')
M=matrix(ZZ,raw['matrix']); K=matrix(ZZ,sat['saturation_basis'])
assert M.dimensions()==K.dimensions()==(1584,300)
sm=[abs(int(v)) for v in M.smith_form()[0].diagonal() if v]
ks=[abs(int(v)) for v in K.smith_form()[0].diagonal() if v]
assert Counter(sm)==Counter({1:297,2:3}) and ks==[1]*300
X=K.solve_right(M); assert all(v in ZZ for v in X.list()) and abs(X.det())==8
z=vector(ZZ,sat['primitive_cycle_Lyndon']); q=vector(QQ,sat['unique_boundary_coordinates'])
assert M*q==z and q.denominator()==2
assert M*vector(ZZ,sat['twice_cycle_boundary_coefficients'])==2*z
assert gcd(*[int(v) for v in z])==1
assert raw['column_denominators']==[1]*300

# Independent free associative product and standard Lyndon expansion.
old=load('campaign-code/theory380/integral-history/heisenberg-all-weight7-v1.json')
def unpack(rows):return {tuple(r['word']): F(r['coefficient']) for r in rows}
def plus(*terms):
    out=Counter()
    for p,c in terms:
        for w,v in p.items():out[w]+=c*v
    return {w:v for w,v in out.items() if v}
def mul(p,q):
    out=Counter()
    for w,c in p.items():
        for v,d in q.items():out[w+v]+=c*d
    return {w:v for w,v in out.items() if v}
def bracket(p,q):return plus((mul(p,q),1),(mul(q,p),-1))
def lyndon(w):return all(w<w[j:] for j in range(1,len(w)))
@lru_cache(None)
def expand(w):
    if len(w)==1:return {w:F(1)}
    j=next(j for j in range(1,len(w)) if lyndon(w[j:]))
    return bracket(expand(w[:j]),expand(w[j:]))
weights={'A':3,'B':3,'C':3,'D':3,'T':4,'x':1,'y':1}
def words(n,p=()):
    if n==0:yield p
    for g in old['degree2_generators']:
        if weights[g]<=n:yield from words(n-weights[g],p+(g,))
ws=sorted(w for w in words(10) if lyndon(w)); assert len(ws)==1584
pol=plus(*[(expand(w),int(v)) for w,v in zip(ws,z) if v])
assert pol==unpack(sat['primitive_cycle_associative'])
nxt=bracket(pol,{('x',):F(1)})
assert nxt==unpack(sat['next_weight11_face']) and len(nxt)==91
def substitute(p,m):
    out={}
    for w,c in p.items():
        term={():c}
        for g in w:term=mul(term,m[g])
        out=plus((out,1),(term,1))
    return out
for face in old['degree2_faces']:
    f={g:unpack(r) for g,r in face.items()}
    assert not substitute(pol,f) and not substitute(nxt,f)
save('lie-independent-v1.json',dict(status='PASS',dimensions=[1584,300],smith_counts=dict(Counter(sm)),
    saturation_smith_units=len(ks),relative_index=int(abs(X.det())),primitive_coordinate_denominator=2,
    twice_cycle_exact=True,primitive_cycle_integral=True,next_bracket_terms=91,actual_faces_zero=True,
    rational_kernel_dimension_input=pin('campaign-code/theory383/review-integral/lie-reconstruction-v1.json'),
    exact_scope='The declared 300-column attachment lattice inside the complete joint-face kernel; this does not classify unenumerated degree-three boundaries in a larger model.',
    elapsed_seconds=time.monotonic()-start))
print('weight10',Counter(sm),flush=True)
save('independent-checks-v1.json',dict(status='PASS',primary_seal=pin(SRC/'primary-seal-v1.json'),
    sealed_artifacts_verified=len(seal['artifacts']),elapsed_seconds=time.monotonic()-start,
    reports=[pin(OUT/f) for f in ['work2-independent-v1.json','power-independent-v1.json','filling-independent-v1.json','lie-independent-v1.json']],
    automatic_promotions=0))
