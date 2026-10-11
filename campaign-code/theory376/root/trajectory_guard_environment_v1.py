"""Evaluation-only typed integer quotient admission against actual cell evidence.

No model, no training labels, no native atlas port. New proposed receiver/guard
combinations are checked against independently solved integer cellular systems.
"""
from pathlib import Path
import hashlib
import json

R = Path(__file__).resolve().parents[3]
OUT = R/'campaign-code/theory376/trajectory'
OUT.mkdir(exist_ok=True)
def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,x):
    b=canonical(x)+b'\n'
    (OUT/p).open('xb').write(b)
    return pin(str((OUT/p).relative_to(R)))
cp='campaign-code/theory376/root/general-grid-cellular-controls-v1.json'
controls=json.loads((R/cp).read_bytes())
assert controls['status']=='PASS'
families={f['N']:f for f in controls['families']}
def execute(action):
    if action['coefficient']!='Z':
        return dict(accepted=False,terminal='invalid',reason='Integral period construction does not infer a changed coefficient receiver.')
    if action['charge_guard']!='zero-at-every-atom':
        return dict(accepted=False,terminal='invalid',reason='Cocycle descent requires every top-cell boundary charge to vanish at each atom.')
    if action['target']=='original-Fold-full-tail-inverse':
        return dict(accepted=False,terminal='useful-partial',reason='This cell oracle supplies no original full-tail transition or inverse; named native map remains missing.')
    if action['target']!='invariant-integral-grid-cocycle':
        return dict(accepted=False,terminal='invalid',reason='Unknown receiver; no sort coercion.')
    n=action['N'];k=action['k'];h=action['H']
    if n not in families or k not in families[n]['vectors']:
        return dict(accepted=False,terminal='not-explored',reason='Outside frozen exact finite cellular evaluation table; not a negative label.')
    f=families[n];index=f['vectors'].index(k)
    row=next((r for r in f['rows'] if r['subgroup']==h),None)
    if row is None:
        return dict(accepted=False,terminal='invalid',reason='Supplied translations do not specify a subgroup in this complete frozen table.')
    feasible=row['cellular_feasible'][index]
    return dict(accepted=feasible,terminal='validated-scoped' if feasible else 'separator',
        reason='Exact Smith divisibility of the actual quotient cellular coboundary and compact-period equations.',
        cellular_evidence=pin(cp),N=n,subgroup_order=row['order'],profile=k,
        semantic_native_execution=False)
base=dict(N=3,coefficient='Z',charge_guard='zero-at-every-atom',target='invariant-integral-grid-cocycle')
hdiag=[[0,0,0,0],[1,1,0,0],[2,2,0,0]]
haxis=[[0,0,0,0],[1,0,0,0],[2,0,0,0]]
actions=[dict(base,k=[1,1,0,0],H=hdiag),
    dict(base,k=[1,1,0,0],H=haxis),
    dict(base,k=[1,1,0,0],H=hdiag,coefficient='Q'),
    dict(base,k=[1,1,0,0],H=hdiag,charge_guard='zero-in-expectation-only'),
    dict(base,k=[1,1,0,0],H=hdiag,target='original-Fold-full-tail-inverse'),
    dict(base,k=[27,0,0,0],H=[list(v) for v in sorted(tuple(v) for v in families[3]['rows'][-1]['subgroup'])])]
freeze=save('environment-freeze-v1.json',dict(schema='Theory376EvaluationEnvironmentFreeze-v1',
    actions=actions,evidence=pin(cp),code=pin(str(Path(__file__).relative_to(R))),
    baseline=pin('theory376-baseline.json'),configuration=pin('theory375-search-current-v1.json'),
    family='One quotient-torus integral-admission mathematical family',
    training_features=None,model_calls=0,automatic_promotions=0))
orders={'typed_symbolic_order':[0,5,4,1,2,3], 'uniform_fixed_seed_order':[3,1,5,2,4,0]}
runs=[]
for name,order in orders.items():
    events=[]
    for step,index in enumerate(order):
        state=dict(typed_action=actions[index],remaining_checker_budget=6-step,
                   visible_environment=freeze,learned_score=None)
        result=execute(actions[index])
        events.append(dict(state=state,state_hash=hashlib.sha256(canonical(state)).hexdigest(),
            action_index=index,checker_result=result,checker_calls=1,authority_mutation=False))
    runs.append(dict(policy=name,checker_budget=6,checker_calls=6,events=events))
assert all(sum(e['checker_result']['accepted'] for e in r['events'])==2 for r in runs)
assert all(sum(e['checker_result']['terminal']=='useful-partial' for e in r['events'])==1 for r in runs)
receipt=save('evaluation-v1.json',dict(schema='Theory376TypedTrajectoryEnvironmentEvaluation-v1',
    status='PASS-BOUNDED-IN-SAMPLE-DIAGNOSTIC',freeze=freeze,runs=runs,
    actual_model_calls=0,canonical_independent_families=1,training_effective_sample_size=0,
    raw_actions=6,independent_family_ESS=1,companion_receipts_are_not_independent_examples=True,
    hostile_abstention='All three changed receiver/integrality/atomwise-condition hostiles rejected; nonadmissible diagonal-profile coordinate subgroup separated exactly.',
    useful_partial='The grid cocycle construction retains the missing original Fold inverse as an explicit residual.',
    equal_checker_budget='Six per symbolic order. Identical exact outcomes; no learned quality or efficiency advantage measured.',
    temporal_holdout=dict(scored=False,reason='This new diagnostic was authored after discovery; no frozen pre-discovery trained policy.'),
    whole_lineage_holdout=dict(scored=False,reason='One mathematical family; no unrelated held-out model evaluation.'),
    leakage_audit='No training feature matrix; paths, claim IDs, equations and verdicts retained only as provenance. One family, not six independent training samples.',
    readiness_gate=False,training=False,return_conditioned_training=False,RL=False,
    native_atlas_ports_added=0,automatic_promotions=0))
print(json.dumps(dict(receipt=receipt,readiness=False,checker_calls=12)))
