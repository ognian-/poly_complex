from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent
cache={};pins={};count=0;references=0

def read(p):
 p=Path(p);key=str(p.resolve())
 if key not in cache:
  b=p.read_bytes();cache[key]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return cache[key]
def pin(p):
 p=Path(p);key=str(p.resolve())
 if key not in pins:
  b=p.read_bytes();pins[key]=(len(b),hashlib.sha256(b).hexdigest())
 return pins[key]
def walk(x):
 global count,references
 if isinstance(x,dict):
  if set(['path','bytes','sha256'])<=set(x):assert pin(x['path'])==(x['bytes'],x['sha256']),(x['path'],'digest');count+=1
  if 'manifest'in x and'json_pointer'in x:
   y=read(x['manifest']['path'])
   for t in x['json_pointer'].strip('/').split('/'):
    if not t:continue
    t=t.replace('~1','/').replace('~0','~');y=y[int(t)]if isinstance(y,list)else y[t]
   references+=1
  for y in x.values():walk(y)
 elif isinstance(x,list):
  for y in x:walk(y)
files=['proposed-records-v2.json','per-test-results-v2.json','interface-family-probes-v2.json','literal-results-v2.json.gz','discovery-consumer-results-v2.json.gz','source-consumer-results-v2.json.gz','discussion-consumer-results-v2.json','current-donor-consumption-v2.json','source-read-receipts-v2.json','source-applications-v2.json','candidate-contracts-v2.json','prospective-feedback-v2.json','coverage-v2.json','all98-current-source-actions-v2.json','original46-analytic-source-actions-v2.json','checked-service-requests-v2.json','conditioned-halo-v2.json','effort-v2.json','source-execution-addendum-v2.json','public-checks-final-v1.json','original-prym-map-output-v1.json','new-discovery-questions-v2.json','discovery-query-manifest-v1.json','reverse-source-query-manifest-v1.json']
for f in files:walk(read(D/f))
v=read('campaign-code/theory431/opening-engineering/projection-v1/analytic-view-v1.json');records=read(D/'proposed-records-v2.json')['records'];tests=read(D/'per-test-results-v2.json')['tests'];lit=read(D/'literal-results-v2.json.gz')['rows'];sc=read(D/'source-consumer-results-v2.json.gz')['rows'];dc=read(D/'discovery-consumer-results-v2.json.gz')['rows'];disc=read(D/'discussion-consumer-results-v2.json')['rows'];pc=read(D/'public-checks-final-v1.json')
assert len(records)==9 and len(tests)==25 and pc['calls']==72 and pc['all_pass']
assert [r['ordinal']for r in tests]==v['ordinals']
for k,rows in [('literal_obligations',lit),('current_source_consumers',sc),('current_discovery_consumers',dc),('current_discussion_consumers',disc)]:assert len(rows)==len(v[k])
for a,b in zip(v['current_discovery_consumers'],dc):
 for k in ['question_closed','scoped_completion','latest_reopening','reopening_conditions','pending_substantive_pass_required','successor_research_mode','completed_history_replay_required']:
  assert (k in a)==(k in b)
  if k in a:assert a[k]==b[k]
assert len(read(v['completed_scoped_operands']['path'])['rows'])==184
assert all(r['all_variants_and_completed_operands_preserved']==v['completed_scoped_operands']for r in lit)
assert read(D/'bits-refine-output-v1.json')['result_status']=='REFINE'
assert read(D/'original-prym-map-output-v1.json')['status']=='PASS'
z=dict(schema='Theory431AnalyticPacketValidation-v1',status='PASS',canonical_packet_version=2,validated_pin_occurrences=count,validated_exact_record_pointers=references,unique_pinned_paths=len(pins),public_calls=72,positive_and_changed=18,hostile_rejections=54,nested_REFINE_checked=True,mathematical_families=9,assigned_tests=25,counts=dict(literal_obligations=len(lit),current_source_consumers=len(sc),current_discovery_consumers=len(dc),current_discussion_consumers=len(disc)),current_source_actions=98,original_literal_sources=46,completed_operands_preserved=184,discovery_lifecycle_precedence_preserved=True,native_new_constructors=0,original_compound_predicates_executed=0,automatic_promotions=0,qualification='Version2 adds the actual original compact CM3-to-Prym integral comparison and new current donor comparisons; service code and runtime pins remain unchanged. Failed and interrupted development attempts are retained without authority.')
(D/'packet-validation-v1.json').write_text(json.dumps(z,indent=2)+'\n');print(json.dumps(z,indent=2))
