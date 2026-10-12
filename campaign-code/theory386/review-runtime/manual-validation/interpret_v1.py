"""Interpret actual maintained manual outputs without replaying commands."""
from pathlib import Path
from collections import Counter
import hashlib,json,sys
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3]
sys.path.insert(0,str(OUT.parent));from runtime_common_v1 import pin,read,canonical,payload

def write(name,value):
 p=OUT/name;assert not p.exists(),p;p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')

def main():
 execution=read(OUT/'commands-v1.json');assert execution['status']=='PASS'
 for p in execution['files']:assert pin(p['path'])==p
 config=pin('search-current.json');cfg=read(config['path']);publication=read('theory386-scoped-math-publication-v1.json');reg=read('atlas-deltas/theory386/checked-source-services-v1.json');old=read('atlas-deltas/theory385/checked-source-services-v1.json');library=read(cfg['reviewed_frontier']['manifest']);records=[]
 for item in library['libraries']:records.extend(read(item['records'])['records'])
 counts=Counter(r['record_kind'] for r in records);assert len(records)==publication['cumulative_reviewed_records']==803;assert counts['scoped-result']==publication['cumulative_scoped']==558;assert counts['pending-question']==publication['cumulative_pending']==245
 qualifications=read(cfg['reviewed_frontier']['current_receiver_qualifications']);qmap={q['record_id']:q for q in qualifications['qualifications']};assert len(qmap)==4
 services=[];queries=[];corpus=[];filtered=[];discovered=None;prepared=native=None;current_views=[]
 analytic={r['service_id']:r for r in read('campaign-code/theory386/review-analytic/reviewed-service-contracts-v1.json')['services']}
 for row in execution['results']:
  out=read(row['stdout']['path']);argv=row['argv'];assert row['exit_code']==0
  if 'apoly/reviewed_frontier_qualified.py' in argv:
   assert out['records']==803 and not out['native_execution'] and out['automatic_promotions']==0
   assert set(out['current_qualified_record_ids'])==set(qmap)
   assert out['locally_completed_historical_question_ids']==['370-frontier-certified-Gamma-normalization-DAG']
  elif 'apoly/current_atlas_search_qualified.py' in argv:
   assert out['configuration']['sha256']==config['sha256'] and out['automatic_promotions']==0 and not out['atlas_mutated'];result=out['result']['reviewed_frontier']
   assert result['library_records']==803 and result['native_checker_calls']==result['Source_instances']==0
   if result['query'] in {r['id'] for r in records}:assert result['matches'][0]['id']==result['query']
   for m in result['matches']:
    r=m['record'];assert not r['semantic_executable'] and r['native_ports']==r['automatic_promotions']==0
    if r['id'] in qmap:
     q=qmap[r['id']];assert r['statement']==q['current_statement'] and r['guards']==q['current_guards'] and r['remaining_operand']==q['retained_residual'];assert 'historical_remaining_operand' in r
     if 'current_local_status' in q:assert r['status']=='completed-local-test' and not r['original_completion_tests_pending'] and r['broader_original_parents_pending'] and len(r['completed_local_bindings'])==8
     current_views.append(r['id'])
   queries.append(dict(command=row['command'],query=result['query'],matches=[m['id'] for m in result['matches']],native_checker_calls=0))
  elif 'apoly/corpus_card_search.py' in argv:
   assert out['schema']=='CorpusCardSearchResult-v1' and out['automatic_promotions']==out['native_checker_calls']==0
   for key in ['full_native_owner_executed','original_slot_search_executed','reviewed_atlas_search_executed','no_path_claimed','composable','source_claims_verified']:assert out[key] is False
   corpus.append(dict(command=row['command'],question=out['question'],source_mathematics_verified=False,libraries=[dict(library=l['library'],card_matches=len(l['mechanisms']['matches']),paper_matches=len(l['paper_leads']['matches'])) for l in out['libraries']]))
  elif 'apoly/checked_source_service_qualified.py' in argv:
   assert out['configuration']['sha256']==config['sha256'] and out['automatic_promotions']==0
   if 'execute' not in argv:
    if '--query' in argv:filtered.append(dict(query=argv[argv.index('--query')+1],ids=[r['id'] for r in out['matches']]))
    else:discovered=len(out['matches']);assert discovered==109 and {r['id'] for r in out['matches']}=={r['id'] for r in reg['services']}
   else:
    assert out['status'] in ('checked','checked-partial') and not out['atlas_mutated'] and not out['native_source_port'] and not out['geometry_or_unsupplied_receiver_inferred']
    supplied=read(argv[argv.index('--input')+1]);assert out['supplied_input_sha256']==hashlib.sha256(canonical(supplied)).hexdigest();sid=out['service']
    if sid in analytic:
     r=analytic[sid];matching=[role for role in ('positive','changed','hostile') if read(r[role+'_input'])==supplied]
     assert matching and payload(out['output'])==payload(read(r[matching[0]+'_output']))
    services.append(dict(command=row['command'],service=sid,status=out['status'],child_status=out['output'].get('status'),nested_status=out['output'].get('actual_planner_execution',{}).get('status'),native_ports=0,supplied_input_sha256=out['supplied_input_sha256']))
  elif 'apoly/policy_bound_search.py' in argv:
   if 'prepare' in argv:prepared=out;prepare_index=row['command']
   else:native=out;native_index=row['command']
  else:raise AssertionError(argv)
 assert discovered==109
 native_summary=None
 if prepared is not None:
  assert prepared['configuration']=='theory386-search-current-v1.json' and prepared['configuration_sha256']==config['sha256'] and prepared['only_substitution']=='AGENTS.md' and prepared['hardlinked_files_must_not_be_edited']
  assert native['schema']=='PolicyBoundSearchResult-v1' and native['returncode']==0 and native['historical_verifiers_unmodified'] and native['view']==prepared
  discovery=native['result']['result'];assert discovery['checker_calls']==0
  for r in discovery['requests']:assert r['translation']['status']=='bound' and r['payload_guards_checked'] is False and r['requires_independent_goal_and_explicit_execution']
  view=Path(prepared['directory']);assert read(view/'.policy-search-view.json')==prepared
  assert hashlib.sha256((view/'AGENTS.md').read_bytes()).hexdigest()==prepared['historical_policy_sha256'];assert hashlib.sha256((ROOT/'AGENTS.md').read_bytes()).hexdigest()==prepared['current_policy_sha256'];assert (view/'AGENTS.md').stat().st_ino!=(ROOT/'AGENTS.md').stat().st_ino
  native_summary=dict(prepare_command=prepare_index,interface_command=native_index,view=str(view),matched_interfaces=discovery['matched_interfaces'],bound_requests=len(discovery['requests']),checker_calls=0,payload_guards_checked=False,native_execution_claimed=False,live_root_policy_preserved=True)
 for p in execution['files']:assert pin(p['path'])==p
 write('review-v1.json',dict(schema='Theory386PublishedManualValidation-v1',status='PASS',command_execution=pin(OUT/'commands-v1.json'),interpreter=pin(Path(__file__)),literal_fenced_commands=execution['commands'],actual_maintained_configuration=config,published_manual_and_config_unchanged=True,aliases_equal_published_snapshots=True,reviewed_library=dict(total=803,scoped_results=558,pending_questions=245,locally_completed_historical_questions=1,remaining_historical_pending_questions=244,new_Theory386_records=48),reviewed_queries=queries,current_qualified_views_seen=sorted(set(current_views)),corpus_queries=corpus,checked_services_discovered=109,new_campaign_service_matches=filtered,checked_invocations=services,native_recipe=native_summary,expected_inherited_service_count=88,inherited_services_replayed=sum(s['service'].startswith(('t384-','t385-')) for s in services),mathematical_interpretation='Exact current recipes executed on literal supplied receivers; full retained residuals and the narrow local completion are current-qualified. Source/corpus retrieval is not source validation or native construction. Broader parents remain pending.',whole_view_byte_stability_claimed=False,automatic_promotions=0))
 write('seal-v1.json',dict(schema='Theory386ManualValidationSeal-v1',status='SEALED',files=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='seal-v1.json'],automatic_promotions=0))
 print(json.dumps(dict(status='PASS',literal_commands=execution['commands'],checked_invocations=len(services),library_records=803)))
if __name__=='__main__':main()
