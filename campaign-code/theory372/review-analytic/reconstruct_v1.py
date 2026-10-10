"""Fresh bounded reconstruction; never imports the constructor module."""
from fractions import Fraction as F
from pathlib import Path
import gzip, hashlib, json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BASE = ROOT / 'campaign-code/theory372/analytic'

def load(name):
    p = BASE / name
    return json.loads(gzip.decompress(p.read_bytes()) if name.endswith('.gz') else p.read_bytes())

def pin(p):
    p = Path(p)
    raw = p.read_bytes()
    return {'path': str(p.relative_to(ROOT)), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}

def ratio(x):
    return F(x['numerator'], x['denominator'])

def mm(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]

def tr(a):
    return list(map(list, zip(*a)))

# Independent LDL factorization and forward/back substitution.
q = [F(1)] + [F(1,8*d*d) for d in range(1,7)]
p = 2*sum(q[1:4]); c = [F(1)] + [v/p for v in q[1:]]
C = [[c[abs(i-j)] for j in range(7)] for i in range(7)]
L = [[F(i==j) for j in range(7)] for i in range(7)]
diagonal = []
for j in range(7):
    diagonal.append(C[j][j]-sum(L[j][k]**2*diagonal[k] for k in range(j)))
    assert diagonal[j] > 0
    for i in range(j+1,7):
        L[i][j]=(C[i][j]-sum(L[i][k]*L[j][k]*diagonal[k] for k in range(j)))/diagonal[j]
y=[]
for i in range(6): y.append(C[i][6]-sum(L[i][j]*y[j] for j in range(i)))
a=[F(0)]*6
for i in reversed(range(6)):
    a[i]=y[i]/diagonal[i]-sum(L[j][i]*a[j] for j in range(i+1,6))
h = F(1)-sum(a[i]*C[i][6] for i in range(6))
assert h == diagonal[6]
reported = load('exact-constructors-v1.json')['strict_reset']
assert h == ratio(reported['residual_norm_squared'])
assert [ratio(v) for v in reported['projection_coefficients']] == a
unitaries=[]
for sign in [1,-1]:
    rplus=[F(1)]+[-v for v in reversed(a)]
    # U(e6-a.e0..5)=sign*rplus, Uej=e(j+1).
    U=[[F(i==j+1) if j<6 else sign*rplus[i]+(a[i-1] if i else 0)
        for j in range(7)] for i in range(7)]
    assert mm(tr(U),mm(C,U)) == C
    v=[[F(i==0)] for i in range(7)]; moments=[]
    for d in range(8):
        moments.append(sum(C[0][i]*v[i][0] for i in range(7)))
        v=mm(U,v)
    assert moments[:7] == c
    unitaries.append({'sign':sign,'moments':list(map(str,moments))})
assert F(unitaries[0]['moments'][7])-F(unitaries[1]['moments'][7]) == 2*h

# Free group ring crossed with three central Laurent coordinates. This keeps
# multiplication order and kills off-axis frequencies literally.
def reduced(word):
    out=[]
    for letter in word:
        if out and out[-1] == -letter: out.pop()
        else: out.append(letter)
    return tuple(out)

def add(*terms):
    out={}
    for term in terms:
        for key,val in term.items(): out[key]=out.get(key,F(0))+val
    return {k:v for k,v in out.items() if v}

def multiply(left,right):
    out=[]
    for (w,n),v in left.items():
        for (u,m),t in right.items():
            out.append({(reduced(w+u),tuple(x+y for x,y in zip(n,m))):v*t})
    return add(*out)

def term(word=(), n=(0,0,0), scalar=1): return {(tuple(word),tuple(n)):F(scalar)}
marks=[term((i+1,),(i,0,0)) for i in range(7)]
stars=[term((-i-1,),(-i,0,0)) for i in range(7)]
def expect(x): return {k:v for k,v in x.items() if k[1]==(0,0,0)}
def compress(x):
    return [[expect(multiply(stars[i],multiply(x,marks[j]))) for j in range(7)] for i in range(7)]
