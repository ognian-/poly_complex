"""Fresh skeptical exact controls; outputs only inside this review directory."""
from pathlib import Path
from fractions import Fraction
from itertools import product, combinations
from collections import Counter
import json, hashlib, sys
sys.dont_write_bytecode = True
from sage.all import matrix, vector, ZZ, QQ, identity_matrix
import sympy as S

ROOT = Path('/home/ogi-agent/github/poly_complex')
HERE = ROOT / 'campaign-code/theory369/review/integral'
AD = ROOT / 'campaign-code/theory369/integral-history'

def pin(p):
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

power = []
for m in (13, 14, 15, 18):
    # Reconstruct the actual interval count from its lifted start/end address.
    ordinary = matrix(ZZ, 3, 3)
    signed = matrix(ZZ, 3, 3)
    for src in range(3):
        start, stop = m * src, m * (src + 1)
        for lifted_edge in range(start, stop):
            target = lifted_edge % 3
            ordinary[target, src] += 1
            signed[target, src] += (-1) ** (lifted_edge // 3)
    four = signed.tensor_product(ordinary).tensor_product(ordinary).tensor_product(ordinary)
    image_columns = []
    if m % 2:
        image_columns.append(four * vector(QQ, [QQ(1)/2]*81))
    image_columns.extend(four.column(i) for i in range(1, 81))
    if not m % 2:
        image_columns.append(vector(QQ, [-QQ(m**3)/2]*81))
        image_columns.extend(vector(QQ, [0]*81) for _ in range(3))
    # Coordinates in target basis (w/2, e1,...,e80), kept integral throughout.
    coordinates = [vector(ZZ, [2*z[0]] + [z[i]-z[0] for i in range(1,81)])
                   for z in image_columns]
    actual = matrix(ZZ, coordinates).transpose()
    factors = [int(x) for x in actual.elementary_divisors()]
    if m % 2 and m % 3:
        expected = [1]*24 + [m]*36 + [m*m]*18 + [m**3]*3
    elif m % 2:
        expected = [(m//3)**3] + [0]*80
    elif m % 3:
        expected = [1]*16 + [m]*24 + [m*m]*12 + [m**3]*3 + [0]*26
    else:
        expected = [m**3] + [0]*80
    assert factors == expected
    power.append(dict(m=m, shape=[actual.nrows(), actual.ncols()],
                      rank=actual.rank(), factors=factors,
                      new_instance_outside_author_1_through_12=True))

# Independent chain-rule derivation by differentiating actual curve coordinates.
t = S.symbols('t')
z0,w0,v1,v2,a1,a2,b1,b2 = S.symbols('z0 w0 v1 v2 a1 a2 b1 b2')
z = z0+v1*t+a1*t*t/2+b1*t*t*t/6
w = w0+v2*t+a2*t*t/2+b2*t*t*t/6
W = v1*a2-v2*a1
F1 = v1*(v1*b2-v2*b1)-3*a1*W
F2 = v2*(v1*b2-v2*b1)-3*a2*W
def transformed(fibre):
    vv = S.diff(fibre,t).subs(t,0)
    aa = S.diff(fibre,t,2).subs(t,0)
    bb = S.diff(fibre,t,3).subs(t,0)
    ww = v1*aa-vv*a1
    return S.expand(v1*(v1*bb-vv*b1)-3*a1*ww), S.expand(vv*(v1*bb-vv*b1)-3*aa*ww)
sq1,sq2 = transformed(w*w)
assert S.expand(sq1-(2*w0*F1+6*v1*v2*W)) == 0
assert S.expand(sq2-(4*w0*w0*F2-12*w0*v2*v2*W-12*v1*v2**4)) == 0
iv1,iv2 = transformed(1/w)
assert S.simplify(iv1-(-F1/w0**2+6*v1*v2*W/w0**3-6*v1*v1*v2**3/w0**4)) == 0
assert S.simplify(iv2-(F2/w0**4+6*v2*v2*W/w0**5-6*v1*v2**4/w0**6)) == 0
assert S.expand(sq1.subs(w0,0)) != 0 and S.expand(sq2.subs(w0,0)) != 0

# Independent sign-induced representation on new composite Gamma words.
nonzero = list(product((0,1), repeat=3))[1:]
rep = {}
unit = list(identity_matrix(ZZ,3).columns())
for v in nonzero:
    for b,c in combinations(unit,2):
        r = matrix(ZZ, [vector(v),b,c]).transpose()
        if abs(r.det()) == 1:
            if r.det() < 0:
                r.set_column(2,-r.column(2))
            rep[v] = r
            break
def act(g,v):
    return tuple(int(x % 2) for x in g*vector(v))
def character(h):
    assert h[1,0] % 2 == 0 and h[2,0] % 2 == 0
    block = h[1:3,1:3]
    three = [(0,1),(1,0),(1,1)]
    perm = [three.index(tuple(int(x%2) for x in block*vector(v))) for v in three]
    return (-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
def schreier(g,v):
    return rep[act(g,v)].inverse()*g*rep[v]
def induced(g):
    ans = matrix(ZZ,7,7)
    for j,v in enumerate(nonzero):
        ans[nonzero.index(act(g,v)),j] = character(schreier(g,v))
    return ans
elem = []
for i,j in product(range(3),repeat=2):
    if i != j:
        a = identity_matrix(ZZ,3); a[i,j]=1; elem.append(a)
composites = [elem[0]**3*elem[3]**-2,
              elem[5]**2*elem[1]**5*elem[2]**-1,
              elem[4]**-3*elem[0]*elem[3]**4,
              elem[2]**-2*elem[5]**-1*elem[1]**3]
cochecks = 0
for g,h in product(composites,repeat=2):
    assert induced(g*h) == induced(g)*induced(h)
    for v in nonzero:
        assert schreier(g*h,v) == schreier(g,act(h,v))*schreier(h,v)
        cochecks += 1
witness = matrix(ZZ,[[1,0,0],[0,0,-1],[0,1,0]])
assert character(witness) == -1

# All cyclic start addresses and both directions on every diamond simple cycle.
def reduce_word(word):
    central=0; free=[]
    for label,sign in word:
        if label == 'c': central += sign
        elif free and free[-1] == (label,-sign): free.pop()
        else: free.append((label,sign))
    return tuple(free),central
edges = {(0,1):[('a',1)], (0,2):[('c',1)], (0,3):[('e',1)],
         (1,2):[('a',-1),('c',1)], (2,3):[('c',-1),('e',1)]}
def edge(a,b):
    return edges[(a,b)] if a < b else [(x,-q) for x,q in reversed(edges[(b,a)])]
def power_word(word,k):
    return word*k if k >= 0 else [(x,-q) for x,q in reversed(word)]*(-k)
diamondchecks=0
for cycle in [(0,1,2),(0,2,3),(0,1,2,3)]:
    for direction in [cycle, tuple(reversed(cycle))]:
        for offset in range(len(cycle)):
            marked = direction[offset:]+direction[:offset]
            for k in (-23,-1,0,1,19):
                word=[]
                for i,a in enumerate(marked):word += power_word(edge(a,marked[(i+1)%len(marked)]),k)
                assert reduce_word(word) == ((),0)
                diamondchecks += 1
assert reduce_word([('a',1),('e',1),('a',-1),('e',-1)]) != ((),0)

# Independently solve the first-passage equations; verify every source row.
e=h=S.Rational(1,4)
A=S.zeros(6); c=S.zeros(6,1)
for i in range(6):A[i,i]=1
for i,j,p in [(0,1,h),(1,2,e),(1,3,h),(2,4,e),(3,4,e),(3,5,h),(4,0,e),(5,0,e)]:A[i,j]-=p
c[2,0]=c[4,0]=h
sol=A.inv()*c
assert sol[0] == S.Rational(6,253)
assert A*sol == c
a=S.symbols('a'); prior=S.integrate((1-a*a)**3,(a,-S.Rational(1,2),S.Rational(1,2)))/S.integrate((1-a*a)**3,(a,-1,1))
assert prior == S.Rational(1759,2048)

# Provenance/coverage audit: equality proves retention, not every facet's mathematics.
advisory=json.loads((AD/'advisory-v1.json').read_text())
for ref in advisory['coverage']+[advisory['proof'],advisory['source_verification']]:
    pp=Path(ref['path']);pp=pp if pp.is_absolute() else ROOT/pp
    bb=pp.read_bytes();assert hashlib.sha256(bb).hexdigest()==ref['sha256']
    if 'bytes' in ref:assert len(bb)==ref['bytes']
assigned=json.loads((AD/'assigned-operative-incidences-v1.json').read_text())
coverage=json.loads((AD/'pair-coverage-v1.json').read_text())['records']
def pair(r):return (r.get('parent',r.get('commitment_id')),r.get('facet',r.get('facet_id')))
assert Counter(map(pair,assigned)) == Counter(map(pair,coverage))
sources=json.loads((AD/'source-verification-v1.json').read_text())['source_files']
for ref in sources:
    pp=Path(ref['path']);pp=pp if pp.is_absolute() else ROOT/pp
    bb=pp.read_bytes();assert len(bb)==ref['bytes'] and hashlib.sha256(bb).hexdigest()==ref['sha256']
receipt=dict(schema='Theory369FreshIntegralSkepticalControls-v1',status='PASS',
    automatic_promotions=0,root_adjudication_required=True,
    controls_reason='Independent reconstruction and new hostile/address instances for pending advisory promotion; no trusted-old-result replay.',
    power_new_four_regime_instances=power,
    actual_jet_independent_curve_differentiation=['square full/top/lower','inversion full/top/lower','nonzero lower at ramification'],
    new_composite_Schreier_squares=cochecks,
    diamond_all_marked_starts_and_directions=diamondchecks,
    exact_old_position_r=str(sol[0]),exact_cube_event_probability=str(prior),
    original_operative_pairs_retained=len(coverage), original_parent_count=len({pair(r)[0] for r in coverage}),
    unique_facet_count=len({pair(r)[1] for r in coverage}),
    source_file_pins_verified=len(sources),
    environment='local SageMath 10.9 launcher; absolute script path required; SETUP.md describes older 10.7 environment',
    initial_launcher_failures=['sage -python is unsupported by this launcher','relative file path is resolved after launcher changes cwd','launcher eval leaves __file__ pointing at launcher; use explicit repository root'],
    count_audit_does_not_prove_each_attachment_substantive=True,
    filtered_category_correction=pin(HERE/'filtered-Lie-reconstruction-v1.md'),
    original_proof=pin(AD/'advisory-proof-v2.md'),formal_proof=False,native_maps=0)
def ordinary(x):
    if isinstance(x,dict):return {str(k):ordinary(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [ordinary(v) for v in x]
    if isinstance(x,(str,bool,type(None),float)):return x
    return int(x)
(HERE/'independent-controls-receipt-v1.json').write_text(json.dumps(ordinary(receipt),indent=2,sort_keys=True)+'\n')
print('PASS independent integral powers 13/14/15/18, full jets, 112 composite cocycles, all 100 diamond addresses, source probabilities and 420-pair retention')
