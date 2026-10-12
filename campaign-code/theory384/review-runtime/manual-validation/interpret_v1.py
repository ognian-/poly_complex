"""Interpret actual Theory384 manual outputs without replaying any checker."""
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
execution=load(OUT/'commands-v1.json');assert execution['status']=='PASS'and execution['commands']==25
for ref in execution['immutable_files']:assert pin(ref['path'])==ref
config=pin('search-current.json');libraries=load('atlas-deltas/theory384/reviewed-frontier-manifest-v1.json');records=[]
for ref in libraries['libraries']:
 assert pin(ref['records']['path'])==ref['records'];d=load(ref['records']['path']);records.extend(d if type(d)is list else d['records'])
counts=Counter(r['record_kind']for r in records);selected=load('campaign-code/theory384/root/selected-records-input-v1.json')['records'];new_counts=Counter(r['record_kind']for r in selected);assert len(records)==686+len(selected) and counts['scoped-result']==441+new_counts['scoped-result'] and counts['pending-question']==245+new_counts['pending-question']
mathcheck=runpy.run_path(str(HERE/'evaluate_public_v1.py'))['check_output'];queries=[];services=[];prepared=native=None;gamma_ids=[];discovered=None;corpus_queries=[]
for row in execution['results']:
 assert row['exit_code']==0
 output=load(row['stdout']['path']);argv=row['argv']
 if 'apoly/reviewed_frontier_search.py'in argv:assert output['records']==len(records) and not output['native_execution']
 elif 'apoly/current_atlas_search.py'in argv:
  assert output['configuration']['sha256']==config['sha256']and not output['atlas_mutated']and output['automatic_promotions']==0
  result=output['result']['reviewed_frontier'];assert result['library_records']==len(records) and result['native_checker_calls']==0
  assert len(result['matches'])==int(argv[argv.index('--limit')+1])
  if result['query'].startswith('t384-'):assert result['matches'][0]['id']==result['query']
  for match in result['matches']:
   r=match['record'];assert match['exact_address']and not r['semantic_executable']and r['native_ports']==0 and not r['receiver_scope_binding']and r['automatic_promotions']==0
  queries.append(dict(command=row['command'],query=result['query'],records=[m['id']for m in result['matches']],written_authority_preserved=True,native_checker_calls=0))
 elif 'apoly/corpus_card_search.py'in argv:
  assert output['schema']=='CorpusCardSearchResult-v1'and output['automatic_promotions']==output['native_checker_calls']==0
  assert not output['full_native_owner_executed']and not output['original_slot_search_executed']and not output['reviewed_atlas_search_executed']and not output['no_path_claimed']and not output['composable']and not output['source_claims_verified']
  cap=int(argv[argv.index('--limit')+1]);expected_libraries=[argv[argv.index('--library')+1]]if '--library'in argv else['literature/september-2026','literature/october-2026-high-value']
  assert [v['library']for v in output['libraries']]==expected_libraries
  rows=[]
  for lib in output['libraries']:
   cards=lib['mechanisms'];papers=lib['paper_leads'];assert len(cards['matches'])<=cap and len(papers['matches'])<=cap
   assert cards['native_checker_calls']==papers['native_checker_calls']==0 and cards['automatic_promotions']==papers['automatic_promotions']==0
   assert all(v['composable']is False and v['automatic_promotions']==0 for arm in [cards,papers]for v in arm['matches'])
   assert cards['issued_source_files_checked']>=0 and papers['issued_source_pins_rechecked'] and papers['issued_source_file_count']>=0
   rows.append(dict(library=lib['library'],cards=len(cards['matches']),papers=len(papers['matches']),card_source_files_checked=cards['issued_source_files_checked'],paper_source_files_checked=papers['issued_source_file_count']))
  corpus_queries.append(dict(command=row['command'],question=output['question'],libraries=rows,authority='Advisory source assertions with metadata and issued-source bytes verified',native_checker_calls=0,source_mathematics_verified=False,no_path_claimed=False))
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
assert discovered==70 and len(services)==15 and len(corpus_queries)==2 and set(gamma_ids)=={r['id'] for r in load('atlas-deltas/theory384/checked-source-services-v1.json')['services'] if 't384' in json.dumps(r,sort_keys=True).casefold()}
assert prepared['schema']=='HistoricalPolicySearchView-v1'and prepared['configuration']=='theory384-search-current-v1.json'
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
receipt=dict(schema='Theory384PublishedManualValidation-v1',status='PASS',command_execution=pin(OUT/'commands-v1.json'),interpreter=pin(Path(__file__)),literal_fenced_commands=25,actual_maintained_configuration=config,aliases_equal_published_snapshots=True,reviewed_library=dict(total=len(records),scoped_results=counts['scoped-result'],pending_questions=counts['pending-question'],new_Theory384_records=sum(r.get('campaign')=='Theory384'for r in records)),reviewed_queries=queries,corpus_queries=corpus_queries,checked_services_discovered=70,new_campaign_service_matches=gamma_ids,checked_invocations=services,mathematical_interpretation='Fifteen separately callable recipes preserve literal receiver, coefficient, geometry, stochastic-provenance and native-composition boundaries. Exact X3 and derived Nygaard records remain written results; object-metric-Gamma-RDIC facets are retrievable. Two source-card queries verify provenance without native or reviewed-atlas execution.',native_recipe=dict(prepare_command=prepare_index,interface_command=native_index,view=str(view),matched_interfaces=discovery['matched_interfaces'],supplied_bound_requests=len(discovery['requests']),payload_guards_checked=False,checker_calls=0,native_execution_claimed=False,historical_verifiers_unmodified=True,only_policy_substitution='AGENTS.md in explicit sibling view',live_root_policy_preserved=True,view_owner_completed=True,old_empty_given_selector_replays=0),guard_semantics=dict(previous_independent_review=pin(HERE/'review-v1.json'),inherited_registry=pin('atlas-deltas/theory383/checked-source-services-v1.json'),admission_and_implementations_unchanged=True,hostile_receivers_not_replayed_without_changed_checker_dependency=True),noninput_progress_log_caveat=pin(OUT/'noninput-log-caveat-v1.json'),whole_view_byte_stability_claimed=False,published_manual_and_config_unchanged=True,sealed_runtime_review_unchanged=True,estimated_additional_effort={'total':'0.5','paper_to_execution':'0','unit':'estimated implementation and literal operational verification effort; not elapsed time','already_in_runtime_effort':False},automatic_promotions=0)
write(OUT/'review-v1.json',receipt)
write(OUT/'seal-v1.json',dict(schema='Theory384ManualValidationSeal-v1',status='SEALED',files=[pin(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-v1.json'],automatic_promotions=0))
print(json.dumps(dict(status='PASS',literal_commands=25,checked_service_invocations=15,native_bound_requests=len(discovery['requests']))))
