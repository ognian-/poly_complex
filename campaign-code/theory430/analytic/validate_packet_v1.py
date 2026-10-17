"""Read-only validation of the final analytic packet and its exact dependencies."""
from pathlib import Path
import gzip, hashlib, json
D=Path(__file__).parent
def read(p):
 p=Path(p); b=p.read_bytes()
 return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
pins=0
pin_cache={}
def check_pins(x):
 global pins
 if isinstance(x,dict):
  if {'path','sha256','bytes'}<=set(x):
   p=Path(x['path'])
   if str(p) not in pin_cache:
    b=p.read_bytes();pin_cache[str(p)]=(len(b),hashlib.sha256(b).hexdigest())
   assert pin_cache[str(p)]==(x['bytes'],x['sha256']),str(p)
   pins+=1
  for v in x.values():check_pins(v)
 elif isinstance(x,list):
  for v in x:check_pins(v)
V=read('campaign-code/theory430/opening-engineering/projection-v1/analytic-view-v1.json')
names=['runtime-inputs-v1.json','proposed-records-v1.json','candidate-contracts-v1.json',
 'per-test-results-v1.json','interface-family-probes-v1.json','literal-results-v1.json.gz',
 'source-consumer-results-v1.json.gz','discovery-consumer-results-v1.json.gz',
 'discussion-consumer-results-v1.json','source-read-receipts-v1.json',
 'current-donor-consumption-v1.json','source-applications-v1.json','prospective-feedback-v1.json',
 'new-discovery-questions-v1.json','coverage-v1.json','original46-analytic-source-actions-v1.json']
for n in names:check_pins(read(D/n))
P=read(D/'public-checks-v3.json')
assert P['calls']==72 and P['positive_count']==18 and P['all_pass']
assert len(P['rows'])==72 and all(r['PASS'] for r in P['rows'])
for r in P['rows']:
 o=read(r['output']); assert o['status']==('PASS' if r['expected_positive'] else 'REJECT')
 assert r['returncode']==(0 if r['expected_positive'] else 2)
R=read(D/'proposed-records-v1.json')['records'];assert len(R)==9
assert all(not r['native_composable'] and not r['root_adjudicated'] and not r['full_parent_closed'] for r in R)
T=read(D/'per-test-results-v1.json')['tests'];assert [t['ordinal'] for t in T]==V['ordinals'] and len(T)==25
counts={}
for out,src,n in [('literal-results-v1.json.gz','literal_obligations',1450),
 ('source-consumer-results-v1.json.gz','current_source_consumers',393),
 ('discovery-consumer-results-v1.json.gz','current_discovery_consumers',2438),
 ('discussion-consumer-results-v1.json','current_discussion_consumers',3)]:
 rows=read(D/out)['rows'];assert len(rows)==len(V[src])==n;counts[src]=n
 if src=='current_discovery_consumers':
  for a,b in zip(rows,V[src]):
   assert a['question_id']==b['discovery_id'] and a['consumer_test_ordinal']==b['consumer_test_ordinal']
   for k in ['question_closed','scoped_completion','latest_reopening','reopening_conditions','pending_substantive_pass_required','successor_research_mode','completed_history_replay_required']:
    assert a[k]==b.get(k),(a['question_id'],k)
completed=read(D/'opening-completed-operands-read-v1.json.gz');assert len(completed['rows'])==145
C=read(D/'coverage-v1.json');assert C['completed_scoped_operands']==V['completed_scoped_operands'] and C['completed_scoped_operand_count']==145
assert C['original_predicate_execution_count']==0 and C['source_execution_credit_from_consumer_rows']==0
E=read(D/'effort-v1.json');assert sum(c['minutes'] for c in E['components'])==E['substantive_agent_minutes_estimate']
assert sum(c['minutes'] for c in E['components'] if c['protected'])==E['protected_paper_to_execution_minutes_estimate']
assert .4<=E['protected_fraction_estimate']<=.45
z=dict(schema='Theory430AnalyticPacketValidation-v1',status='PASS',validated_pin_occurrences=pins,
 public_calls=72,positive_and_changed=18,hostile_rejections=54,mathematical_families=9,assigned_tests=25,
 counts=counts,completed_operands_preserved=145,discovery_lifecycle_precedence_preserved=True,
 native_new_constructors=0,original_compound_predicates_executed=0,automatic_promotions=0,
 canonical_public_round='v3',historical_qualification='v3 clarifies CM scale as differential scale and applies it to every arc output; scale-one original normalization is unchanged.')
(D/'packet-validation-v1.json').write_text(json.dumps(z,indent=2)+'\n')
print(json.dumps(z))
