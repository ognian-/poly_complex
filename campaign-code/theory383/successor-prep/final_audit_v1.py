"""Read-only structural audit of the final successor packet.

This verifies conservation and references, not the successor mathematics.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json
import sys

R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory381-385/continuation-prep'))
from read_inventory_v1 import Adapter

def load(path):return json.loads((R/path).read_bytes())
def pin(path):
    b=(R/path).read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

P='campaign-code/theory383/successor-prep/'
a=Adapter(str(R/'campaign-code/theory383/continuity-prep/adapter-input-v1.json'))
p=load(P+'next-tests-v1.json')
w=load(P+'whole-view-assignment-v1.json')
v=load(P+'validation-v1.json')
root=load(P+'root-input-pins-v1.json')
for x in p['inputs']+[p['whole_view_assignments']]+list(root['roles'].values()):
    assert pin(x['path'])==x,x['path']
assert not p['pending_root_inputs'] and not p['pending_review_inputs']
assert len(p['tests'])==33
assert {x for t in p['tests'] for x in t['predecessor_test_ids']}=={t['id'] for t in a.portfolio['tests']}
records=load(root['roles']['selected_records']['path'])['records']
assert {x for t in p['tests'] for x in t['consumes_record_ids']}=={r['id'] for r in records}
assert len(records)==28
assert {x['commitment_id'] for x in w['parent_assignments']}==set(a.parents)
assert all(x['concrete_changed_input_pass'] for x in w['parent_assignments'])
expected={a.pair(e) for e in a.inventory['incidences'] if e['operative_assignment_required']}
actual={(e['commitment_id'],e['facet_id']) for e in w['operative_binding_assignments']}
assert expected==actual and len(actual)==2298
assert len({fid for cid,fid in actual})==557
coverage=load(root['roles']['complete_coverage']['path'])
for row in w['operative_binding_assignments']:
    i=int(row['current_residual_ref']['json_pointer'].split('/')[2])
    cr=coverage['rows'][i]
    assert a.pair(cr)==a.pair(row)
    assert row['current_residual_campaign']==383
    assert row['current_residual_ref']['manifest']==root['roles']['complete_coverage']
    entry=a.inventory['incidences'][row['operative_incidence_index']]
    assert row['all_historical_context_indices']==entry['context_indices']
assert len(a.contexts)==5307 and w['all5307_historical_contexts']==a.inventory['context_occurrences']
assert len(w['source_action_assignments'])==46
for row in w['source_action_assignments']:
    assert row['original_action_ref']==a.actions[row['inventory_ordinal']]['full_action_ref']
assert len(w['completed_whole_inputs']['assignments'])==86
life=load(root['roles']['local_debt_lifecycle']['path'])
assert len(life['completed_bindings'])==86 and life['new_completed_scoped_clauses']==28
assert w['completed_whole_inputs']['current_lifecycle']==root['roles']['local_debt_lifecycle']
effort=p['protected_effort']
assert sum(r['substantive'] for r in effort['allocation'])==30
assert sum(r['protected_implementation'] for r in effort['allocation'])==10
assert Fraction(10,30)>=Fraction(effort['minimum_fraction'])
assert all(t['status']=='advisory-next-attempt-not-executed' and t['automatic_promotions']==0 for t in p['tests'])
assert p['whole_binding_closures']==0 and p['automatic_promotions']==0
ids={t['id'] for t in p['tests']}
for required in ['source376-all-seven-rule-control-state-validator',
        'cm11-a2-42-certified-integral-product-block','cm11-a3-211-certified-integral-product-block',
        'bar-to-x3-actual-power-chain-homotopy-and-higher-product',
        'ainf-derived-limit-specialization-cone-after-nonzero-ordinary-limit',
        'cm-nygaard-descent-and-actual-cm11-comparison']:
    assert required in ids,required
supp=load(P+'postchange-binding-supplement-v1.json')
later=load(supp['reviewed_change']['path'])
assert pin(supp['reviewed_change']['path'])==supp['reviewed_change']
assert len(supp['binding_assignments'])==70
assert {a.pair(x) for x in supp['binding_assignments']}=={a.pair(x) for x in later['affected_bindings']}
assert {a.pair(x) for x in supp['binding_assignments']}<=actual
assert supp['portfolio']==pin(P+'next-tests-v1.json')
for row in supp['binding_assignments']:
    i=int(row['current_theory383_receiver_ref']['json_pointer'].split('/')[2])
    assert a.pair(coverage['rows'][i])==a.pair(row)
    assert set(row['next_test_ids'])<=ids
report=dict(schema='Theory383SuccessorFinalAudit-v1',status='PASS',tests=33,
    records=28,predecessor_test_lineages=28,parents=63,facets=557,bindings=2298,
    literal_actions=46,historical_contexts=5307,completed_whole_inputs=86,
    explicit_postchange_history_binding_assignments=70,root_pins_verified=True,
    full_frontier_conserved=True,mathematical_execution_claimed=False,
    native_composition_claimed=False,automatic_promotions=0,
    portfolio=pin(P+'next-tests-v1.json'),assignment=pin(P+'whole-view-assignment-v1.json'),
    postchange_supplement=pin(P+'postchange-binding-supplement-v1.json'))
raw=(json.dumps(report,sort_keys=True,separators=(',',':'))+'\n').encode()
target=O/'final-audit-v1.json'
assert not target.exists() or target.read_bytes()==raw
target.write_bytes(raw)
print(json.dumps(report,sort_keys=True))
