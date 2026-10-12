"""Interpret literal current commands with counts derived from admitted publication."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import json,subprocess,sys
D=Path(__file__).resolve().parent;R=next(p for p in D.parents if (p/'apoly/checked_source_service_qualified.py').is_file())

def read(p):
 if isinstance(p,dict):
  assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')}
  p=p['path']
 p=Path(p);p=p if p.is_absolute()else R/p
 return json.loads(p.read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def put(n,x):
 p=D/n;assert not p.exists();p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')

def main():
 exe=read(D/'commands-v1.json');assert exe['status']=='PASS'
 for p in exe['files']:assert pin(p['path'])==p
 config=pin('search-current.json');cfg=read(config['path']);pub=read('theory387-scoped-math-publication-v1.json');reg=read('atlas-deltas/theory387/checked-source-services-v1.json');old=read('atlas-deltas/theory386/checked-source-services-v1.json')
 assert reg['services'][:len(old['services'])]==old['services']
 manifest=read(cfg['reviewed_frontier']['manifest']);records=[]
 for item in manifest['libraries']:records+=read(item['records'])['records']
 count=Counter(r['record_kind']for r in records);assert len(records)==pub['cumulative_reviewed_records'] and count['scoped-result']==pub['cumulative_scoped'] and count['pending-question']==pub['cumulative_pending']
 qual=read(cfg['reviewed_frontier']['current_receiver_qualifications']);qmap={q['record_id']:q for q in qual['qualifications']};services=[];queries=[];corpus=[];filtered=[];current=[];prepared=native=None;info=None
 for row in exe['results']:
  assert row['exit_code']==0;out=read(row['stdout']['path']);argv=row['argv']
  if 'apoly/reviewed_frontier_qualified.py'in argv:
   info=out;assert out['records']==len(records)and not out['native_execution']and out['automatic_promotions']==0
   assert set(out['current_qualified_record_ids'])==set(qmap)
  elif 'apoly/current_atlas_search_qualified.py'in argv:
   assert out['configuration']['sha256']==config['sha256']and not out['atlas_mutated'];result=out['result']['reviewed_frontier'];assert result['library_records']==len(records)and result['native_checker_calls']==result['Source_instances']==0
   if result['query']in {r['id']for r in records}:assert result['matches'][0]['id']==result['query']
   for match in result['matches']:
    r=match['record'];assert not r['semantic_executable']and r['native_ports']==r['automatic_promotions']==0
    if r['id']in qmap:
     q=qmap[r['id']];assert r['statement']==q['current_statement']and r['guards']==q['current_guards']and r['remaining_operand']==q['retained_residual'];current.append(r['id'])
   queries.append(dict(command=row['command'],query=result['query'],matches=[m['id']for m in result['matches']],native_checker_calls=0))
  elif 'apoly/corpus_card_search.py'in argv:
   assert out['schema']=='CorpusCardSearchResult-v1'and out['automatic_promotions']==out['native_checker_calls']==0
   assert not out['source_claims_verified']and not out['no_path_claimed'];corpus.append(dict(command=row['command'],question=out['question'],source_mathematics_verified=False))
  elif 'apoly/checked_source_service_qualified.py'in argv:
   assert out['configuration']['sha256']==config['sha256']and out['automatic_promotions']==0
   if 'execute'not in argv:
    filtered.append(dict(query=argv[argv.index('--query')+1]if'--query'in argv else'',ids=[r['id']for r in out['matches']]))
   else:
    assert out['status']in('checked','checked-partial')and not out['atlas_mutated']and not out['native_source_port']and not out['geometry_or_unsupplied_receiver_inferred']
    supplied=read(argv[argv.index('--input')+1]);assert out['supplied_input_sha256']==sha256(canonical(supplied)).hexdigest()
    services.append(dict(command=row['command'],service=out['service'],status=out['status'],nested_status=out['output'].get('status'),native_ports=0,supplied_input_sha256=out['supplied_input_sha256']))
  elif 'apoly/policy_bound_search.py'in argv:
   if'prepare'in argv:prepared=out;prepare_index=row['command']
   else:native=out;native_index=row['command']
  else:raise AssertionError(argv)
 assert info is not None
 # Public complete discovery is a separate validation call if the concise manual filters t387.
 cmd=['python3','apoly/checked_source_service_qualified.py','list'];p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=300);assert p.returncode==0
 (D/'public-full-service-discovery-stdout.json').write_text(p.stdout);(D/'public-full-service-discovery-stderr.txt').write_text(p.stderr);discovery=json.loads(p.stdout)
 assert {r['id']for r in discovery['matches']}=={r['id']for r in reg['services']};assert discovery['configuration']['sha256']==config['sha256']
 assert prepared is not None and native is not None
 assert prepared['configuration']=='theory387-search-current-v2.json'and prepared['configuration_sha256']==config['sha256']and prepared['only_substitution']=='AGENTS.md'and prepared['hardlinked_files_must_not_be_edited']
 assert native['schema']=='PolicyBoundSearchResult-v1'and native['returncode']==0 and native['historical_verifiers_unmodified']and native['view']==prepared
 found=native['result']['result'];assert found['checker_calls']==0
 for r in found['requests']:assert r['translation']['status']=='bound'and not r['payload_guards_checked']and r['requires_independent_goal_and_explicit_execution']
 view=Path(prepared['directory']);assert read(view/'.policy-search-view.json')==prepared
 assert sha256((view/'AGENTS.md').read_bytes()).hexdigest()==prepared['historical_policy_sha256']and sha256((R/'AGENTS.md').read_bytes()).hexdigest()==prepared['current_policy_sha256']
 assert (view/'AGENTS.md').stat().st_ino!=(R/'AGENTS.md').stat().st_ino
 for ref in exe['files']:assert pin(ref['path'])==ref
 summary=dict(prepare_command=prepare_index,interface_command=native_index,view=str(view),matched_interfaces=found['matched_interfaces'],bound_requests=len(found['requests']),checker_calls=0,payload_guards_checked=False,native_execution_claimed=False,live_root_policy_preserved=True)
 completed=len(info['locally_completed_historical_question_ids'])
 public=read(D/'public-services-review-v1.json');boundary=read(D/'qualification-boundary-review-v1.json')
 assert public['status']==boundary['status']=='PASS'
 assert public['new_services_tested']==len(reg['services'])-len(old['services'])
 literal_services=list(services);services.extend(public['rows'])
 actual_calls=exe['commands']+1+public['actual_public_invocations']+boundary['actual_public_invocations']
 out=dict(schema='Theory387PublishedManualValidation-v1',status='PASS',command_execution=pin(D/'commands-v1.json'),interpreter=pin(Path(__file__)),literal_fenced_commands=exe['commands'],actual_maintained_configuration=config,published_manual_and_config_unchanged=True,aliases_equal_published_snapshots=True,reviewed_library=dict(total=len(records),scoped_results=count['scoped-result'],pending_questions=count['pending-question'],locally_completed_historical_questions=completed,remaining_historical_pending_questions=count['pending-question']-completed,new_Theory387_records=pub['scoped_mathematical_records']),reviewed_queries=queries,current_qualified_views_seen=sorted(set(current)),corpus_queries=corpus,checked_services_discovered=len(reg['services']),new_campaign_service_matches=filtered,checked_invocations=services,native_recipe=summary,expected_inherited_service_count=len(old['services']),inherited_services_replayed=boundary['inherited_service_replays'],actual_public_invocations=actual_calls,literal_checked_invocations=literal_services,additional_public_services=pin(D/'public-services-review-v1.json'),additional_qualification_boundary=pin(D/'qualification-boundary-review-v1.json'),additional_public_discovery=pin(D/'public-full-service-discovery-stdout.json'),mathematical_interpretation='Literal actual current recipes executed; nested mathematical statuses and retained residuals remain operative. Corpus retrieval and native interface discovery are not construction or promotion.',automatic_promotions=0)
 put('review-v1.json',out);print(json.dumps(dict(status='PASS',literal_commands=exe['commands'],checked_invocations=len(services),library_records=len(records),services=len(reg['services']))))
if __name__=='__main__':main()
