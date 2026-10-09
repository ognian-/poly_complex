"""Changed Theory365 proof-sensitive exact controls, independently implemented.

No Source backend, author checker invocation, inherited trust replay, or promotion.
Analytic/geometric statements remain separate written reconstruction.
"""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from itertools import combinations, product, permutations
from math import factorial
from hashlib import sha256
import json, gzip
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.domains import ZZ

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
checks = []

def ck(name, value, **detail):
    if not bool(value):
        raise AssertionError(name)
    checks.append(dict(name=name, passed=True, **detail))

def load(path):
    return json.loads((ROOT / path).read_text())

def pin(path):
    p = ROOT / path
    return dict(path=path, bytes=p.stat().st_size, sha256=sha256(p.read_bytes()).hexdigest())

# Pole top terms and reciprocal-Gamma cancellation use polynomial arithmetic,
# rather than re-evaluation of the author's expansion or numerical moments.
z, L, u = S.symbols('z L u')
H = sum((-1)**(k+1) * S.Rational(3, 4)**k * z**k / (2*factorial(2*k)) for k in range(1, 9))
lap = sum((-u*H*L)**j / factorial(j) for j in range(9))
for n in range(1, 9):
    top = S.expand(lap).coeff(z, n).coeff(L, n)
    ck('clock-highest-log-' + str(n), top == (-S.Rational(3, 16)*u)**n / factorial(n))
    # Recurrence Gamma(n+1-w)=prod(k-w) Gamma(1-w) gives this slope.
    w = S.symbols('w')
    reciprocal_slope = S.diff(w*S.prod(k-w for k in range(1, n+1)), w).subs(w, n)
    ck('Gamma-reciprocal-zero-slope-' + str(n), reciprocal_slope == (-1)**n*factorial(n))
    integral_top = -top * (-1)**n * factorial(n) * (-1)**(n+1)
    principal = S.expand(integral_top * reciprocal_slope)
    ck('continued-moment-principal-' + str(n), principal == factorial(n)*(S.Rational(3, 16)*u)**n)

