"""Interpret actual Theory383 manual outputs without replaying any checker."""
from collections import Counter
from pathlib import Path
import hashlib,json,runpy
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent;HERE=OUT.parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def load(p):
 p=Path(p);return json.loads((p if p.is_absolute()else ROOT/p).read_text())
def write(p,x):
 assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
execution=load(OUT/'commands-v1.json');assert execution['status']=='PASS'and execution['commands']==22
for ref in execution['immutable_files']:assert pin(ref['path'])==ref
config=pin('search-current.json');libraries=load('atlas-deltas/theory383/reviewed-frontier-manifest-v1.json');records=[]
for ref in libraries['libraries']:
 assert pin(ref['records']['path'])==ref['records'];d=load(ref['records']['path']);records.extend(d if type(d)is list else d['records'])
counts=Counter(r['record_kind']for r in records);assert len(records)==686 and counts['scoped-result']==441 and counts['pending-question']==245
mathcheck=runpy.run_path(str(HERE/'evaluate_public_v1.py'))['check_output'];queries=[];services=[];prepared=native=None;gamma_ids=[];discovered=None
for row in execution['results']:
 assert row['exit_code']==0
 output=load(row['stdout']['path']);argv=row['argv']
 if 'apoly/reviewed_frontier_search.py'in argv:assert output['records']==686 and not output['native_execution']
 elif 'apoly/current_atlas_search.py'in argv:
  assert output['configuration']['sha256']==config['sha256']and not output['atlas_mutated']and output['automatic_promotions']==0
  result=output['result']['reviewed_frontier'];assert result['library_records']==686 and result['native_checker_calls']==0
  assert len(result['matches'])==int(argv[argv.index('--limit')+1])
  if result['query'].startswith('t383-'):assert result['matches'][0]['id']==result['query']
  for match in result['matches']:
   r=match['record'];assert match['exact_address']and not r['semantic_executable']and r['native_ports']==0 and not r['receiver_scope_binding']and r['automatic_promotions']==0
  queries.append(dict(command=row['command'],query=result['query'],records=[m['id']for m in result['matches']],written_authority_preserved=True,native_checker_calls=0))
 elif 'apoly/checked_source_service.py'in argv:
  assert output['configuration']['sha256']==config['sha256']
  if 'execute'not in argv:
   if '--query'in argv:gamma_ids=sorted(r['id']for r in output['matches'])
   else:discovered=len(output['matches'])
  else:
   assert output['status']=='checked'and not output['atlas_mutated']and not output['native_source_port']and not output['geometry_or_unsupplied_receiver_inferred']
   assert output['automatic_promotions']==output['output']['automatic_promotions']==0
   data=load(argv[argv.index('--input')+1]);canonical=json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
   assert output['supplied_input_sha256']==hashlib.sha256(canonical).hexdigest()
   case=dict(service=output['service'],role='manual',expected_status='checked');mathcheck(case,data,output['output'])
   services.append(dict(command=row['command'],service=output['service'],status=output['status'],child_status=output['output']['status'],supplied_input_sha256=output['supplied_input_sha256'],native_ports=0))
 elif 'apoly/policy_bound_search.py'in argv:
  if 'prepare'in argv:prepared=output;prepare_index=row['command']
  else:native=output;native_index=row['command']
 else:raise AssertionError(argv)
assert discovered==55 and len(services)==14 and set(gamma_ids)=={r['id'] for r in load('atlas-deltas/theory383/checked-source-services-v1.json')['services'] if 't383' in json.dumps(r,sort_keys=True).casefold()}
assert prepared['schema']=='HistoricalPolicySearchView-v1'and prepared['configuration']=='theory383-search-current-v1.json'
assert prepared['configuration_sha256']==config['sha256']and prepared['only_substitution']=='AGENTS.md'and prepared['hardlinked_files_must_not_be_edited']
assert native['schema']=='PolicyBoundSearchResult-v1'and native['returncode']==0 and native['historical_verifiers_unmodified']and native['view']==prepared
envelope=native['result'];assert envelope['schema']=='AtlasSearchOperatorResult-v2'and not envelope['atlas_mutated']
discovery=envelope['result'];assert discovery['output_sort']=='FiniteProjectiveNygaardCones367'and discovery['requests']and discovery['checker_calls']==0
for item in discovery['requests']:assert item['translation']['status']=='bound'and item['payload_guards_checked']is False and item['requires_independent_goal_and_explicit_execution']
view=Path(prepared['directory']);assert load(view/'.policy-search-view.json')==prepared
assert hashlib.sha256((view/'AGENTS.md').read_bytes()).hexdigest()==prepared['historical_policy_sha256']
assert hashlib.sha256((ROOT/'AGENTS.md').read_bytes()).hexdigest()==prepared['current_policy_sha256']
assert (view/'AGENTS.md').stat().st_ino!=(ROOT/'AGENTS.md').stat().st_ino
for ref in execution['immutable_files']:assert pin(ref['path'])==ref
receipt=dict(schema='Theory383PublishedManualValidation-v1',status='PASS',command_execution=pin(OUT/'commands-v1.json'),interpreter=pin(Path(__file__)),literal_fenced_commands=22,actual_maintained_configuration=config,aliases_equal_published_snapshots=True,reviewed_library=dict(total=686,scoped_results=441,pending_questions=245,new_Theory383_records=sum(r.get('campaign')=='Theory383'for r in records)),reviewed_queries=queries,checked_services_discovered=55,new_campaign_service_matches=gamma_ids,checked_invocations=services,mathematical_interpretation='Fourteen separately callable recipes preserve actual literal input, coefficient, geometric-import, stochastic-provenance and native-composition boundaries. The new exact X3 and projective EML records are discoverable as written results; broad object-metric-Gamma-RDIC facets remain retrievable.',native_recipe=dict(prepare_command=prepare_index,interface_command=native_index,view=str(view),matched_interfaces=discovery['matched_interfaces'],supplied_bound_requests=len(discovery['requests']),payload_guards_checked=False,checker_calls=0,native_execution_claimed=False,historical_verifiers_unmodified=True,only_policy_substitution='AGENTS.md in explicit sibling view',live_root_policy_preserved=True,view_owner_completed=True,old_empty_given_selector_replays=0),guard_semantics=dict(previous_independent_review=pin(HERE/'review-v1.json'),inherited_registry=pin('atlas-deltas/theory382/checked-source-services-v1.json'),admission_and_implementations_unchanged=True,hostile_receivers_not_replayed_without_changed_checker_dependency=True),published_manual_and_config_unchanged=True,sealed_runtime_review_unchanged=True,automatic_promotions=0)
write(OUT/'review-v1.json',receipt)
write(OUT/'seal-v1.json',dict(schema='Theory383ManualValidationSeal-v1',status='SEALED',files=[pin(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-v1.json'],automatic_promotions=0))
print(json.dumps(dict(status='PASS',literal_commands=22,checked_service_invocations=14,native_bound_requests=len(discovery['requests']))))
