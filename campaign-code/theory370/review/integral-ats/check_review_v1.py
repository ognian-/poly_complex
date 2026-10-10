"""Independent evidence binding and native-coordinate review; writes only here.

This is an explicit requested admission audit, not an activity replay.  Native
incidence/address formulas are reconstructed without importing producer code.
"""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product, combinations
from collections import defaultdict
from functools import lru_cache
import gzip, hashlib, json

R = Path(__file__).resolve().parents[4]
O = Path(__file__).resolve().parent
I = R / 'campaign-code/theory370/integral-history'

def read(p):
    p = Path(p)
    return json.load(gzip.open(p, 'rt') if p.suffix == '.gz' else p.open())

def pin(p):
    p = Path(p)
    return dict(path=str(p.relative_to(R)), bytes=p.stat().st_size,
                sha256=hashlib.sha256(p.read_bytes()).hexdigest())

def canonical(d):
    return json.dumps(d, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()

manifest = read(I / 'final-advisory-manifest-v3.json')
assert pin(I/'final-advisory-manifest-v3.json')['sha256'] == '7e941821b5cda1df37b9ffcb86c36ed40a2b3061fd662935cfc4d19541b19927'
pins = []
for k in ['closure_check','conditioned_two_clients','individual_feedback','literal_conservation',
          'primary_proof','literal_clock_full_proof','late_complete_proposal','late_question_freeze',
          'development_history','persistent_followups']:
    p = manifest[k]; assert pin(R/p['path']) == p; pins.append(p)
for p in manifest['receipts']:
    assert pin(R/p['path']) == p; pins.append(p)

A = read(R/'campaign-code/theory370/root/assignment-integral-history-v1.json')
C = read(I/'complete-literal-assignment-conservation-v1.json.gz')
F = read(I/'individual-investigations-and-bindings-v1.json.gz')
assert canonical(A) == canonical(C)
assert len(A['facets']) == len(set(A['facets'])) == 163
assert len(A['incidences']) == len(F['exact_binding_feedback']) == 472
assert len(A['parents']) == len(A['parent_ids']) == len(F['parent_feedback']) == 30
assert len(A['source_actions']) == 22
assert set(A['facets']) == {r['facet_id'] for r in F['individual_facet_investigations']}
assert len({r['new_operand_and_actual_attempt'] for r in F['individual_facet_investigations']}) == 163
assert {r['commitment_id'] for r in F['parent_feedback']} == set(A['parent_ids'])
for x, y in zip(A['incidences'], F['exact_binding_feedback']):
    assert x == y['literal_incidence']
    assert x['guards'] == y['literal_guards_after']
    assert x['remaining_operand'] == y['literal_remaining_operand_after']
    assert x['prior_receiver'] == y['prior_receiver_after']
    assert not y['broader_parent_closed']
    z = F['individual_facet_investigations'][y['facet_investigation_index']]
    assert z['facet_id'] == x['facet_id']
for x, y in zip(A['parents'], F['parent_feedback']):
    assert x['commitment_id'] == y['commitment_id']
    assert x['question'] == y['exact_original_question']
    assert x['completion_test'] == y['exact_original_completion_test']
    assert hashlib.sha256(canonical(x)).hexdigest() == y['literal_original_parent_ref']['canonical_sha256']
S = read(I/'source-action-test-feedback-v2.json')
assert [r['source_action_index'] for r in S['actions']] == list(range(22))
assert [r['full_literal_source_action'] for r in S['actions']] == A['source_actions']
H = read(I/'conditioned-discrete-Lie-condensed-perfectoid-eight-hard-v1.json')
hard = [h for c in H['clients'] for h in c['hard_obligation_passes']]
assert len(hard) == 8 and H['hard_gate_changes'] == H['standing_native_calls'] == 0
for h in hard:
    assert not h['native_discharge'] and h['hard_gate_status_after'] == 'open'
    assert h['native_operand_debt_after'] == h['literal_frozen_hard_obligation']['native_operand_debt']

V = list(product(range(3), repeat=4)); axes = [list(combinations(range(4), n)) for n in range(5)]
VI = {v:i for i,v in enumerate(V)}
def decode(n,a):
    v,s = divmod(a,len(axes[n])); return V[v],axes[n][s]
def address(v,I):
    return VI[v]*len(axes[len(I)])+axes[len(I)].index(I)
def tidy(d):
    return {k:v for k,v in d.items() if v}
def boundary(n,a):
    v,I=decode(n,a); d=defaultdict(int)
    for j,k in enumerate(I):
        J=I[:j]+I[j+1:]; w=tuple((x+(i==k))%3 for i,x in enumerate(v))
        d[address(w,J)]+=(-1)**j; d[address(v,J)]-=(-1)**j
    return tidy(d)
def pairing(f,c):
    return sum((f.get(k,Q(0))*v for k,v in c.items()),Q(0))
cycles=[boundary(4,a) for a in range(81)]
for I3 in axes[3]:
    cycles.append({address(tuple(dict(zip(I3,p)).get(i,0) for i in range(4)),I3):1
                   for p in product(range(3),repeat=3)})
W = read(I/'native-work2-sharp-rays-receipt-v1.json')
work=[]
for row in W['rows']:
    base,f,g,h,c=[{a:Q(v) for a,v in row[k]} for k in ['base','f','g','h','dual_cycle']]
    assert all(v.denominator==1 for v in c.values())
    dc=defaultdict(Q)
    for a,v in c.items():
        for b,w in boundary(3,a).items(): dc[b]+=v*w
    assert not tidy(dc)
    for a in range(324): assert f.get(a,0)+pairing(h,boundary(3,a)) == g.get(a,0)
    assert [pairing(f,t) for t in cycles] == [pairing(g,t) for t in cycles]
    phase=abs(pairing(base,c)); norm=sum(abs(v) for v in c.values())
    scale=Q(row['scale']); radius=max(abs(v) for v in g.values())
    assert phase>0 and norm==row['dual_l1']
    assert radius==scale*phase/norm==Q(row['exact_upper'])
    assert Q(row['ray_scale_interval'][1])==Q(1,2)/phase
    work.append(dict(facet=row['facet_id'], radius=str(radius), dual_l1=int(norm),
                     ray_end=str(Q(1,2)/phase), stored_g_zero_periods=all(pairing(g,t)==0 for t in cycles)))

Jr=read(I/'native-singular-triangulation-receipt-v2.json')
def canon(vs):
    shift=tuple(3*(x//3) for x in vs[0]); return tuple(tuple(x-y for x,y in zip(v,shift)) for v in vs)
J={(r['degree'],r['address']):{tuple(map(tuple,t['vertices'])):t['coefficient'] for t in r['affine_simplex_lifts']}
   for r in Jr['columns']}
assert len(J)==1215
bc=seams=eq=0
for (n,a),j in J.items():
    v,I3=decode(n,a)
    seams+=any(v[k]==2 for k in I3)
    if n:
        left,right=defaultdict(int),defaultdict(int)
        for vs,w in j.items():
            for k in range(n+1): left[canon(vs[:k]+vs[k+1:])]+=w*(-1)**k
        for b,w in boundary(n,a).items():
            for vs,t in J[(n-1,b)].items():right[vs]+=w*t
        assert tidy(left)==tidy(right);bc+=1
    for k in range(4):
        v2=tuple((x+(i==k))%3 for i,x in enumerate(v))
        shifted={canon(tuple(tuple(x+(i==k) for i,x in enumerate(w)) for w in vs)):t for vs,t in j.items()}
        assert shifted==J[(n,address(v2,I3))];eq+=1
assert (bc,seams,eq)==(1134,606,4860)

def dag_check(d):
    ns=d['nodes']
    for i,n in enumerate(ns):
        assert n['op'] in ['S','constant','input']
        if n['op']=='S': assert len(n['args'])==2 and all(type(a)is int and 0<=a<i for a in n['args'])
        if n['op']=='constant':assert n['args']==[1]
    @lru_cache(None)
    def reach(a):
        s={a}
        if ns[a]['op']=='S':
            for b in ns[a]['args']:s|=reach(b)
        return s
    @lru_cache(None)
    def tree(a):
        return 1+sum(tree(b) for b in ns[a]['args']) if ns[a]['op']=='S' else 0
    return ns,reach,tree
E=read(I/'clean-real-eml-receipt-v1.json'); ns,reach,tree=dag_check(E)
assert len(ns)==1198 and len(E['targets'])==17
mult=E['targets']['multiplication']
assert sum(ns[a]['op']=='S' for a in reach(mult))==467 and tree(mult)==1076753
K=read(I/'literal-clock-EML-approximation-receipt-v1.json'); ns,_,_=dag_check(K)
seen=set();stack=list(K['targets'].values())
while stack:
    a=stack.pop()
    if a in seen:continue
    seen.add(a)
    if ns[a]['op']=='S':stack+=ns[a]['args']
assert len(ns)==37471 and sum(ns[a]['op']=='S' for a in seen)==37468
a,b,h=Q(K['parameters']['a']),Q(K['parameters']['b']),Q(K['parameters']['mesh'])
for j,t in enumerate(K['atoms']):
    mid=a+(Q(j)+Q(1,2))*h
    assert Q(t['midpoint'])==mid and Q(t['scale'])==Q(3,4)/mid**2
    assert Q(t['positive_weight_prefactor'])==h/2

M=read(I/'signed-matrix-AST-receipt-v1.json')
al={'identity':Q(1),'signed_average':Q(0),'clock_a13':Q(1,3),'clock_a25':Q(2,5),
    'composed_a215':Q(2,15),'direct_a215':Q(2,15)}
assert len(M['maps'])==6 and len(M['hostiles'])==7
for m in M['maps']:
    alpha=al[m['name']];assert len(m['images'])==49
    for r in m['images']:
        i,j=r['matrix_unit'];B=[[Q(v) for v in row] for row in r['image']]
        assert B==[[alpha*int((k,l)==(i,j))+(1-alpha)*Q(int(i==j and k==l),7)
                    for l in range(7)] for k in range(7)]
    assert m['unital'] and m['trace_preserving']
cost=M['maps'][4]['primitive_cost_per_supplied_matrix']
assert cost==dict(complex_multiply=247156,complex_add=214032)
assert M['equal_budget_orders']['checker_calls_each']==6
T=read(R/'campaign-code/theory369/trajectory/model-card-v3.json')
assert T['effective_training_sample_size']==T['eligible_mathematical_training_episodes']==0
assert not T['readiness_gate'] and not T['trained'] and not T['RL']

SR=read(I/'source-reading-completion-v1.json')
for p in SR['files']:
    q=R/p['path'];assert hashlib.sha256(q.read_bytes()).hexdigest()==p['sha256']
assert SR['primary_file_count']==23 and SR['exact_action_anchors']==45

out=dict(schema='Theory370IntegralATSSkepticalIndependentChecks-v1',status='PASS',
         explicit_admission_audit=True, producer_programs_reexecuted=0,
         manifest_pin=pin(I/'final-advisory-manifest-v3.json'), frozen_pins_checked=pins,
         literal_coverage=dict(parents=30,facets=163,incidences=472,source_actions=22,
              all_assignment_records_canonically_equal=True,all_parent_questions_completion_tests_equal=True,
              all_guards_remaining_operands_prior_receivers_equal=True, all_broad_parents_pending=True),
         conditioned_halo=dict(hard_obligations=8,discharges=0,standing_native_calls=0),
         native_J=dict(total_cells=1215,boundary_columns=bc,seams=seams,finite_equivariance_squares=eq,no_C4=True),
         work2=dict(exact_rays=14,rows=work,necessary_notation='stored g is residual; admissible g=0,h=-stored h'),
         clean_EML=dict(targets=17,nodes=1198,multiply_reachable_S=467,multiply_tree_S=1076753),
         clock_EML=dict(nodes=37471,reachable_S=37468,atoms=16,rule='midpoint',a=str(a),b=str(b),h=str(h)),
         signed_AST=dict(fixed_maps=6,matrix_units=294,hostile_examples=7,composed_dense_cost=cost,
                         prototype_families=1,admissible_training_ESS=0,checker_calls_each=6),
         source_pins=dict(primary_files=23,action_anchors=45,imports_independently_certified=False),
         cumulative_ATS_model_card=pin(R/'campaign-code/theory369/trajectory/model-card-v3.json'),
         compared_latest_clock_proof=pin(R/'campaign-code/theory370/root/EML-Gamma-finite-expression-and-certified-limit-v1.md'),
         automatic_promotions=0, authoritative_mutations=0)
(O/'independent-checks-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in out.items() if k in ['status','literal_coverage','native_J','signed_AST']}))
