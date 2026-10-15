"""Check exact current consumers, immutable references and advisory authority."""
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];cache={};documents={};checked=set()
def digest(p):
 p=p.resolve()
 if p not in cache:cache[p]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[p]
def read(p):
 p=p.resolve()
 if p not in documents:
  b=p.read_bytes();documents[p]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return documents[p]
def resolve(r):
 value=read(ROOT/r['manifest']['path'])
 for k in r['json_pointer'].split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');value=value[int(k)]if isinstance(value,list)else value[k]
 return value
def walk(x):
 if isinstance(x,dict):
  if 'path'in x and 'sha256'in x:
   p=ROOT/x['path'];assert p.is_file(),p
   assert digest(p)==x['sha256'],('stale pin',str(p))
   if 'bytes'in x:assert p.stat().st_size==x['bytes'],p
   checked.add(str(p.resolve()))
  if 'manifest'in x and 'json_pointer'in x:resolve(x)
  if 'automatic_promotions'in x:assert x['automatic_promotions']==0
  for value in x.values():walk(value)
 elif isinstance(x,list):
  for value in x:walk(value)
files=[p for p in D.iterdir()if p.suffix=='.json'or p.name.endswith('.json.gz')]
for p in files:
 if p.name not in ['seal-v1.json','packet-validation-v1.json']:walk(read(p))
role=read(ROOT/'campaign-code/theory415/root/opening/analytic-portfolio-v1.json')
tests=read(D/'per-test-results-v1.json')['rows']
assert len(tests)==25 and {x['ordinal']for x in tests}==set(role['ordinal_list'])
for x in tests:
 assert x['id']==f"t415-analytic-{x['ordinal']}"
 assert not x['native_composable'] and not x['root_adjudicated'] and not x['full_parent_closed']
ob=role['literal_binding_obligations']
owned=read(D/'literal-results-v1.json.gz')['rows'];watched=read(D/'watched-producer-results-v1.json.gz')['rows']
peer=read(D/'historical-peer-only-results-v1.json')['rows']
assert {x['current_array_index']for x in owned}==set(ob['owned_literal_binding_indices'])
assert {x['current_array_index']for x in watched}==set(ob['watched_literal_binding_indices'])
assert {x['current_array_index']for x in peer}=={x['current_array_index']for x in ob['peer_only_owned_bindings']}
assert len(owned)==940 and len(watched)==534 and len(peer)==31
completed={tuple(x)for x in read(ROOT/role['complete_inputs']['operative_binding_view']['path'])['completed_local_pairs']}
for x in owned+watched:
 b=resolve(x['inherited_exact_binding'])
 for k in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','registered_required_producer']:assert x[k]==b[k]
 assert x['new_receiver_local_attempts'] and not x['new_closure_recommended']
 is_complete=(x['commitment_id'],x['facet_id'])in completed
 assert x['already_completed_input']==is_complete
 if is_complete:assert x['lifecycle']=='completed-input' and x['exact_remaining_literal_clauses']is None and x['completed_input_not_reopened']
 else:assert x['lifecycle']=='pending' and x['exact_remaining_literal_clauses']==b['original_completion_test']
source_expected=set()
for n,r in zip(role['ordinal_list'],role['tests']):
 for x in resolve(r)['source_specific_consumer_followups']:source_expected.add((x['source_kind'],str(x['source_id']),n))
source=read(D/'source-action-results-v1.json')['rows']
assert len(source)==160 and {(x['source_kind'],str(x['source_id']),x['consumer_test_ordinal'])for x in source}==source_expected
discovery=read(D/'discovery-consumer-results-v1.json.gz')['rows']
assert len(discovery)==1199 and {(x['discovery_id'],x['consumer_test_ordinal'])for x in discovery}=={(x['discovery_id'],x['consumer_test_ordinal'])for x in role['complete_current_discovery_consumers']}
for x in source+discovery:assert x['independent_experiment_credit']==0
eff=read(D/'effort-v1.json');assert eff['substantive_units']==120 and eff['protected_paper_to_execution_units']==55
assert sum(x['substantive_units']for x in eff['rows'])==120 and sum(x['protected_paper_to_execution_units']for x in eff['rows'])==55
validation=read(D/'service-validation-v1.json');assert validation['status']=='PASS'
assert len(validation['actual_CLI_calls'])==9
for family in ['order','pole','selected']:
 for case in ['positive','changed','hostile']:
  x=read(D/(family+'-'+case+'-cli-output-v1.json'));assert x['status']==('REJECT'if case=='hostile'else'PASS')
for name in ['conductor-poles-output-v1.json','cable-domain-output-v1.json','regular-modular-tail-output-v1.json','af-all-phases-output-v1.json','witt-cartier-output-v1.json','npt-full-gradient-output-v1.json','observer-compact-atlas-output-v1.json','selected-negative-mellin-output-v1.json','independent-mellin-control-output-v1.json']:
 assert read(D/name)['status']=='PASS',name
services=read(D/'service-candidates-v1.json')['services'];assert len(services)==3
assert all(x['callable']and not x['registered']and not x['native_composable']for x in services)
sources=read(D/'source-pins-v1.json')['sources'];assert len(sources)==6
assert all(not x['new_paper_identity']for x in sources)
assert next(x for x in sources if x['id']=='source-action-4-BKM')['canonical_source_action_ordinal']==4
assert next(x for x in sources if x['id']=='t415-root-Cech-Cartier-2609.34819')['new_source_followup_identity']
coverage=read(D/'coverage-v1.json')['counts']
out=dict(schema='Theory415AnalyticPacketValidation-v1',status='PASS',json_artifacts=len(files),distinct_pinned_files=len(checked),coverage=coverage,exact_source_consumer_equality=True,exact_discovery_consumer_equality=True,exact_literal_role_equality=True,completed_inputs_not_reopened=True,all_original_literal_predicates_preserved=True,source_mirror_read_only=True,automatic_promotions=0)
(D/'packet-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
seal=[]
for p in sorted(D.iterdir()):
 if p.is_file()and p.name!='seal-v1.json':
  assert p.stat().st_size<100_000_000,p
  seal.append(dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=digest(p)))
(D/'seal-v1.json').write_text(json.dumps(dict(schema='Theory415AnalyticSeal-v1',files=seal,automatic_promotions=0,root_adjudication_required=True),indent=2)+'\n')
print('PASS sealed',len(seal),'files;',len(checked),'distinct file pins;',coverage)
