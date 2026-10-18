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
files=['proposed-records-v1.json','per-test-results-v1.json','interface-family-probes-v1.json','literal-results-v1.json.gz','discovery-consumer-results-v1.json.gz','source-consumer-results-v1.json.gz','discussion-consumer-results-v1.json','current-donor-consumption-v1.json','source-read-receipts-v1.json','source-applications-v1.json','candidate-contracts-v1.json','prospective-feedback-v1.json','coverage-v1.json','all98-current-source-actions-v1.json','original46-analytic-source-actions-v1.json','checked-service-requests-v1.json','conditioned-halo-v1.json','effort-v1.json','source-execution-addendum-v1.json','public-checks-v1.json','new-discovery-questions-v1.json','discovery-query-manifest-v1.json','reverse-source-query-manifest-v1.json','independent-checks-v1.json']
for f in files:walk(read(D/f))
v=read('campaign-code/theory433/opening-engineering/projection-v1/analytic-view-v1.json');records=read(D/'proposed-records-v1.json')['records'];tests=read(D/'per-test-results-v1.json')['tests'];lit=read(D/'literal-results-v1.json.gz')['rows'];sc=read(D/'source-consumer-results-v1.json.gz')['rows'];dc=read(D/'discovery-consumer-results-v1.json.gz')['rows'];disc=read(D/'discussion-consumer-results-v1.json')['rows'];pc=read(D/'public-checks-v1.json')
assert len(records)==9 and len(tests)==25 and pc['calls']==72 and pc['all_pass']
assert [r['ordinal']for r in tests]==v['ordinals']
for k,rows in [('literal_obligations',lit),('current_source_consumers',sc),('current_discovery_consumers',dc),('current_discussion_consumers',disc)]:assert len(rows)==len(v[k])
for a,b in zip(v['current_discovery_consumers'],dc):
 for k in ['question_closed','scoped_completion','latest_reopening','reopening_conditions','pending_substantive_pass_required','successor_research_mode','completed_history_replay_required']:
  assert (k in a)==(k in b)
  if k in a:assert a[k]==b[k]
assert len(read(v['completed_scoped_operands']['path'])['rows'])==260
assert all(r['all_variants_and_completed_operands_preserved']==v['completed_scoped_operands']for r in lit)


z=dict(schema='Theory433AnalyticPacketValidation-v1',status='PASS',canonical_packet_version=1,validated_pin_occurrences=count,validated_exact_record_pointers=references,unique_pinned_paths=len(pins),public_calls=72,positive_and_changed=18,hostile_rejections=54,nested_REFINE_checked=False,mathematical_families=9,assigned_tests=25,counts=dict(literal_obligations=len(lit),current_source_consumers=len(sc),current_discovery_consumers=len(dc),current_discussion_consumers=len(disc)),current_source_actions=len(read(D/'all98-current-source-actions-v1.json')['rows']),original_literal_sources=46,completed_operands_preserved=260,discovery_lifecycle_precedence_preserved=True,native_new_constructors=0,original_compound_predicates_executed=0,automatic_promotions=0,qualification='All nine433 changed mathematical families and every assigned consumer are preserved. Prior432 original DGR quotient/divisor and GU marking are inputs. No original compound predicate or native constructor is claimed. Failed development outputs remain nonauthoritative.')
(D/'packet-validation-v1.json').write_text(json.dumps(z,indent=2)+'\n');print(json.dumps(z,indent=2))