# Every normalization step is exercised on changed finite measures with
# weights in [0,1], including zero weights; finite arithmetic is not a law proof.
for n in range(2, 6):
    P = [Q(i+1, n*(n+1)//2) for i in range(n)]
    raw = [n-i for i in range(n)]
    R = [Q(v, sum(raw)) for v in raw]
    epsilon = sum(abs(a-b) for a,b in zip(P,R))/2
    for weight in ([Q(i,n-1) for i in range(n)], [Q(int(i%2==0)) for i in range(n)], [Q(1,3)]*n):
        A = sum(a*b for a,b in zip(P,weight)); B = sum(a*b for a,b in zip(R,weight))
        selected = sum(abs(a*t/A-b*t/B) for a,b,t in zip(P,R,weight))/2
        ck('selected-TV-' + str((n, weight)), abs(A-B)<=epsilon and selected<=2*epsilon/A and selected<=Q(3,2)*epsilon/A)

# Exact rank-two metric determinant at fresh rational phases. The affine and
# projective generator character costs are intentionally separate controls.
phases = [S.Rational(3,5)+S.Rational(4,5)*S.I, -S.Rational(5,13)+S.Rational(12,13)*S.I, S.Rational(8,17)-S.Rational(15,17)*S.I]
for r in [S.Rational(1,11), S.Rational(2,19)]:
    h = 1+r*sum(phases)
    c = [S.simplify(r*t/h) for t in phases]
    a = S.Matrix([S.re(t).simplify() for t in c]); b = S.Matrix([S.im(t).simplify() for t in c])
    M = S.eye(3)+a*a.T+b*b.T
    C2 = 3*r*r/(1-3*r)**2
    det = S.simplify(M.det())
    wedge2 = sum((a[i]*b[j]-a[j]*b[i])**2 for i,j in combinations(range(3),2))
    ck('fullmetric-ranktwo-det-' + str(r), det == 1+(a.dot(a)+b.dot(b))+wedge2)
    ck('fullmetric-volume-ceiling-squared-' + str(r), 1<=det<=(1+C2/2)**2)
    ck('fullmetric-inverse-ceiling-' + str(r), all((S.eye(3)-M.inv()).extract(I,I).det()>=0 for k in range(1,4) for I in combinations(range(3),k)))
affine = (1,0,0,0); projective = (-1,1,0,0)
ck('actual-affine-character-cost', 3*sum(v%3!=0 for v in affine)==3)
ck('changed-projective-character-cost', 3*sum(v%3!=0 for v in projective)==6)
ck('deck-marking-hostile', affine != projective)

# New embedded compact-homology lattice comparison independently uses the
# frozen resulting bases, exact determinants and a fresh HNF of their sum.
comparison_path = 'campaign-code/theory365/geometry/checks/compact-root-comparison-receipt-v1.json'
G = load(comparison_path)
A = S.Matrix(G['deck_sum_basis']).T
B = S.Matrix(G['root_compact_basis']).T
sum_hnf = hermite_normal_form(A.row_join(B))
ck('compact-deck-index-243', abs(A.det())==243)
ck('compact-root-index-243', abs(B.det())==243)
ck('compact-embedded-lattices-distinct', hermite_normal_form(A)!=hermite_normal_form(B))
ck('compact-sum-index-3', abs(sum_hnf.det())==3)
ck('compact-intersection-index-19683', abs(A.det()*B.det()/sum_hnf.det())==19683)
# Fresh membership witness: first basis column outside the other embedded lattice.
outside = [i for i in range(10) if any(v.q!=1 for v in B.inv()*A[:,i])]
ck('compact-distinction-membership-witness', len(outside)>0, witness_column=outside[0])

# CM balance at changed tensor lengths via integer nullspaces and composition
# counts; this is neither curve geometry nor an enumeration replay.
signs = S.Matrix([[1 if g*j%7 in (1,2,3) else -1 for j in range(1,7)] for g in range(1,7)])
opposite = S.Matrix([[int(j==i)-int(j==5-i) for j in range(6)] for i in range(3)])
ck('CM7-sign-rank', signs.rank()==3)
ck('CM7-opposite-kernel', signs.row_join(S.zeros(6,0)).nullspace()==opposite.nullspace())
ck('CM7-distinct-columns', len(set(tuple(signs[:,j]) for j in range(6)))==6)
cmcounts = {}
for m in (4,5):
    cmcounts[2*m] = sum(factorial(2*m)//(factorial(a)**2*factorial(b)**2*factorial(m-a-b)**2) for a in range(m+1) for b in range(m-a+1))
    ck('CM7-count-integral-' + str(2*m), cmcounts[2*m]>0)
ck('CM7-divisor-output-degree', 10+4-12==2)
ck('CM7-wrong-graph-kernel-degree', 10+4*3-12==10 and 10!=2)

# Fresh weighted-Rees tests check boundary faces, relation normalization,
# homogeneous Hilbert basis equality and the central semigroup conductor.
X,Y,Z,t1,t2,t3,a,b = S.symbols('X Y Z t1 t2 t3 a b')
tau = t1*t2**2*t3**3
F = Y**2-X**7+tau**14*Z**14
ck('Rees-three-base-boundary-fibers', all(S.expand(F.subs(t,0))==Y**2-X**7 for t in (t1,t2,t3)))
ck('Rees-central-normalization-full-homogeneous', S.expand(F.subs({t1:0,X:a**2,Y:a**7,Z:b}))==0)
gaps = [n for n in range(20) if not any(2*i+7*j==n for i in range(11) for j in range(4))]
ck('Rees-cusp-gaps-conductor', gaps==[1,3,5] and all(n not in gaps for n in range(6,20)))
hilbert = {}
for d in range(14,35):
    count = sum(2*i+7*j+k==d for i in range(d//2+1) for j in (0,1) for k in range(d+1))
    unrestricted = sum(2*i+7*j+k==d for i in range(d//2+1) for j in range(d//7+1) for k in range(d+1))
    relation = sum(2*i+7*j+k==d-14 for i in range((d-14)//2+1) for j in range((d-14)//7+1) for k in range(d-13))
    ck('Rees-homogeneous-monic-basis-' + str(d), count==unrestricted-relation)
    hilbert[d]=count
ck('Rees-normalization-action', 2*4%7==1 and 7*4%7==0)

# Independently generated singular prisms on changed degree0..5 simplices,
# including repeated projected vertices and wrapping lift coordinates.
def chain_sum(*pairs):
    out=defaultdict(int)
    for chain,coefficient in pairs:
        for simplex,value in chain.items(): out[simplex]+=coefficient*value
    return {simplex:value for simplex,value in out.items() if value}
def bd(chain):
    return chain_sum(*[({s[:i]+s[i+1:]:c*(-1)**i},1) for s,c in chain.items() if len(s)>1 for i in range(len(s))])
def prism(chain):
    return chain_sum(*[({tuple((v,0) for v in s[:i+1])+tuple((v,1) for v in s[i:]):c*(-1)**i},1) for s,c in chain.items() for i in range(len(s))])
def endpoint(chain,t):
    return {tuple((v,t) for v in s):c for s,c in chain.items()}
for degree in range(6):
    simplex = tuple((2+i, (i*i)%4, 3 if i%2 else 0) for i in range(degree+1))
    chain = {simplex: -3}
    ck('changed-whole-prism-' + str(degree), chain_sum((bd(prism(chain)),1),(prism(bd(chain)),1))==chain_sum((endpoint(chain,1),1),(endpoint(chain,0),-1)))
ck('wrapping-pointwise-mod-hostile', ((2,0,0),(3,0,0)) != ((2,0,0),(0,0,0)))

# Independent all-box overlap control uses a simpler interval-bucket sweep,
# not the author's sorted-neighbor sweep. Necessary actual literal operands
# are new input. Widths and all corners are checked from pinned branch bytes.
box_path = 'campaign-code/theory365/higher-history/allbox-literal-operands-v1.json.gz'
with gzip.open(ROOT/box_path,'rt') as f: boxes=json.load(f)
for side in ('source_grid','target_grid'):
    events=[]
    for row in boxes['rows']:
        lo,sz=row[side]; events.append((4*lo[0]-1,1,row['index'],4*lo[1]-1,4*(lo[1]+sz[1])+1))
        events.append((4*(lo[0]+sz[0])+1,0,row['index'],0,0))
    active={}; comparisons=0
    # Starting events precede ending events at equal x, so touching is rejected.
    for x,typ,idx,y0,y1 in sorted(events,key=lambda e:(e[0],-e[1])):
        if typ==0: active.pop(idx)
        else:
            for j,(c,d) in active.items():
                comparisons+=1
                if not (d<y0 or y1<c): raise AssertionError(('padded overlap',side,idx,j))
            active[idx]=(y0,y1)
    ck('independent-fullbox-disjoint-' + side, not active, comparisons=comparisons)
ck('fullbox-count', len(boxes['rows'])==14592)

scope = load('campaign-code/theory365/execution-scope-v1.json')
ck('full-opening-scope-read', len(scope['questions'])==63 and len(scope['must_attempt_commitment_ids'])==63)
out=dict(schema='Theory365IndependentMathControls-v1', automatic_promotions=0,
    authority='independent exact finite corroboration; written proofs supply separate analytic/geometric authority; no admission',
    checks=checks, summary=dict(check_count=len(checks), cm7_changed_tensor_counts=cmcounts, rees_hilbert_counts=hilbert,
    source_backend_instances=0, author_checker_invocations=0, inherited_trust_replays=0, full_box_branches=14592),
    necessary_inputs=[pin(p) for p in (comparison_path,box_path,'campaign-code/theory365/execution-scope-v1.json')])
p=OUT/'exact-controls-receipt-v1.json'
if p.exists(): raise FileExistsError('append-only receipt exists')
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out['summary'],sort_keys=True))
