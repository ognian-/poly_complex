"""Conservation/referral audit; it never executes successor mathematics."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json,sys
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
P='campaign-code/theory384/successor-prep/'
def read(x):return json.loads((R/x).read_bytes())
def pin(x):
 b=(R/x).read_bytes();return dict(path=x,bytes=len(b),sha256=sha256(b).hexdigest())
def resolve(x):
 v=read(x['manifest']['path'])
 for bit in x['json_pointer'].strip('/').split('/'):
  k=bit.replace('~1','/').replace('~0','~');v=v[int(k)] if isinstance(v,list) else v[k]
 return v
sys.path.insert(0,str(R/'campaign-code/theory381-385/continuation-prep'))
from read_inventory_v1 import Adapter
a=Adapter(str(R/'campaign-code/theory384/continuity-prep/adapter-input-v1.json'))
p=read(P+'next-tests-v1.json');w=read(P+'whole-view-assignment-v1.json')
root=read('campaign-code/theory384/root/successor-input-pins-v1.json')
for x in p['inputs']+[p['whole_view_assignments']]+list(root['inputs'].values()):assert pin(x['path'])==x,x['path']
assert root['root_adjudicated'] is True and not p['pending_root_inputs'] and not p['pending_review_inputs']
assert len(p['tests'])==38 and len({x['id'] for x in p['tests']})==38
assert {x for t in p['tests'] for x in t['predecessor_test_ids']}=={t['id'] for t in a.portfolio['tests']}
records=read(root['inputs']['selected-records-input-v1']['path'])['records']
assert len(records)==32 and {x for t in p['tests'] for x in t['consumes_record_ids']}=={r['id'] for r in records}
assert {x['commitment_id'] for x in w['parent_assignments']}==set(a.parents)
assert all(x['concrete_changed_input_pass'] and x['every_operative_binding_requires_substantive_receiver_pass'] for x in w['parent_assignments'])
expected={a.pair(x) for x in a.inventory['incidences'] if x['operative_assignment_required']}
actual={a.pair(x) for x in w['operative_binding_assignments']}
assert expected==actual and len(actual)==2298 and len({f for c,f in actual})==557
coverage=read(root['inputs']['complete-receiver-coverage-v1']['path'])
for row in w['operative_binding_assignments']:
 i=int(row['current_residual_ref']['json_pointer'].split('/')[2]);cr=coverage['rows'][i]
 assert a.pair(cr)==a.pair(row)
 assert row['current_residual_campaign']==384
 assert row['current_residual_ref']['manifest']==root['inputs']['complete-receiver-coverage-v1']
 e=a.inventory['incidences'][row['operative_incidence_index']]
 assert row['all_historical_context_indices']==e['context_indices']
 assert row['every_literal_completion_test_and_residual_must_receive_a_substantive_pass']
 assert row['parent_or_family_context_does_not_count_as_binding_execution']
assert len(a.contexts)==5307 and w['all5307_historical_contexts']==a.inventory['context_occurrences']
assert len(w['source_action_assignments'])==46
for x in w['source_action_assignments']:assert x['original_action_ref']==a.actions[x['inventory_ordinal']]['full_action_ref']
assert len(w['completed_whole_inputs']['assignments'])==86
life=read(root['inputs']['local-debt-lifecycle-v1']['path'])
assert len(life['completed_bindings'])==86 and life['new_completed_scoped_clauses']==32
q=read(p['additive_analytic_source_qualifications']['path'])['qualifications']
qm={a.pair(x):x for x in q};assert len(qm)==165
qualified=[x for x in w['operative_binding_assignments'] if x.get('additive_source_qualifications')]
assert {a.pair(x) for x in qualified}==set(qm)
for x in qualified:
 assert x['original_family_and_literal_residual_preserved']
 assert x['mandatory_additive_source_obligation']==qm[a.pair(x)]['mandatory_qualification']
 assert len(x['additive_source_qualifications'])==1
 assert resolve(x['additive_source_qualifications'][0])==qm[a.pair(x)]
for ordinal,ident,count in [(6,'original-weakstar-complex-sector-source-action6',97),(39,'original-entropy-production-energy-source-action39',68)]:
 test=next(t for t in p['tests'] if t['id']==ident)
 needed={a.pair(x) for x in q if x['retained_source_action_ordinal']==ordinal}
 assert len(needed)==count and needed<={a.pair(b) for b in test['existing_bindings']}
effort=p['protected_effort']
assert sum(Fraction(str(x['substantive'])) for x in effort['allocation'])==58
assert sum(Fraction(str(x['protected_implementation'])) for x in effort['allocation'])==Fraction(37,2)
assert Fraction(37,116)>=Fraction(effort['minimum_fraction'])
assert all(t['status']=='advisory-next-attempt-not-executed' and t['automatic_promotions']==0 for t in p['tests'])
assert p['whole_binding_closures']==0 and p['automatic_promotions']==0
qual=read(P+'root-adoption-qualifications-v1.json')
assert qual['base_portfolio']==pin(P+'next-tests-v1.json')
ids={t['id'] for t in p['tests']};assert set(qual['required_test_overrides'])<=ids
for ident in ['october3-k3-actual-perfect-complex-on-e512','k3-mukai-clifford-exact-composition-target','k3-ext2-obstruction-and-object-floer-deformation']:
 assert ident in ids and ident in qual['required_test_overrides']
assert qual['top_level_overrides']['source_chapter_plan']==pin(P+'k3-source-chapter-plan-v1.json')
report=dict(schema='Theory384SuccessorFinalAudit-v1',status='PASS',tests=38,current_root_scoped_clauses=32,predecessor_test_lineages=33,parents=63,facets=557,bindings=2298,literal_actions=46,historical_contexts=5307,completed_whole_inputs=86,additive_analytic_qualifications=165,source6_bindings=97,source39_bindings=68,required_k3_source_qualifications=3,root_pins_verified=True,full_frontier_conserved=True,mathematical_execution_claimed=False,native_composition_claimed=False,automatic_promotions=0,portfolio=pin(P+'next-tests-v1.json'),assignment=pin(P+'whole-view-assignment-v1.json'),required_root_adoption_qualifications=pin(P+'root-adoption-qualifications-v1.json'))
raw=(json.dumps(report,sort_keys=True,separators=(',',':'))+'\n').encode();t=O/'final-audit-v1.json';assert not t.exists() or t.read_bytes()==raw;t.write_bytes(raw)
print(json.dumps(report,sort_keys=True))
