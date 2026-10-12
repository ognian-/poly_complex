"""Read actual literal outputs, preserve nested boundaries; do not re-execute."""
from pathlib import Path
from collections import Counter
import hashlib,json,runpy,sys
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[3];RUNTIME=OUT.parents[1]/'review-runtime'
def pin(p):
    p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
    p=Path(p);return json.loads((p if p.is_absolute()else ROOT/p).read_text())
def write(name,d):
    p=OUT/name;assert not p.exists(),p;p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
execution=read(OUT/'commands-v1.json');assert execution['status']=='PASS'
for p in execution['files']:assert pin(p['path'])==p
config=pin('search-current.json');cfg=read(config['path']);publication=read('theory385-scoped-math-publication-v1.json')
registry=read('atlas-deltas/theory385/checked-source-services-v1.json');old=read('atlas-deltas/theory384/checked-source-services-v1.json')
library=read('atlas-deltas/theory385/reviewed-frontier-manifest-v1.json');records=[]
for item in library['libraries']:
    ref=item['records'];assert pin(ref['path'])==ref;records.extend(read(ref['path'])['records'])
counts=Counter(r['record_kind']for r in records)
assert len(records)==publication['cumulative_reviewed_records']
assert counts['scoped-result']==publication['cumulative_scoped'] and counts['pending-question']==publication['cumulative_pending']
queries=[];services=[];corpus=[];discovered=None;filtered=[];prepared=native=None
sys.path.insert(0,str(RUNTIME));check_output=runpy.run_path(str(RUNTIME/'evaluate_public_v1.py'))['check_output']
analytic={r['service_id']:r for r in read('campaign-code/theory385/review-analytic/reviewed-service-contracts-v1.json')['services']}
for row in execution['results']:
    assert row['exit_code']==0;output=read(row['stdout']['path']);argv=row['argv']
    if 'apoly/reviewed_frontier_search.py'in argv:
        assert output['records']==len(records) and not output['native_execution']
    elif 'apoly/current_atlas_search.py'in argv:
        assert output['configuration']['sha256']==config['sha256'] and not output['atlas_mutated'] and output['automatic_promotions']==0
        result=output['result']['reviewed_frontier'];assert result['library_records']==len(records)and result['native_checker_calls']==0
        assert len(result['matches'])<=int(argv[argv.index('--limit')+1])
        if result['query'].startswith('t385-'):assert result['matches']and result['matches'][0]['id']==result['query']
        for m in result['matches']:
            r=m['record'];assert not r['semantic_executable'] and r['native_ports']==0 and not r['receiver_scope_binding']and r['automatic_promotions']==0
        queries.append(dict(command=row['command'],query=result['query'],matches=[r['id']for r in result['matches']],native_checker_calls=0))
    elif 'apoly/corpus_card_search.py'in argv:
        assert output['schema']=='CorpusCardSearchResult-v1'and output['automatic_promotions']==output['native_checker_calls']==0
        for key in ['full_native_owner_executed','original_slot_search_executed','reviewed_atlas_search_executed','no_path_claimed','composable','source_claims_verified']:assert output[key]is False
        cap=int(argv[argv.index('--limit')+1]);libraries=[]
        for lib in output['libraries']:
            cards,papers=lib['mechanisms'],lib['paper_leads'];assert len(cards['matches'])<=cap and len(papers['matches'])<=cap
            assert cards['native_checker_calls']==papers['native_checker_calls']==0
            assert all(not x['composable']and x['automatic_promotions']==0 for arm in [cards,papers]for x in arm['matches'])
            assert papers['issued_source_pins_rechecked']
            libraries.append(dict(library=lib['library'],card_matches=len(cards['matches']),paper_matches=len(papers['matches']),card_source_files=cards['issued_source_files_checked'],paper_source_files=papers['issued_source_file_count']))
        corpus.append(dict(command=row['command'],question=output['question'],libraries=libraries,source_mathematics_verified=False))
    elif 'apoly/checked_source_service.py'in argv:
        assert output['configuration']['sha256']==config['sha256']
        if 'execute'not in argv:
            if '--query'in argv:
                query=argv[argv.index('--query')+1];expected={r['id']for r in registry['services']if all(t in json.dumps(r,ensure_ascii=False,sort_keys=True,separators=(',',':')).casefold()for t in query.casefold().split())}
                assert {r['id']for r in output['matches']}==expected;filtered.append(dict(query=query,ids=sorted(expected)))
            else:discovered=len(output['matches']);assert discovered==len(registry['services'])
        else:
            assert output['status']in ['checked','checked-partial']and not output['atlas_mutated']and not output['native_source_port']and not output['geometry_or_unsupplied_receiver_inferred']
            assert output['automatic_promotions']==output['output']['automatic_promotions']==0
            supplied=read(argv[argv.index('--input')+1]);canonical=json.dumps(supplied,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
            assert output['supplied_input_sha256']==hashlib.sha256(canonical).hexdigest()
            # Inspect the current reviewer guard function without replaying it.
            role='manual'
            if output['service']in analytic:
                assert pin(argv[argv.index('--input')+1])==analytic[output['service']]['changed_input']
                role='changed'
            case=dict(service=output['service'],role=role,expected_status=output['status'],expected_terminal='constructed')
            check_output(case,supplied,output['output'],analytic)
            nested=output['output'].get('actual_planner_execution')
            services.append(dict(command=row['command'],service=output['service'],status=output['status'],child_status=output['output'].get('status'),nested_status=nested.get('status')if nested else None,supplied_input_sha256=output['supplied_input_sha256'],native_ports=0))
    elif 'apoly/policy_bound_search.py'in argv:
        if 'prepare'in argv:prepared=output;prepare_index=row['command']
        else:native=output;native_index=row['command']
    else:raise AssertionError(argv)
assert discovered==publication['total_checked_services']
native_summary=None
if prepared is not None:
    assert prepared['schema']=='HistoricalPolicySearchView-v1'and prepared['configuration']=='theory385-search-current-v1.json'
    assert prepared['configuration_sha256']==config['sha256']and prepared['only_substitution']=='AGENTS.md'and prepared['hardlinked_files_must_not_be_edited']
    assert native['schema']=='PolicyBoundSearchResult-v1'and native['returncode']==0 and native['historical_verifiers_unmodified']and native['view']==prepared
    envelope=native['result'];assert envelope['schema']=='AtlasSearchOperatorResult-v2'and not envelope['atlas_mutated']
    discovery=envelope['result'];assert discovery['checker_calls']==0
    for r in discovery['requests']:assert r['translation']['status']=='bound'and r['payload_guards_checked']is False and r['requires_independent_goal_and_explicit_execution']
    view=Path(prepared['directory']);assert read(view/'.policy-search-view.json')==prepared
    assert hashlib.sha256((view/'AGENTS.md').read_bytes()).hexdigest()==prepared['historical_policy_sha256']
    assert hashlib.sha256((ROOT/'AGENTS.md').read_bytes()).hexdigest()==prepared['current_policy_sha256']
    assert (view/'AGENTS.md').stat().st_ino!=(ROOT/'AGENTS.md').stat().st_ino
    native_summary=dict(prepare_command=prepare_index,interface_command=native_index,view=str(view),matched_interfaces=discovery['matched_interfaces'],bound_requests=len(discovery['requests']),checker_calls=0,payload_guards_checked=False,native_execution_claimed=False,live_root_policy_preserved=True)
for p in execution['files']:assert pin(p['path'])==p
write('review-v1.json',dict(schema='Theory385PublishedManualValidation-v1',status='PASS',command_execution=pin(OUT/'commands-v1.json'),interpreter=pin(Path(__file__)),literal_fenced_commands=execution['commands'],actual_maintained_configuration=config,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,reviewed_library=dict(total=len(records),scoped_results=counts['scoped-result'],pending_questions=counts['pending-question'],new_Theory385_records=publication['scoped_mathematical_records']),reviewed_queries=queries,corpus_queries=corpus,checked_services_discovered=discovered,new_campaign_service_matches=filtered,checked_invocations=services,native_recipe=native_summary,mathematical_interpretation='Literal current recipes are executed on their supplied receivers; nested outputs retain partial/stopped/source-conditioned boundaries. Retrieval and interface discovery do not execute native payloads or promote source mathematics.',inherited_services_replayed=0,expected_inherited_service_count=len(old['services']),whole_view_byte_stability_claimed=False,automatic_promotions=0))
write('seal-v1.json',dict(schema='Theory385ManualValidationSeal-v1',status='SEALED',files=[pin(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-v1.json'],automatic_promotions=0))
print(json.dumps(dict(status='PASS',literal_commands=execution['commands'],checked_invocations=len(services),library_records=len(records))))