def synthesize(X):
    out=add(*(multiply(marks[i],multiply(X[i][j],stars[j])) for i in range(7) for j in range(7)))
    return {k:v/7 for k,v in out.items()}
def diagonalize(X): return [[X[i][j] if i==j else {} for j in range(7)] for i in range(7)]
def matring(A,B):
    return [[add(*(multiply(A[i][k],B[k][j]) for k in range(7))) for j in range(7)] for i in range(7)]
def trace(x): return x.get(((),(0,0,0)),F(0))
def mt(X): return sum((trace(X[i][i]) for i in range(7)),F(0))/7
def embed(b): return compress(b)
left=add(term((2,1,-2)),term((4,-3),scalar=F(2,3)))
right=add(term((3,2)),term((-1,4),scalar=F(-1,5)))
word_checks=[]
for degree in range(-8,9):
    for axis in [1,2,3]:
        n=[0,0,0]; n[axis-1]=degree
        x=add(term((1,2,-1),n),term((3,-2,1),n,F(1,3)))
        R=compress(x)
        assert compress(expect(x)) == diagonalize(R)
        assert expect(synthesize(R)) == synthesize(diagonalize(R))
        assert compress(multiply(left,multiply(x,right))) == matring(embed(left),matring(R,embed(right)))
        assert synthesize(matring(embed(left),matring(R,embed(right)))) == multiply(left,multiply(synthesize(R),right))
        assert trace(multiply(synthesize(R),x)) == mt(matring(R,compress(x)))
        expected={}
        for (w,n),v in x.items():
            if n[1:]==(0,0) and abs(n[0])<=6:
                expected[(w,n)]=v*F(7-abs(n[0]),7)
        assert synthesize(R)==expected
        word_checks.append({'degree':degree,'axis':axis,'twisted_products_and_pairing':True})
assert synthesize(embed(left))==left
assert matring(embed(left),embed(right))==embed(multiply(left,right))
wrong={}
for (w,n),v in multiply(left,term((2,),scalar=1)).items(): wrong[(reduced((-1,)+w+(1,)),n)]=v
assert wrong != multiply(left,term((-1,2,1)))

# Exact rational outer enlargement of the faulty atomic upper bound. The
# original MPFI endpoints already enclose each positive factor. Rounding is
# avoided entirely here; no execution or alteration of the author script.
outward=load('outward-evaluator-v1.json')
atomic=outward['actual64atom_inverse_moment']
original=outward['actual_original_inverse_moment']
extra=2*F(atomic['trapezoid_error']['upper'])/F(original['Gamma_half']['lower'])
atom_lower=F(atomic['physical_moment']['lower'])
atom_upper=F(atomic['physical_moment']['upper'])+extra
delta_lower=F(outward['actual64atom_minus_original']['lower'])
delta_upper=F(outward['actual64atom_minus_original']['upper'])+extra
assert delta_lower>F(1235,10000)
assert delta_upper<F(1243,10000)
correction={
 'reason':'Atomic quadrature uses an absolute trapezoid error, so its upper endpoint requires that error too.',
 'added_upper_only_rational':str(extra),
 'atomic_moment':{'lower':str(atom_lower),'upper':str(atom_upper),'display':[float(atom_lower),float(atom_upper)]},
 'atom_minus_original':{'lower':str(delta_lower),'upper':str(delta_upper),'display':[float(delta_lower),float(delta_upper)]},
 'not_MPFi_rerun':'Outer correction derived by exact rational arithmetic from pinned outward endpoints.',
 'material_discrepancy_survives':True,
 'v1_atomic_upper_unqualified_rejected':True}

# Verify the sealed manifest and the full source-before-constructor packet.
manifest=load('manifest-v1.json'); verified=[]
for ref in manifest['files']:
    actual=pin(ROOT/ref['path'])
    assert actual==ref
    verified.append(actual)
