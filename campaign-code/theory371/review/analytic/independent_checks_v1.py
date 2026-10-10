"""Fresh bounded Theory371 analytic review. Writes only its review directory.

No author checker import, source service, native target, atlas write or Git use.
The computational tests supplement the independently reconstructed proofs.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import ceil
from pathlib import Path
import json

OUT = Path('campaign-code/theory371/review/analytic')
OUT.mkdir(parents=True, exist_ok=True)
BASE = Path('campaign-code/theory371')
AN = BASE / 'analytic'
ROOT = BASE / 'root'
def read(path):
    return json.loads(Path(path).read_text())
def canon(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
def digest(obj):
    return sha256(canon(obj)).hexdigest()
def pin(path):
    path = Path(path)
    b = path.read_bytes()
    return {'path': str(path), 'bytes': len(b), 'sha256': sha256(b).hexdigest()}
def check_pin(p):
    got = pin(p['path'])
    assert all(got[k] == p[k] for k in ('bytes', 'sha256')), (p, got)
def dec(x):
    if isinstance(x, dict) and set(x) == {'numerator', 'denominator'}:
        return F(x['numerator'], x['denominator'])
    if isinstance(x, dict): return {k: dec(v) for k, v in x.items()}
    if isinstance(x, list): return [dec(v) for v in x]
    return x
def enc(x):
    if isinstance(x, F): return {'numerator': x.numerator, 'denominator': x.denominator}
    if isinstance(x, dict): return {k: enc(v) for k, v in x.items()}
    if isinstance(x, list): return [enc(v) for v in x]
    return x

advisory = read(AN / 'advisory-v1.json')
for p in advisory['artifacts'] + [advisory['assignment'], advisory['blind_packet']]:
    check_pin(p)
assignment = read(ROOT / 'assignment-analytic-v1.json')
inventory = read(ROOT / 'operative-inventory-v1.json')
check_pin(assignment['inventory'])
bindings = assignment['incidences']
rows = read(AN / 'receiver-passes-v1.json')['rows']
assert len(bindings) == len(rows) == 502
key = lambda r: (r['commitment_id'], r['facet_id'])
assert len({key(r) for r in bindings}) == 502
ib = {key(r): r for r in inventory['incidences']}
rb = {key(r): r for r in rows}
assert len(rb) == len(rows)
assert set(rb) == {key(r) for r in bindings}
for j, b in enumerate(bindings):
    assert ib[key(b)] == b
    r = rb[key(b)]
    for k in ('commitment_id', 'facet_id', 'guards', 'remaining_operand', 'prior_receiver'):
        assert r[k] == b[k], (j, k)
    assert r['missing_operand']['full_original'] == b['remaining_operand']
    assert r['original_binding']['canonical_sha256'] == digest(b)
    assert r['original_binding']['json_pointer'] == '/incidences/' + str(j)
    assert not r['broad_parent_closed'] and not r['original_target_probe_executed']
    assert r['automatic_promotions'] == 0 and r['all_original_fields_retained']
    assert r['next_probe']['original_receiver_execution'].startswith('prospective')
    assert r['next_probe']['parent_specific_new_test']
    assert r['next_probe']['facet_specific_new_tests']
    for p in r['evidence']: check_pin(p)

facets = read(AN / 'individual-facet-passes-v1.json')['rows']
assert len(facets) == 158 and {r['facet_id'] for r in facets} == set(assignment['facet_ids'])
assert len({r['facet_id'] for r in facets}) == 158
for r in facets:
    related = [b for b in bindings if b['facet_id'] == r['facet_id']]
    assert set(r['parents']) == {b['commitment_id'] for b in related}
    assert Counter(map(digest,r['exact_original_remaining_operands'])) == Counter(digest(b['remaining_operand']) for b in related)
    assert r['individual_new_receiver_tests'] and not r['original_target_probe_executed']
    assert not r['full_parent_closed'] and r['shared_component_not_independent_example']
    assert r['automatic_promotions'] == 0

parents = read(AN / 'parent-passes-v1.json')['rows']
qs = {r['commitment_id']: r for r in assignment['questions']}
assert len(parents) == 17 and {r['commitment_id'] for r in parents} == set(assignment['parent_ids'])
for r in parents:
    q = qs[r['commitment_id']]
    assert r['original_parent_record_sha256'] == digest(q)
    assert r['original_question'] == q['question']
    assert r['original_completion_test'] == q['completion_test']
    assert set(r['incidence_indices']) == {j for j,b in enumerate(bindings) if b['commitment_id'] == r['commitment_id']}
    assert r['receiver_specific_new_probe'] and r['missing_original_operand']
    assert not r['broad_parent_closed'] and r['automatic_promotions'] == 0

source_assignment = read(ROOT / 'source-actions-analytic-v1.json')['source_actions']
actions = read(AN / 'source-action-passes-v1.json')['rows']
assert len(actions) == len(source_assignment) == 12
for j, (r, b) in enumerate(zip(actions, source_assignment)):
    assert r['literal_action'] == b['literal_action']
    assert r['commitment_id'] == b['parent']
    assert r['literal_original_action_ref']['canonical_sha256'] == digest(b)
    assert r['literal_original_action_ref']['json_pointer'] == '/source_actions/' + str(j)
    assert not r['source_action_closed'] and not r['original_target_probe_executed']
    assert r['next_probe'] and r['missing_operand'] and r['source_hypotheses_and_full_original_guards_retained']
    assert r['automatic_promotions'] == 0

sources = read(AN / 'source-readings-v1.json')
for r in rows:
    for i in r['fresh_source_range_indices']:
        assert 0 <= i < len(sources['rows']) and sources['rows'][i]['native_literal_range_read']
for r in facets:
    for i in r['fresh_native_source_range_indices']:
        assert 0 <= i < len(sources['rows']) and sources['rows'][i]['native_literal_range_read']
for r in actions:
    for i in r['actual_native_range_reads']:
        assert 0 <= i < len(sources['rows']) and sources['rows'][i]['native_literal_range_read']
for foundation in sources['primary_foundations']:
    check_pin(foundation['pdf'])
    if 'root_foundation' in foundation: check_pin(foundation['root_foundation'])
for r in sources['rows']:
    if '2609.30014' in r['file']['path']:
        check_pin(r['file'])

exact = dec(read(AN / 'exact-checks-v1.json'))
qs = exact['rational_schur']['qs']
rp = max(sum(qs[abs(i-j)] for j in range(7) if i != j) for i in range(7))
assert rp == F(49,144)
matrix = [[F(1) if i == j else qs[abs(i-j)]/rp for j in range(7)] for i in range(7)]
# An independent rational LDL decomposition, unlike author's all-principal-minor enumeration.
L = [[F(i==j) for j in range(7)] for i in range(7)]
ds = []
for i in range(7):
    di = matrix[i][i] - sum(L[i][k]**2*ds[k] for k in range(i))
    assert di > 0
    ds.append(di)
    for j in range(i+1,7):
        L[j][i] = (matrix[j][i]-sum(L[j][k]*L[i][k]*ds[k] for k in range(i)))/di
assert all(matrix[i][j] == sum(L[i][k]*ds[k]*L[j][k] for k in range(7)) for i in range(7) for j in range(7))
# A genuinely singular rank-two Toeplitz Gram family attacks well-definedness.
v = [(F(1), F(0))]
for d in range(6):
    x,y = v[-1]
    v.append((F(3,5)*x-F(4,5)*y, F(4,5)*x+F(3,5)*y))
dot = lambda a,b: sum(x*y for x,y in zip(a,b))
assert all(dot(v[i],v[j]) == v[abs(i-j)][0] for i in range(7) for j in range(7))
assert all(dot(v[i],v[j]) == dot(v[i+1],v[j+1]) for i in range(6) for j in range(6))
assert all(dot(a,a) == 1 for a in v)
assert F(2,9)*(1+F(1,16)+F(1,81)) == F(1393,5832)

schedule_rows = []
for s in exact['rational_inverse_Mellin_schedules']:
    x = s['input']; u0,U,r,delta = (x[k] for k in ('u0','U','r','error'))
    eps,T,n,h,p0,cut = (s[k] for k in ('eps','T','n','h','p0','spectral_cutoff'))
    assert 0 < r < p0 < u0/2 and 0 < eps < 1 and T >= 1
    assert h == (T-eps)/n and h <= 1 and n >= 1
    # All chosen cutoffs are dyadic; integer exponents are rederived exactly.
    ell = cut.bit_length()-1
    assert cut == 2**ell
    def pow2(q):
        assert q.denominator == 1
        return F(2**q.numerator) if q >= 0 else F(1,2**(-q.numerator))
    cutr = pow2(F(ell)*r)
    eta = delta*r/(54*U*cutr)
    m = eps.denominator.bit_length()-1
    assert eps == F(1,2**m)
    lower = eps/2*(1+F(3,4)*cut+2*m+2)
    upper = F(3*cut,8*T*T*2**T)
    deriv = F(3,8)*cut/eps**2 + 1/eps
    rect = deriv*(T-eps)**2/(2*n)
    shape = u0/2*(1-eps-F(1,2**T))
    ca,cs = 6**ceil(U),3**ceil(7*U)
    ta = ca*pow2(F(ell)*(r-u0/2))/(u0/2-r)
    ts = cs*pow2(F(ell)*(r-p0))/(p0-r)
    compact = U*eta*cutr/r
    whole = 18*(compact+ta+ts)
    assert eta == s['exponent_tolerance']
    assert shape == s['atomic_shape_floor'] and shape >= p0
    assert lower+upper+rect == s['certified_exponent_bound']
    assert max(lower,upper,rect) <= eta/3
    assert ta == s['actual_tail_bound'] and ts == s['atomic_tail_bound']
    assert ta <= delta/54 and ts <= delta/54 and compact <= delta/54
    assert whole == s['whole_inverse_moment_error_bound'] and whole <= delta
    schedule_rows.append({'input': x, 'n_decimal_digits': len(str(n)), 'all_guards': 'PASS', 'materialized_atoms': 0})
atoms = exact['instantiated64atom_parameters']
assert len(atoms['atoms']) == atoms['n'] == 64
assert atoms['h'] == (atoms['T']-atoms['eps'])/64
for j,a in enumerate(atoms['atoms']):
    assert a['t'] == atoms['eps']+j*atoms['h'] > 0
    assert a['c'] == F(3,4)/a['t']**2 > 0
assert atoms['shape_floor'] == F(7,4) > atoms['p0'] > atoms['r']

# Independent direct path enumeration on an extra horizon N=4.
def red(word):
    z=[]
    for t in word:
        if z and z[-1] == -t: z.pop()
        else: z.append(t)
    return tuple(z)
def ball(n):
    return {w for k in range(n+1) for w in product((1,-1,2,-2),repeat=k) if red(w)==w}
def paths(n,k):
    full,inside=Counter(),Counter()
    for steps in product((1,-1,2,-2),repeat=k):
        word=(); ok=True
        for t in steps:
            word=red((t,)+word)
            if len(word)>n:ok=False
        full[word]+=1
        if ok: inside[word]+=1
    return full,inside
free_rows=[]
for N in (1,2,3,4):
    words = ball(N); d=len(words)
    assert d == 2*3**N-1
    edges = sum(red((a,)+w) in words for w in words for a in (1,-1,2,-2))//2
    assert edges == d-1
    count = sum(red((1,)+w) in words for w in words)
    assert count == 3**N-1
    factor=F(count,d)
    uniform=F(2*edges,16*d)
    assert uniform == F(d-1,8*d) and F(1,4)-uniform == F(d+1,8*d)
    # Exhaustive step tuples differ from the author's merged-vector iteration.
    f,b=paths(N,N); assert f==b
    f,b=paths(N,N+1); assert f[(1,)*(N+1)]==1 and not b[(1,)*(N+1)]
    if N <= 3:
        f,b=paths(N,2*N+1); assert f[()]==b[()]
        f,b=paths(N,2*N+2); assert f[()]>b[()]
    free_rows.append({'N':N,'dimension':d,'edges':edges,'first_generator_intersection':count,
                      'roundtrip_factor':factor,'operator_and_L2_error':1-factor,
                      'uniform_second_moment':uniform,'cyclic_second_moment':F(1,4)})

receipt = {'schema':'Theory371FreshAnalyticReviewExactReceipt-v1','status':'PASS',
    'automatic_promotions':0,'Source_services':0,'native_target_executions':0,
    'author_checker_reexecutions':0,'historic_campaign_replays':0,
    'literal_coverage':{'bindings':502,'facets':158,'parents':17,'source_actions':12,
      'all_guards_remaining_operands_prior_receivers_equal':True,'all_original_scope_pending':True},
    'input_manifest_pins_verified':len(advisory['artifacts'])+2,
    'schur_independent_LDL_positive_pivots':ds,
    'singular_Gram_control':{'rank':2,'dimension':7,'exact_shifted_Gram_checks':36,'status':'PASS'},
    'actual_clock_p4_upper':F(1393,5832),'rational_schedules':schedule_rows,
    'actual64atom_parameters':'PASS; symbolic positive exp weights; no practical error claim',
    'free_direct_path_enumeration':free_rows,
    'bounds':'Finite exact checks do not prove imported analytic foundations, normal CP, or native adapters.'}
(OUT/'exact-review-v1.json').write_text(json.dumps(enc(receipt),indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','coverage':[502,158,17,12],'schedules_n_digits':[r['n_decimal_digits'] for r in schedule_rows],
                  'new_free_horizon':4,'receipt':pin(OUT/'exact-review-v1.json')}))