prospective=load('questions-proposals-frozen-v1.json.gz')
source_pins=[]
for ref in prospective['pins']:
    pth=ROOT/ref['path']; raw=pth.read_bytes()
    assert len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256']
    source_pins.append(ref)
primary_extracts=load('source-actions-primary-extracts-v1.json')
primary_count=0
for action in primary_extracts:
    for item in action['literal_primary_ranges']:
        anchor=item['anchor']; raw=(ROOT/anchor['path']).read_bytes()
        assert len(raw)==item['source_file_bytes']
        assert hashlib.sha256(raw).hexdigest()==anchor['sha256']
        literal='\n'.join(raw.decode().splitlines()[anchor['start_line']-1:anchor['end_line']])
        assert literal==item['literal_text']
        primary_count+=1
assignment=load('full-assignment-resolved-v1.json.gz')
receivers=load('receiver-passes-v1.json.gz')['receivers']
facets=load('facet-passes-v1.json.gz')['facets']
expected={(r['binding']['commitment_id'],r['binding']['facet_id']) for r in assignment['incidences']}
actual={(r['binding']['commitment_id'],r['binding']['facet_id']) for r in receivers}
assert expected==actual and len(expected)==575
assert {r['facet_id'] for r in facets}=={r[1] for r in expected}
assert len(assignment['parents'])==17 and len(assignment['source_actions'])==12
for incidence, receiver in zip(assignment['incidences'],receivers):
    assert incidence['binding']==receiver['binding']
    assert incidence['all_context_refs']==receiver['all_context_refs']
    assert not receiver['broader_parent_closed'] and not receiver['semantic_original_execution']
debt=load('local-debt-transitions-v1.json')['transitions']
debt_review=[]
for row in debt:
    target=row['full_current_context_ref']['json_pointer']
    index=int(target.split('/')[2]); old=assignment['incidences'][index]['full_latest_context']
    assert row['binding']==assignment['incidences'][index]['binding']
    assert row['literal_old_remaining_operand']==old['current_remaining_operand']
    assert row['remaining_original_comparison']
    facet=row['binding']['facet_id']
    status=('bounded local log7 test answered; broader parent pending' if 'domination-log7' in facet else
            'partial fulfillment only: literal native/history/law comparison retained')
    debt_review.append({'commitment_id':row['binding']['commitment_id'],'facet_id':facet,
                        'literal_old_remaining_operand':old['current_remaining_operand'],'review_status':status,
                        'remaining':row['remaining_original_comparison']})
assert len(debt_review)==15

obj={'schema':'Theory372IndependentAnalyticReconstruction-v1','status':'PASS-WITH-REQUIRED-ATOMIC-UPPER-CORRECTION',
     'automatic_promotions':0,'formal_proof':False,'native_ports':0,
     'Gram_LDL_pivots':list(map(str,diagonal)),'rational_h':str(h),'degree7_difference':str(2*h),
     'unitaries':unitaries,'noncommutative_three_torus_controls':word_checks,
     'fixed_B_product_embedding':True,'commuting_marks_hostile_rejected':True,
     'atomic_enclosure_correction':correction,
     'manifest_files_verified':len(verified),'prospective_source_pins_verified':len(source_pins),
     'literal_primary_ranges_verified':primary_count,
     'coverage':{'parents':17,'facets':177,'bindings':575,'literal_source_actions':12,
                 'distinct_computations_not_claimed_for_every_binding':True},
     'local_debt_reviews':debt_review,
     'inputs':[pin(BASE/n) for n in ['advisory-v1.json','proofs-v1.md','outward-evaluator-v1.json',
                 'local-debt-transitions-v1.json','manifest-v1.json']],
     'boundary':'Independent finite reconstruction and error review; no original81 native realization or benchmark gate closure.'}
(HERE/'independent-reconstruction-v1.json').write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':obj['status'],'coverage':obj['coverage'],'corrected_discrepancy':correction['atom_minus_original']['display']}))
